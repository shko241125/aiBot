"""Behaviour layer end to end: load the four products, evaluate, turn exceedances into events."""

import math
import time

from . import behaviour, catalog, followup, holiday
from .ioda import BIN, fetch_signal, load_cached
from .model import DAY, find_events, merge_incidents, to_matrix
from .regional import load_population

HISTORY_DAYS = 84  # 10 reference weeks, and two more so the recent weeks can be judged ordinary or not
WARMUP_DAYS = 56  # a replay does not score bins that lack a full set of reference weeks
STALE_HOURS = 6
STATISTICS = {"breadth": "breadth", "country": "peak"}
TIERS = ("notable", "major")


def iso(epoch):
    return time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(epoch))


def cache_name(product):
    return "gtr" if product == "WEB_SEARCH" else f"gtr-{product}"


def load_products(start, end, cache_dir=None):
    data = {}
    for name, product in behaviour.PRODUCTS.items():
        if cache_dir:
            series, _, _ = load_cached(cache_dir, cache_name(product))
            data[name] = {c: {t: v for t, v in pts.items() if start <= t < end} for c, pts in series.items()}
        else:
            data[name] = fetch_signal("gtr", start, end, product=product)
    return data


def run(data, start, end, codes=None, tails=None):
    n = (end - start) // BIN
    codes = codes or behaviour.panel(data, load_population())
    X = {name: to_matrix({c: data[name].get(c, {}) for c in codes}, start, n, BIN) for name in data}
    off = behaviour.utc_offsets(codes, start, n)
    res = behaviour.evaluate(X, off, codes, n, tails)
    res.update(off=off, start=start, n=n, X=X)
    return res


def find(res, thresholds, persist, merge, first=0, last=None):
    """Incidents: exceedances of either statistic, merged when they overlap."""
    events = []
    last = res["n"] if last is None else last
    for stat, key in STATISTICS.items():
        series = [v if first <= t < last else None for t, v in enumerate(res[key])]
        th = thresholds[stat]
        for ev in find_events(series, th["notable"], "up", persist, merge):
            ev.update(statistic=stat, tier="major" if ev["peak_z"] >= th["major"] else "notable")
            events.append(ev)
    incidents = merge_incidents(events, merge)
    for inc in incidents:
        inc["tier"] = "major" if any(e["tier"] == "major" for e in inc["events"]) else "notable"
        # a product was being re-based and was left out: the event stands on the others
        inc["data_hold"] = sorted(p for p, h in res["hold"].items() if any(h[inc["onset"] : inc["end"] + 1]))
    return incidents


def local_clock(res, code, t):
    minutes = ((res["start"] + t * BIN) // 60 + res["off"][code][t] * 30) % 1440
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def local_date(res, code, t):
    return time.strftime("%Y-%m-%d", time.gmtime(res["start"] + (t + res["off"][code][t]) * BIN))


def describe(res, inc, thresholds, top=holiday.SHOWN):
    """What the incident looked like: which countries, at what local time, in which products.
    `top=None` lists every country involved."""
    a, b = inc["onset"], inc["end"]
    best = {}
    for c in res["codes"]:
        row = res["novel"][c]
        t = max(range(a, b + 1), key=row.__getitem__)
        if row[t] > 0:
            best[c] = t
    ranked = sorted(best, key=lambda c: res["novel"][c][best[c]], reverse=True)
    countries = []
    for c in ranked[:top]:
        t = best[c]
        fp = behaviour.fingerprint(res, c, t)
        signs = [v for v in fp.values() if v is not None and abs(v) >= 10]
        up = sum(1 for v in signs if v > 0)
        countries.append(
            {
                "country": c,
                "level": round(res["novel"][c][t], 2),
                "peak_bin": iso(res["start"] + t * BIN),
                "local_date": local_date(res, c, t),
                "local_time": local_clock(res, c, t),
                "direction": "up" if up == len(signs) else "down" if up == 0 else "mixed",
                "change_pct": fp,
            }
        )
    stats = []
    for ev in inc["events"]:
        th = thresholds[ev["statistic"]]
        stats.append(
            {
                "statistic": ev["statistic"],
                "tier": ev["tier"],
                "peak": round(ev["peak_z"], 3),
                "threshold_notable": th["notable"],
                "threshold_major": th["major"],
                "onset": iso(res["start"] + ev["onset"] * BIN),
                "peak_bin": iso(res["start"] + ev["peak"] * BIN),
                "last_exceed_bin": iso(res["start"] + ev["end"] * BIN),
            }
        )
    onset = res["start"] + a * BIN
    return {
        "id": "EVT-" + time.strftime("%Y%m%dT%H%MZ", time.gmtime(onset)),
        "tier": inc["tier"],
        "onset": iso(onset),
        "onset_epoch": onset,
        "last_exceed_bin": iso(res["start"] + b * BIN),
        "until_epoch": res["start"] + (b + 1) * BIN,
        "duration_hours": (b - a + 1) / 2,
        "countries_involved": len(ranked),
        "data_hold": inc["data_hold"],
        "statistics": stats,
        "countries": countries,
    }


def dark_countries(res, first, last):
    """Countries that went dark in the window: context for the analyst, never an event by itself."""
    out = []
    for c in res["codes"]:
        bins = [t for t in range(first, last) if res["dark"][c][t]]
        if bins:
            out.append({"country": c, "first_bin": iso(res["start"] + bins[0] * BIN), "dark_hours": len(bins) / 2})
    return out


def detect(config, as_of=None, cache_dir=None, lookback_hours=12, ledger=None):
    now = int(as_of or time.time())
    end = now - now % BIN
    start = end - HISTORY_DAYS * 86400
    res = run(load_products(start, end, cache_dir), start, end, config["panel"], config["tails"])
    n, codes = res["n"], res["codes"]

    products, newest = {}, []
    for name, mat in res["X"].items():
        last = next((t for t in range(n - 1, -1, -1) if sum(1 for c in codes if mat[c][t] is not None) >= len(codes) / 2), None)
        lag = None if last is None else (end - (start + (last + 1) * BIN)) / 3600
        stale = lag is None or lag > STALE_HOURS
        products[name] = {"last_bin": None if last is None else iso(start + last * BIN), "lag_hours": lag, "stale": stale}
        if not stale:
            newest.append(last)
    live_groups = sum(1 for g in behaviour.GROUPS if any(not products[p]["stale"] for p in g if p in products))
    first = max(0, n - lookback_hours * 2)
    ledger = ledger or []
    result = {"as_of": iso(now), "layer": "behaviour", "status": "DEGRADED", "fire": [], "holidays": [], "known": [], "revisits": [], "products": products}
    cut = min(newest) if live_groups >= 2 else 0  # the newest bin may still be filling: settled bins only
    fire, known, holidays = [], [], []
    if live_groups >= 2:
        for inc in find(res, config["thresholds"], config["persist"], config["merge_bins"], last=cut):
            if inc["end"] < first:
                continue
            item = dict(describe(res, inc, config["thresholds"], top=None), kind="traffic")
            th = config["thresholds"]
            need = th["breadth"].get("notable_countries", 1)
            verdict = holiday.judge(item["countries"], config.get("holidays", {}), need, th["country"]["notable"])
            item["countries"] = item["countries"][: holiday.SHOWN]
            if verdict:
                item["holiday"] = verdict
            if _is_known(item, ledger):
                known.append(item)
            elif verdict and verdict["log_only"]:
                holidays.append(item)  # stays out of the ledger: a later look may still find something odd in it
            else:
                fire.append(item)
        tail = slice(max(0, cut - 12), cut)
        result.update(
            thresholds=config["thresholds"],
            recent={
                "breadth": [None if v is None else round(v, 3) for v in res["breadth"][tail]],
                "country": [None if v is None else round(v, 2) for v in res["peak"][tail]],
            },
            held_products=[p for p, h in res["hold"].items() if any(h[first:cut])],
            dark_countries=dark_countries(res, first, cut),
            quarantined=sorted(c for c in codes if cut and res["quarantine"][c][cut - 1]),
        )
    opt = dict(catalog.DEFAULTS, **config.get("catalog", {}))
    if opt.get("enabled", True):  # events recorded elsewhere, whether or not traffic moved
        events, failed = catalog.fetch(now, opt)
        done = {e["id"] for e in ledger} | {i for e in ledger for i in e.get("also", [])}
        for ev in events:
            onset_bin = (ev["onset_epoch"] - start) // BIN
            seen_until = min(cut, onset_bin + opt["window_bins"])
            view = dict(res, n=seen_until)
            item = dict(
                ev,
                kind="catalog",
                onset=iso(ev["onset_epoch"]),
                until_epoch=ev["onset_epoch"] + opt["window_bins"] * BIN,
                traffic=catalog.traffic_response(view, ev["country"], onset_bin, config["tails"], opt["min_run_bins"], opt["window_bins"]),
            )
            (known if ev["id"] in done or any(i in done for i in ev.get("also", [])) else fire).append(item)
        result["catalog_sources_failed"] = failed
    if live_groups >= 2 or fire:
        result["status"] = "FIRE" if fire else "QUIET"
    # analysed events whose figures are checked again (sentinel/followup.py)
    result.update(fire=fire, holidays=holidays, known=known, revisits=followup.due(ledger, now))
    return result


def _is_known(incident, ledger, slack=6 * 3600, tail=4 * 3600):
    onset = incident["onset_epoch"]
    for entry in ledger:
        if str(entry.get("id", "")).startswith("CAT-"):
            continue  # a catalogue entry is known by its id, never by being close in time
        if abs(entry["onset_epoch"] - onset) <= slack:
            return True
        if entry["onset_epoch"] <= onset <= entry.get("until_epoch", entry["onset_epoch"]) + tail:
            return True
    return False


def handoff(result):
    out = []
    for inc in result["fire"]:
        item = {k: inc[k] for k in ("id", "kind", "tier", "onset", "onset_epoch", "until_epoch")}
        if inc["kind"] == "catalog":
            item.update(source=inc["source"], title=inc["title"], country=inc["country"], traffic=inc["traffic"]["status"])
        else:
            item.update(
                statistics=[{k: s[k] for k in ("statistic", "tier", "peak", "threshold_notable")} for s in inc["statistics"]],
                countries_involved=inc["countries_involved"],
                top_countries=[c["country"] for c in inc["countries"][:3]],
            )
            if inc.get("holiday"):
                item["holiday"] = inc["holiday"]
        out.append(item)
    return {
        "incidents": out,
        "revisits": [r["id"] for r in result.get("revisits", [])],
        "holidays": [holiday.record(inc) for inc in result.get("holidays", [])],
    }


def cache_span(cache_dir):
    start = end = None
    for product in behaviour.PRODUCTS.values():
        _, s, e = load_cached(cache_dir, cache_name(product))
        start, end = (s, e) if start is None else (max(start, s), min(end, e))
    return start, end


def threshold_for(res, stat, budget, persist, merge, first):
    """Smallest threshold at which the scored period holds at most `budget` events."""
    key = STATISTICS[stat]
    series = [v if t >= first else None for t, v in enumerate(res[key])]

    def count(tau):
        return len(find_events(series, tau, "up", persist, merge))

    lo, hi = 0.0, max((v for v in series if v is not None), default=0.0) + 1e-9
    for _ in range(50):
        mid = (lo + hi) / 2
        if count(mid) > budget:
            lo = mid
        else:
            hi = mid
    return hi, count(hi)


def calibrate(cache_dir, budgets, scored_from=None, persist=2, merge=8):
    start, end = cache_span(cache_dir)
    res = run(load_products(start, end, cache_dir), start, end)
    first = (max(scored_from or 0, start + WARMUP_DAYS * 86400) - start) // BIN
    days = sum(1 for v in res["breadth"][first:] if v is not None) / DAY
    n_codes = len(res["codes"])
    thresholds, counts = {}, {}
    for stat in STATISTICS:
        thresholds[stat], counts[stat] = {}, {}
        for tier in TIERS:
            tau, got = threshold_for(res, stat, round(budgets[tier] * days / 365), persist, merge, first)
            if stat == "breadth":  # a count of countries: put the cut half-way between two counts
                need = math.ceil(tau * n_codes - 1e-9)
                tau = round((need - 0.5) / n_codes, 4)
                thresholds[stat][tier + "_countries"] = need
            else:
                tau = math.ceil(tau * 20) / 20
            thresholds[stat][tier] = tau
            counts[stat][tier] = got
    config = {
        "layer": "behaviour",
        "calibrated_at": iso(time.time()),
        "history": {"from": iso(start), "until": iso(end), "scored_from": iso(start + first * BIN), "scored_days": round(days, 1)},
        "persist": persist,
        "merge_bins": merge,
        "budget_events_per_year": budgets,
        "thresholds": thresholds,
        "events_in_scored_period": counts,
        "panel": res["codes"],
        "tails": {p: {c: None if q is None else round(q, 5) for c, q in row.items()} for p, row in res["tails"].items()},
    }
    return config, res, first
