"""Discovery lane: events the world records elsewhere, whether or not traffic moved.

Traffic shows what people did. It is silent when the people affected are a small part of a
country (an explosion near one city), when the country's use of Google products is not
representative (China), or when only one kind of behaviour changed. Earthquake and disaster
catalogues and the most-read list of Wikipedia see those events directly. This module reads
them; `watch.detect` then measures what, if anything, the affected country's traffic did.
"""

import json
import os
import re
import time
import urllib.parse
import urllib.request

USER_AGENT = "traffic-sentinel/0.1"
NAMES_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "country_names.json")
USGS = "https://earthquake.usgs.gov/fdsnws/event/1/query"
GDACS = "https://www.gdacs.org/gdacsapi/api/events/geteventlist/SEARCH"
WIKI = "https://wikimedia.org/api/rest_v1/metrics/pageviews/top/en.wikipedia/all-access"

ALERTS = ("yellow", "orange", "red")  # USGS PAGER: yellow = some casualties or damage expected
RELATIVE_PLACE = re.compile(r"^\d+(\.\d+)? km [NSEW]+ of ")  # "73 km ENE of Dingxi, China": no name of its own
WIKI_WORDS = re.compile(
    r"explosion|earthquake|flood|crash|attack|shooting|fire|collapse|derailment|tsunami|eruption|cyclone|typhoon|hurricane"
    r"|bombing|landslide|stampede|wildfire|disaster|massacre|coup|blackout|strikes?|tornado|storm|sinking",
    re.I,
)
DEFAULTS = {"lookback_hours": 96, "usgs": True, "gdacs": True, "wikipedia": True, "wikipedia_max_rank": 100, "min_run_bins": 6, "window_bins": 24}


def _get(url, timeout=60, retries=3):
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = resp.read()
                return json.loads(body) if body.strip() else {}  # GDACS answers 204 when nothing matches
        except Exception as exc:  # a source that is down must not stop the others
            last = exc
            time.sleep(3 * (attempt + 1))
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


def parse_wikipedia(body, day_epoch, max_rank):
    """Articles about an event of this year among the day's most read: the world has noticed."""
    year = time.strftime("%Y", time.gmtime(day_epoch))
    out = []
    for item in body.get("items", []):
        for a in item.get("articles", []):
            title = a.get("article", "")
            if a.get("rank", 9999) <= max_rank and title.startswith(year + "_") and WIKI_WORDS.search(title):
                out.append(
                    {
                        "id": "CAT-WIKI-" + re.sub(r"[^A-Za-z0-9]+", "-", title)[:70].strip("-"),
                        "source": "wikipedia",
                        "kind": "most-read article",
                        "title": title.replace("_", " "),
                        "onset_epoch": day_epoch,
                        "country": None,
                        "tier": "major" if a["rank"] <= 30 else "notable",
                        "facts": {"rank": a["rank"], "views": a.get("views"), "day": _iso(day_epoch, "%Y-%m-%d")},
                        "url": "https://en.wikipedia.org/wiki/" + urllib.parse.quote(title),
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
    if opt["wikipedia"]:
        day = now - now % 86400
        got = False
        for back in (1, 2, 3):  # the list for a day appears some hours after it ends
            d = day - back * 86400
            if d < since - 86400:
                break
            try:
                items += parse_wikipedia(_get(f"{WIKI}/{_iso(d, '%Y/%m/%d')}", retries=2), d, opt["wikipedia_max_rank"])
                got = True
            except RuntimeError:
                pass
        if not got:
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
