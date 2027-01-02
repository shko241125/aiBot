"""Discovery lane: events the world records elsewhere, whether or not traffic moved.

Traffic shows what people did. It is silent when the people affected are a small part of a
country (an explosion near one city), when the country's use of Google products is not
representative (China), or when only one kind of behaviour changed. Earthquake and disaster
catalogues and the most-read list of Wikipedia see those events directly. This module reads
them; `watch.detect` then measures what, if anything, the affected country's traffic did.
"""

import calendar
import concurrent.futures
import html
import io
import json
import os
import re
import time
import urllib.parse
import urllib.request
import zipfile

USER_AGENT = "traffic-sentinel/0.1"
NAMES_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "country_names.json")
USGS = "https://earthquake.usgs.gov/fdsnws/event/1/query"
GDACS = "https://www.gdacs.org/gdacsapi/api/events/geteventlist/SEARCH"
WIKI = "https://wikimedia.org/api/rest_v1/metrics/pageviews/top/en.wikipedia/all-access"
# GDELT: the world's online news. Its search API refuses this environment (429 or a cut connection
# on nearly every request), so the lane reads the raw files GDELT publishes for heavy users: one
# every 15 minutes, named by its time and online about 12 minutes before it, English articles only.
NEWS = "https://storage.googleapis.com/data.gdeltproject.org/gdeltv2"
NEWS_STEP = 900
NEWS_TITLE = re.compile(r"<PAGE_TITLE>(.*?)</PAGE_TITLE>")
# headlines about armed attacks
NEWS_WORDS = re.compile(r"(?<![a-z])(air ?strikes?|missiles?|invasion|bombings?|shelling)(?![a-z])", re.I)
NEWS_WINDOW = 6 * 3600  # one sensor interval
NEWS_BACK = 8  # windows judged, an hour apart: those since the last tick, and room for an analyst who looks later
NEWS_MISSING = 6  # files that may be absent before the lane counts as failed
NEWS_MIN = 40  # headlines naming the country in the window
NEWS_SHARE = 0.3  # of the window's headlines
NEWS_JUMP = 3.0  # times its share in the window before: a war that goes on every day is not news

ALERTS = ("yellow", "orange", "red")  # USGS PAGER: yellow = some casualties or damage expected
RELATIVE_PLACE = re.compile(r"^\d+(\.\d+)? km [NSEW]+ of ")  # "73 km ENE of Dingxi, China": no name of its own
WIKI_WORDS = re.compile(
    r"explosion|earthquake|flood|crash|attack|shooting|fire|collapse|derailment|tsunami|eruption|cyclone|typhoon|hurricane"
    r"|bombing|landslide|stampede|wildfire|disaster|massacre|coup|blackout|strikes?|tornado|storm|sinking"
    # war and other violence between or inside states (added after the 2026-12-28 strike on Cuba)
    r"|invasion|conflict|offensive|missile|clashes|intervention|incursion|shelling|bombardment|hostage|assassination"
    r"|(?<![a-z])war(?![a-z])",
    re.I,
)
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
# an article without a year in its title that is about an attack or a war: "American strikes on
# Iranian nuclear sites" and "Iran–Israel war" (2025-06-22) had none
CONFLICT = re.compile(r"(?<![a-z])(war|invasion_of|strikes?_(on|in|against)|attacks?_on|bombing_of|airstrikes?)(?![a-z])", re.I)
NEW_RANK = 15  # an article this high that was not in the previous day's 1,000: news, not reading habits
DEFAULTS = {"lookback_hours": 96, "usgs": True, "gdacs": True, "news": True, "wikipedia": True, "wikipedia_max_rank": 100, "min_run_bins": 6, "window_bins": 24}


def _json(body):
    return json.loads(body) if body.strip() else {}  # GDACS answers 204 when nothing matches


def _get(url, timeout=60, retries=3, pause=3, parse=_json):
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return parse(resp.read())
        except Exception as exc:  # a source that is down must not stop the others
            last = exc
            time.sleep(pause * (attempt + 1))
    raise RuntimeError(f"{url}: {last}")


def _iso(epoch, fmt="%Y-%m-%dT%H:%MZ"):
    return time.strftime(fmt, time.gmtime(epoch))


def load_names(path=NAMES_FILE):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)["codes"]


def country_of(place, names):
    """ISO code from the last part of a USGS place ("73 km ENE of Dingxi, China")."""
    tail = (place or "").split(",")[-1].strip()
    if tail.endswith(" region"):
        tail = tail[: -len(" region")]
    return names.get(tail)


def parse_usgs(body, names):
    """Earthquakes with a PAGER alert of yellow or worse, and non-earthquake events that carry a
    name of their own (routine blasts are listed by distance from a town)."""
    out = []
    for f in body.get("features", []):
        p = f["properties"]
        place, kind, alert = p.get("place") or "", p.get("type") or "earthquake", p.get("alert")
        named = kind != "earthquake" and not RELATIVE_PLACE.match(place) and "quarry" not in kind
        if alert not in ALERTS and not named:
            continue
        lon, lat = (f.get("geometry") or {}).get("coordinates", [None, None])[:2]
        out.append(
            {
                "id": "CAT-USGS-" + str(f.get("id") or p.get("code")),
                "source": "usgs",
                "kind": kind,
                "title": p.get("title") or place,
                "onset_epoch": int(p["time"] // 1000),
                "country": country_of(place, names),
                "tier": "major" if alert in ("orange", "red") else "notable",
                "facts": {"magnitude": p.get("mag"), "pager_alert": alert, "felt_reports": p.get("felt"), "latitude": lat, "longitude": lon},
                "url": p.get("url"),
            }
        )
    return out


def parse_gdacs(body, names, since):
    """Red alerts that started inside the window, droughts aside (they last for months)."""
    out = []
    for f in body.get("features", []):
        p = f["properties"]
        if p.get("eventtype") == "DR" or p.get("alertlevel") != "Red":
            continue
        try:
            onset = int(time.mktime(time.strptime(p["fromdate"][:19], "%Y-%m-%dT%H:%M:%S")) - time.timezone)
        except (KeyError, ValueError):
            continue
        if onset < since:
            continue
        countries = [names.get(c.strip()) for c in (p.get("country") or "").split(",")]
        out.append(
            {
                "id": f"CAT-GDACS-{p.get('eventtype')}{p.get('eventid')}",
                "source": "gdacs",
                "kind": {"EQ": "earthquake", "TC": "tropical cyclone", "FL": "flood", "VO": "volcano", "WF": "wildfire"}.get(p.get("eventtype"), p.get("eventtype")),
                "title": p.get("name") or p.get("eventname") or "",
                "onset_epoch": onset,
                "country": next((c for c in countries if c), None),
                "tier": "major",
                "facts": {"alert": "Red", "countries": p.get("country")},
                "url": (p.get("url") or {}).get("report"),
            }
        )
    return out


def _articles(body):
    return [a for item in body.get("items", []) for a in item.get("articles", [])]


def place_in(title, names):
    """The country a title is about: the one named after on/in/of/against, else the only one named."""
    words = title.replace("_", " ")
    found = [(m.start(), names[n]) for n in names for m in re.finditer(r"(?<![A-Za-z-])" + re.escape(n) + r"(?![A-Za-z-])", words)]  # not "Crans-Montana"
    after = [code for at, code in found if re.search(r"(on|in|of|against|to) $", words[:at])]
    codes = {code for _, code in found}
    return after[-1] if after else (codes.pop() if len(codes) == 1 else None)


def other_year(title, year):
    """An article about a war of another year ("2022 Russian invasion of Ukraine" read in 2026)."""
    return any(y != year for y in re.findall(r"(?<!\d)(1[89]\d\d|20\d\d)(?!\d)", title))


def parse_wikipedia(body, day_epoch, max_rank, previous=None, names=None):
    """What the world read about on one day (the most-read list of English Wikipedia).

    - an article about an event of this year: the title starts with the year (or month and year)
      and names a kind of disaster or of violence;
    - an article about an attack or a war without a year in its title, new among the day's top 15
      (it was not in the previous day's list of 1,000);
    - a country's own article among the top 15, absent from the previous day's top 100.
    The last two need the previous day's list (`previous`); without it they are not judged.
    """
    names = names or {}
    year = time.strftime("%Y", time.gmtime(day_epoch))
    dated = re.compile(rf"^((\d{{1,2}}_)?({MONTHS})_)?{year}_")
    before = None if previous is None else {a.get("article"): a.get("rank", 9999) for a in _articles(previous)}
    out = []

    def add(a, kind, tier, country):
        title = a.get("article", "")
        out.append(
            {
                "id": "CAT-WIKI-" + re.sub(r"[^A-Za-z0-9]+", "-", title)[:70].strip("-"),
                "source": "wikipedia",
                "kind": kind,
                "title": title.replace("_", " "),
                "onset_epoch": day_epoch,
                "country": country,
                "tier": tier,
                "facts": {"rank": a["rank"], "views": a.get("views"), "day": _iso(day_epoch, "%Y-%m-%d")},
                "url": "https://en.wikipedia.org/wiki/" + urllib.parse.quote(title),
            }
        )

    for a in _articles(body):
        title, rank = a.get("article", ""), a.get("rank", 9999)
        if rank > max_rank:
            continue
        if dated.match(title) and WIKI_WORDS.search(title):
            add(a, "most-read article", "major" if rank <= 30 else "notable", place_in(title, names))
        elif before is not None and rank <= NEW_RANK and title not in before and CONFLICT.search(title) and not other_year(title, year):
            add(a, "most-read article", "major", place_in(title, names))
        elif before is not None and rank <= NEW_RANK and title.replace("_", " ") in names and before.get(title, 9999) > 100:
            add(a, "country in the news", "notable", names[title.replace("_", " ")])
    return out


def parse_gkg(data):
    """Headlines about armed attacks in one raw GDELT file (Global Knowledge Graph, zipped TSV)."""
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        text = z.read(z.namelist()[0]).decode("utf-8", "replace")
    titles, out = 0, []
    for line in text.split("\n"):
        found = NEWS_TITLE.search(line)
        if not found:
            continue
        titles += 1
        title = html.unescape(found.group(1)).strip()
        if NEWS_WORDS.search(title):
            _, stamp, _, _, url = line.split("\t", 5)[:5]
            out.append({"title": title, "url": url, "seendate": f"{stamp[:8]}T{stamp[8:14]}Z"})
    if not titles:  # every file has hundreds: the format changed, which must not look like a quiet day
        raise ValueError("GDELT file without headlines")
    return out


def fetch_news(now):
    """Headlines about armed attacks, file by file, for the last `NEWS_BACK` windows; newest first."""
    last, per_window = now - now % NEWS_STEP, NEWS_WINDOW // NEWS_STEP
    count = 2 * per_window + (NEWS_BACK - 1) * (3600 // NEWS_STEP)
    missing = []

    def read(slot):
        if len(missing) > NEWS_MISSING:
            return []  # already failed: do not wait for the rest
        try:
            return _get(f"{NEWS}/{_iso(slot, '%Y%m%d%H%M%S')}.gkg.csv.zip", timeout=30, retries=2, parse=parse_gkg)
        except RuntimeError:
            missing.append(slot)
            return []

    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        files = list(pool.map(read, [last - i * NEWS_STEP for i in range(count)]))
    if len(missing) > NEWS_MISSING:
        raise RuntimeError(f"GDELT: {len(missing)} or more of {len(files)} files missing")
    return files


def news_bursts(files, names, now):
    """The bursts of every window, the oldest first: a strike qualifies for 1 to 8 hours only, so one
    look every six hours misses what came and went between two looks (Iran, 2027-01-02)."""
    per_window, out = NEWS_WINDOW // NEWS_STEP, {}
    for back in reversed(range(NEWS_BACK)):
        at = back * (3600 // NEWS_STEP)
        recent, earlier = ({"articles": [a for f in files[i : i + per_window] for a in f]} for i in (at, at + per_window))
        for ev in parse_news(recent, earlier, names, now - back * 3600):
            out.setdefault(ev["country"], ev)
    return list(out.values())


def same_burst(ev, ledger, slack=12 * 3600):
    """A burst already in the ledger, seen again through a later window: its first headline, and so
    the day in its id, can differ."""
    prefix = f"CAT-NEWS-{ev['country']}-"
    return ev["source"] == "gdelt" and any(str(e.get("id", "")).startswith(prefix) and abs(e["onset_epoch"] - ev["onset_epoch"]) <= slack for e in ledger)


def parse_news(now_body, before_body, names, window_end):
    """Countries that took over the headlines about armed attacks in the last window.

    The world's war news is mostly the same few wars every day; a strike on a new country moves a
    large share of the headlines to it within hours (2026-12-28, six hours to 12:00 UTC: 199 of 231
    headlines named Cuba). A country counts when it is named in at least `NEWS_MIN` headlines and
    `NEWS_SHARE` of them, `NEWS_JUMP` times its share in the window before.
    """
    def count(body):
        arts = body.get("articles", []) or []
        per = {}
        for a in arts:
            c = place_in(a.get("title", ""), names)
            if c:
                per.setdefault(c, []).append(a)
        return per, len(arts)

    now, total = count(now_body)
    before, total_before = count(before_body)
    out = []
    for code, arts in now.items():
        share = len(arts) / total if total else 0.0
        was = len(before.get(code, [])) / total_before if total_before else 0.0
        if len(arts) < NEWS_MIN or share < NEWS_SHARE or share < NEWS_JUMP * was:
            continue
        seen = sorted(a.get("seendate", "") for a in arts if a.get("seendate"))
        try:
            onset = calendar.timegm(time.strptime(seen[0], "%Y%m%dT%H%M%SZ"))
        except (IndexError, ValueError):
            onset = window_end - NEWS_WINDOW
        out.append(
            {
                "id": f"CAT-NEWS-{code}-{_iso(onset, '%Y%m%d')}",
                "source": "gdelt",
                "kind": "news burst",
                "title": arts[0].get("title", "").strip(),
                "onset_epoch": onset,
                "country": code,
                "tier": "major" if share >= 0.6 else "notable",
                "facts": {
                    "headlines": len(arts),
                    "of": total,
                    "share": round(share, 2),
                    "share_before": round(was, 2),
                    "examples": [a.get("title", "").strip() for a in arts[:3]],
                },
                "url": arts[0].get("url"),
            }
        )
    return out


def merge(items):
    """One real event can be in two catalogues: keep the first, note the others on it."""
    out = []
    for it in sorted(items, key=lambda x: (x["onset_epoch"], x["id"])):
        twin = next(
            (o for o in out if o["kind"] == it["kind"] == "earthquake" and o["country"] == it["country"] and abs(o["onset_epoch"] - it["onset_epoch"]) <= 7200 and o["source"] != it["source"]),
            None,
        ) or next(  # the country's article and the article about what happened there, the same day
            (o for o in out if o["source"] == it["source"] == "wikipedia" and it["country"] and o["country"] == it["country"] and o["onset_epoch"] == it["onset_epoch"] and "country in the news" in (o["kind"], it["kind"])),
            None,
        )
        if twin:
            twin.setdefault("also", []).append(it["id"])
            if it["tier"] == "major":
                twin["tier"] = "major"
        elif not any(o["id"] == it["id"] for o in out):
            out.append(it)
    return out


def fetch(now, options=None):
    """Catalogue events of the last `lookback_hours`. Returns (events, sources that failed)."""
    opt = dict(DEFAULTS, **(options or {}))
    since = now - opt["lookback_hours"] * 3600
    names, items, failed = load_names(), [], []
    if opt["usgs"]:
        try:
            q = urllib.parse.urlencode({"format": "geojson", "starttime": _iso(since, "%Y-%m-%dT%H:%M:%S"), "endtime": _iso(now, "%Y-%m-%dT%H:%M:%S"), "minmagnitude": 2.5})
            items += parse_usgs(_get(f"{USGS}?{q}"), names)
        except RuntimeError:
            failed.append("usgs")
    if opt["gdacs"]:
        try:
            q = urllib.parse.urlencode({"fromDate": _iso(since, "%Y-%m-%d"), "toDate": _iso(now, "%Y-%m-%d"), "alertlevel": "Red"})
            items += parse_gdacs(_get(f"{GDACS}?{q}"), names, since)
        except RuntimeError:
            failed.append("gdacs")
    if opt.get("news", True):
        try:
            items += news_bursts(fetch_news(now), names, now)
        except RuntimeError:
            failed.append("news")
    if opt["wikipedia"]:
        day = now - now % 86400
        lists = {}
        for back in (1, 2, 3, 4):  # the list for a day appears some hours after it ends; the 4th is a reference
            d = day - back * 86400
            if d < since - 2 * 86400:
                break
            try:
                lists[d] = _get(f"{WIKI}/{_iso(d, '%Y/%m/%d')}", retries=2)
            except RuntimeError:
                pass
        for d, body in lists.items():
            if d >= since - 86400:
                items += parse_wikipedia(body, d, opt["wikipedia_max_rank"], lists.get(d - 86400), names)
        if not lists:
            failed.append("wikipedia")
    return merge(items), failed


def traffic_response(res, code, onset_bin, tails, min_run, window):
    """What the affected country's traffic did after the event.

    Knowing where and when to look removes most of the guesswork, so one product is enough here:
    it must stay beyond the country's own tail for `min_run` bins in a row. Measured on 2026,
    that happens by chance in about 5% of 12-hour windows (docs/BEHAVIOUR.md, section 10).
    """
    if code is None:
        return {"status": "no-country", "note": "the catalogue entry names no single country"}
    if code not in res["codes"]:
        return {"status": "not-in-panel", "note": "this country's Google traffic is not judged (below 5M people, or Google products are blocked)"}
    a, b = max(onset_bin, 0), min(onset_bin + window, res["n"])
    if b - a < min_run:
        return {"status": "too-early", "note": "not enough settled bins after the event yet"}
    products, best = {}, 0
    for p, rows in res["dev"].items():
        q = tails[p].get(code)
        run = top = longest = 0
        peak = None
        for t in range(a, b):
            v = rows[code][t]
            if q and v is not None and abs(v) >= q:
                run += 1
                if abs(v) > top:
                    top, peak = abs(v), v
            else:
                run = 0
            longest = max(longest, run)
        if longest >= 2:
            products[p] = {"bins_beyond_own_range": longest, "peak_change_pct": round(100 * ((lambda r: (r - 1) / max(r, 1))(2.718281828459045 ** peak))), "peak_in_own_range_units": round(top / q, 2)}
        best = max(best, longest)
    dark = any(res["dark"][code][a:b])
    level = max(res["level"][code][a:b], default=0.0)
    status = "dark" if dark else "response" if best >= min_run or level > 0 else "none"
    return {"status": status, "hours_checked": (b - a) / 2, "two_group_level": round(level, 2), "products": products}
