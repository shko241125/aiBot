"""Turn raw per-country signals into world-level z-scores, events and incidents."""

import math
import time

from . import regional
from .ioda import BIN, fetch_signal, load_cached
from .model import (
    SIGNALS,
    attribution,
    common_mode,
    find_events,
    global_series,
    merge_incidents,
    panel_medians,
    to_matrix,
    zscores,
)

ORDER = ["ping-slash24", "gtr", "bgp", "merit-nt"]  # ping first: it supplies the gtr weights
HISTORY_DAYS = 56  # 28 d of seasonal references + 28 d of residuals for the scale
CM_PREFILTER = 3.0  # common-mode test is only evaluated where z <= -3
STALE_HOURS = 6


def iso(epoch):
    return time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(epoch))


def load_window(start, end, cache_dir=None):
    data = {}
    for ds in ORDER:
        if cache_dir:
            series, _, _ = load_cached(cache_dir, ds)
            data[ds] = {c: {t: v for t, v in pts.items() if start <= t < end} for c, pts in series.items()}
        else:
            data[ds] = fetch_signal(ds, start, end)
    return data


def analyse(data, start, end):
    n = (end - start) // BIN
    out = {}
    ping_weights = None
    for ds in ORDER:
        if ds not in data:
            continue
        spec = SIGNALS[ds]
        mat = to_matrix(data[ds], start, n, BIN)
        if ds == "ping-slash24":
            ping_weights = panel_medians(mat)
        x, info = global_series(mat, spec["kind"], ping_weights if spec["kind"] == "index" else None)
        res = zscores(x)
        mask = [False] * n
        cm = {}
        if spec["common_mode"]:
            for t, v in enumerate(res["z"]):
                if v is not None and v <= -CM_PREFILTER:
                    world, typical, artifact = common_mode(mat, info["panel"], t)
                    if artifact:
                        mask[t] = True
                        cm[t] = (world, typical)
        out[ds] = dict(res, x=x, mat=mat, info=info, mask=mask, cm=cm)
    return out


def regional_layer(res, cfg):
    """Score the user-facing planes region by region (sentinel/regional.py)."""
    if not cfg or "ping-slash24" not in res:
        return {}
    preps = {ds: regional.prepare(res[ds]["mat"]) for ds in regional.PLANES if ds in res}
    pop = regional.people(regional.load_population(), preps["ping-slash24"]["level"])
    out = {}
    for ds, law in cfg["planes"].items():
        if ds in preps:
            score, mask = regional.score_series(preps[ds], pop, law, law["kappa"], regional.PLANES[ds]["guard"])
            out[ds] = {"prep": preps[ds], "score": score, "mask": mask, "pop": pop, "law": law}
    return out


def regional_events(res, reg, ds, score, persist, merge):
    """Events of one plane's regional statistic, with the regions that carry them."""
    r = reg[ds]
    law = r["law"]
    found = find_events(score, law["k"], "up", persist, merge)
    for ev in found:
        t = ev["peak"]
        regions = regional.top_regions(r["prep"], r["pop"], law, law["kappa"], law["k"], t)
        lead = regions[0]["country"] if regions else None
        support = {}
        for other in res:
            if other != ds and lead:
                seen = regional.deficit_near(res[other]["mat"], lead, t)
                if seen:
                    support[other] = seen
        ev.update(
            signal=ds + "/regional",
            kind="regional",
            plane=SIGNALS[ds]["plane"],
            k=law["k"],
            peak_change_pct=regions[0]["change_pct"] if regions else None,
            attribution=regions,
            supporting=support,
        )
    return found


def _pct(log_ratio):
    return round((math.exp(log_ratio) - 1) * 100, 3)


def detect(config, as_of=None, cache_dir=None, lookback_hours=12, ledger=None):
    now = int(as_of or time.time())
    end = now - now % BIN
    start = end - HISTORY_DAYS * 86400
    n = (end - start) // BIN
    res = analyse(load_window(start, end, cache_dir), start, end)
    t2e = lambda t: start + t * BIN  # noqa: E731

    signals = {}
    events = []
    suppressed = []
    newest = {}
    for ds, r in res.items():
        k = config["signals"][ds]["k"]
        valid = [t for t, v in enumerate(r["x"]) if v is not None]
        if not valid:
            signals[ds] = {"k": k, "stale": True, "last_bin": None}
            continue
        last = newest[ds] = valid[-1]
        z = list(r["z"])
        z[last] = None  # newest bin may still be filling: evaluate settled bins only
        lag_h = (end - t2e(last + 1)) / 3600
        signals[ds] = {
            "plane": SIGNALS[ds]["plane"],
            "k": k,
            "last_bin": iso(t2e(last)),
            "lag_hours": round(lag_h, 1),
            "stale": lag_h > STALE_HOURS,
            "sigma_pct": None if r["sigma"][last] is None else round(r["sigma"][last] * 100, 4),
            "recent_z": [None if v is None else round(v, 1) for v in z[max(0, last - 12) : last]],
        }
        if signals[ds]["stale"]:
            continue
        for ev in find_events(z, k, SIGNALS[ds]["sides"], config["persist"], config["merge_bins"], r["mask"]):
            p = ev["peak"]
            ev.update(
                signal=ds,
                plane=SIGNALS[ds]["plane"],
                k=k,
                kind="world",
                peak_change_pct=_pct(r["r"][p]),
                attribution=attribution(r["mat"], r["info"]["panel"], p, ev["direction"], r["info"]["contrib"]),
            )
            events.append(ev)
        for t in range(max(0, n - lookback_hours * 2), n):
            if r["mask"][t] and z[t] is not None and z[t] <= -k:
                world, typical = r["cm"][t]
                suppressed.append(
                    {"signal": ds, "bin": iso(t2e(t)), "z": round(z[t], 1), "world_pct": _pct(world), "typical_country_pct": _pct(typical)}
                )

    reg = regional_layer(res, config.get("regional"))
    for ds, r in reg.items():
        if ds not in newest or signals[ds]["stale"]:
            continue
        score = list(r["score"])
        for t in range(newest[ds], n):
            score[t] = None  # settled bins only, as for the world statistic
        signals[ds]["regional"] = {
            "k": r["law"]["k"],
            "recent_score": [None if v is None else round(v, 1) for v in score[max(0, newest[ds] - 12) : newest[ds]]],
        }
        events += regional_events(res, reg, ds, score, config["persist"], config["merge_bins"])

    fire, known = [], []
    for inc in merge_incidents(events, config["merge_bins"]):
        if inc["end"] < n - lookback_hours * 2:
            continue
        onset = t2e(inc["onset"])
        item = {
            "id": "INC-" + time.strftime("%Y%m%dT%H%MZ", time.gmtime(onset)),
            "onset": iso(onset),
            "onset_epoch": onset,
            "detected_bin": iso(t2e(inc["detect"])),
            "last_exceed_bin": iso(t2e(inc["end"])),
            "until_epoch": t2e(inc["end"] + 1),
            "planes": sorted({e["plane"] for e in inc["events"]}),
            "corroborated": len({e["plane"] for e in inc["events"]}) >= 2,
            "events": [
                {
                    "signal": e["signal"],
                    "kind": e["kind"],
                    "direction": "down" if e["kind"] == "regional" or e["direction"] < 0 else "up",
                    "onset": iso(t2e(e["onset"])),
                    "last_exceed_bin": iso(t2e(e["end"])),
                    "peak_bin": iso(t2e(e["peak"])),
                    "peak_z": round(e["peak_z"], 1),
                    "strength_z": round(e["strength"], 1),
                    "threshold_k": e["k"],
                    "peak_change_pct": e["peak_change_pct"],
                    "top_countries": e["attribution"],
                    **({"supporting": e["supporting"]} if e["kind"] == "regional" else {}),
                }
                for e in inc["events"]
            ],
        }
        (known if _is_known(item, ledger or []) else fire).append(item)

    live = [s for s in signals.values() if not s["stale"]]
    status = "DEGRADED" if not live else ("FIRE" if fire else "QUIET")
    return {
        "as_of": iso(now),
        "status": status,
        "fire": fire,
        "known": known,
        "suppressed_artifacts": suppressed,
        "signals": signals,
    }


def _is_known(incident, ledger, slack=6 * 3600, tail=4 * 3600):
    onset = incident["onset_epoch"]
    for entry in ledger:
        if abs(entry["onset_epoch"] - onset) <= slack:
            return True
        if entry["onset_epoch"] <= onset <= entry.get("until_epoch", entry["onset_epoch"]) + tail:
            return True
    return False
