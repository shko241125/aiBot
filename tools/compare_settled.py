"""Which surge events does SETTLED_DAYS add or remove in a history dump?

usage: python3 tools/compare_settled.py CACHE_DIR [SCORED_FROM]      (SCORED_FROM: YYYY-MM-DD)
Reads a `sentinel fetch` dump, evaluates it once with the stored configuration and compares the
incidents without and with the settled-level reading (docs/BEHAVIOUR.md, section 14). Changes nothing.
"""

import calendar
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from sentinel import behaviour, watch  # noqa: E402
from sentinel.ioda import BIN  # noqa: E402


def main():
    cache = sys.argv[1]
    with open(os.path.join(ROOT, "config", "behaviour.json")) as fh:
        config = json.load(fh)
    start, end = watch.cache_span(cache)
    since = start + watch.WARMUP_DAYS * 86400
    if len(sys.argv) > 2:
        since = max(since, calendar.timegm(time.strptime(sys.argv[2], "%Y-%m-%d")))
    res = watch.run(watch.load_products(start, end, cache), start, end, config["panel"], config["tails"], config["surge_tails"])
    night = behaviour.night_bins(start, res["off"], res["n"])
    found, days = {}, behaviour.SETTLED_DAYS
    for label, value in (("without", None), ("with", days)):
        behaviour.SETTLED_DAYS = value
        res["surge"], res["surge_peak"] = behaviour.surge(res, config["surge_tails"], night=night)
        incidents = watch.find(res, config["thresholds"], config["persist"], config["merge_bins"], first=(since - start) // BIN)
        found[label] = {e["id"]: e for e in (watch.describe(res, i, config["thresholds"]) for i in incidents)}
    print(f"{watch.iso(since)} to {watch.iso(end)}: {len(found['without'])} incidents without, {len(found['with'])} with SETTLED_DAYS={days}")
    for label, other, sign in (("with", "without", "+"), ("without", "with", "-")):
        for key, e in found[label].items():
            twin = found[other].get(key)
            if twin and twin["tier"] == e["tier"] and [s["statistic"] for s in twin["statistics"]] == [s["statistic"] for s in e["statistics"]]:
                continue
            top = "; ".join(f"{c['country']} {c['local_date']} {c['local_time']} surge {c['surge']} {c['change_pct']}" for c in e["countries"][:3])
            print(sign, key, e["tier"], ",".join(s["statistic"] for s in e["statistics"]), "|", top)


if __name__ == "__main__":
    main()
