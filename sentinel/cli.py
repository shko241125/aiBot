"""Command line: python -m sentinel {detect,calibrate,fetch,ledger}."""

import argparse
import calendar
import json
import math
import os
import sys
import time

from . import behaviour, followup, ioda, pipeline, regional, watch
from .evt import calibrate_signal
from .model import SIGNALS, attribution, find_events, merge_incidents

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(ROOT, "config", "thresholds.json")  # connectivity layer
BEHAVIOUR_CONFIG = os.path.join(ROOT, "config", "behaviour.json")
BUDGETS = {"notable": 24, "major": 6}  # trusted events per year, per statistic
LEDGER = os.path.join(ROOT, "ledger", "incidents.jsonl")
K_FLOOR = 3.5  # Iglewicz & Hoaglin's modified z-score cut: never go below the textbook value


def parse_time(text):
    if text is None:
        return None
    if text.isdigit():
        return int(text)
    return calendar.timegm(time.strptime(text.rstrip("Z"), "%Y-%m-%dT%H:%M"))


def read_ledger(path):
    if not os.path.exists(path):
        return []
    with open(path) as fh:
        return [json.loads(line) for line in fh if line.strip()]


def config_path(args):
    return args.config or (BEHAVIOUR_CONFIG if args.layer == "behaviour" else CONFIG)


LOOKBACK_HOURS = {"behaviour": 36, "connectivity": 12}


def cmd_detect(args):
    with open(config_path(args)) as fh:
        config = json.load(fh)
    if args.lookback_hours is None:
        args.lookback_hours = LOOKBACK_HOURS[args.layer]
    if args.layer == "behaviour":
        result = watch.detect(config, parse_time(args.as_of), args.cache, args.lookback_hours, read_ledger(args.ledger))
        print(json.dumps(result, indent=2))
        if args.handoff:
            with open(args.handoff, "w") as fh:
                json.dump(watch.handoff(result), fh, separators=(",", ":"))
        line = f"SENTINEL_STATUS={result['status']} new_incidents={len(result['fire'])} revisits_due={len(result['revisits'])} as_of={result['as_of']}"
        if result["holidays"]:  # logged without an analysis (sentinel/holiday.py)
            line += f" holidays={len(result['holidays'])}"
        stale = [f"{name}@{p['last_bin']}" for name, p in result["products"].items() if p["stale"]]
        print(line + (" stale=" + ",".join(stale) if stale else ""))
        return
    result = pipeline.detect(
        config,
        as_of=parse_time(args.as_of),
        cache_dir=args.cache,
        lookback_hours=args.lookback_hours,
        ledger=read_ledger(args.ledger),
    )
    print(json.dumps(result, indent=2))
    if args.handoff:
        with open(args.handoff, "w") as fh:
            json.dump(handoff(result), fh, separators=(",", ":"))
    line = f"SENTINEL_STATUS={result['status']} new_incidents={len(result['fire'])} as_of={result['as_of']}"
    stale = [ds for ds, s in result["signals"].items() if s["stale"]]
    if stale:  # a stale signal is not evaluated: say so even when the others are quiet
        line += " stale=" + ",".join(f"{ds}@{result['signals'][ds]['last_bin']}" for ds in stale)
    print(line)


def handoff(result):
    """Compact pointer to the new incidents, passed to the analysis task when it is fired."""
    return {
        "incidents": [
            {
                "id": inc["id"],
                "onset": inc["onset"],
                "onset_epoch": inc["onset_epoch"],
                "until_epoch": inc["until_epoch"],
                "planes": inc["planes"],
                "corroborated": inc["corroborated"],
                "events": [
                    {
                        "signal": ev["signal"],
                        "kind": ev["kind"],
                        "direction": ev["direction"],
                        "peak_z": ev["peak_z"],
                        "threshold_k": ev["threshold_k"],
                        "peak_change_pct": ev["peak_change_pct"],
                        "top_countries": [c["country"] for c in ev["top_countries"][:3]],
                    }
                    for ev in inc["events"]
                ],
            }
            for inc in result["fire"]
        ]
    }


def cmd_fetch(args):
    end = int(time.time())
    end -= end % 86400
    start = end - args.days * 86400
    codes = ioda.country_codes()
    if args.layer == "behaviour":
        for name, product in behaviour.PRODUCTS.items():
            series = ioda.fetch_signal("gtr", start, end, codes, product=product)
            ioda.save_cache(args.cache, watch.cache_name(product), series, start, end)
            print(f"{name}: {len(series)} countries, {sum(len(p) for p in series.values())} points", file=sys.stderr)
        return
    for ds in pipeline.ORDER:
        series = ioda.fetch_signal(ds, start, end, codes)
        ioda.save_cache(args.cache, ds, series, start, end)
        print(f"{ds}: {len(series)} countries, {sum(len(p) for p in series.values())} points", file=sys.stderr)


def choose_k(cal):
    """The larger of the empirical and the GPD return level, never below the conventional 3.5
    robust-z cut, rounded up to 0.25. A GPD shape >= 1 has no finite mean, so it is not used."""
    candidates = [K_FLOOR, cal["empirical_k"] or K_FLOOR]
    if cal["gpd"] and cal["gpd"]["xi"] < 1:
        candidates.append(cal["gpd"]["return_level"])
    return math.ceil(max(candidates) * 4) / 4


def calibrate_regional(res, period_days):
    """Fit each plane's noise scaling law, then set its threshold like any other signal."""
    population = regional.load_population()
    preps = {ds: regional.prepare(res[ds]["mat"]) for ds in regional.PLANES}
    pop = regional.people(population, preps["ping-slash24"]["level"])
    planes = {}
    for ds, spec in regional.PLANES.items():
        prep = preps[ds]
        law = regional.fit_scaling_law(prep["noise"], population)
        kappa = math.sqrt(2 * math.log(sum(1 for c in prep["noise"] if pop.get(c, 0) > 0)))
        score, mask = regional.score_series(prep, pop, law, kappa, spec["guard"])
        cal = calibrate_signal(score, "up", None, period_days, k_max=1e5)
        k = choose_k(cal)
        own = sorted(prep["noise"].values())
        typical_noise = own[len(own) // 2]
        planes[ds] = {
            "a": round(law["a"], 5),
            "alpha": round(law["alpha"], 4),
            "beta": round(1 / (1 - law["alpha"]), 2),
            "kappa": round(kappa, 3),
            "k": k,
            "regions_in_fit": law["regions"],
            "min_population": round(regional.min_population(law, k)),
            "masked_common_mode_bins": sum(mask),
            # relative deficit needed by a region of this population with typical own noise
            "threshold_pct_by_population": {
                label: round(min(regional.region_threshold(law, kappa, k, p, typical_noise), 9.99) * 100, 1)
                for label, p in (("1M", 1e6), ("10M", 1e7), ("100M", 1e8), ("1B", 1e9))
            },
            "calibration": cal,
        }
    return {"period_days_per_plane": period_days, "population": "data/population.json", "planes": planes}


def print_incident(inc):
    stats = ", ".join(f"{s['statistic']} {s['peak']} (>= {s['threshold_' + s['tier']]})" for s in inc["statistics"])
    hold = f"  [left out, being re-based: {', '.join(inc['data_hold'])}]" if inc["data_hold"] else ""
    print(f"{inc['onset']}  {inc['duration_hours']:5.1f} h  {inc['tier']:7s}  {inc['countries_involved']:3d} countries  {stats}{hold}")
    for c in inc["countries"][:5]:
        fp = " ".join(f"{k[0].upper()}{v:+d}" if v is not None else f"{k[0].upper()} ." for k, v in c["change_pct"].items())
        print(f"      {c['country']} level {c['level']:5.2f} surge {c.get('surge', 0):5.2f} at {c['local_time']} local  {fp}")


def calibrate_behaviour(args):
    budgets = {"notable": args.notable_per_year, "major": args.major_per_year}
    config, _, _ = watch.calibrate(args.cache, budgets, parse_time(args.scored_from))
    out = args.out or BEHAVIOUR_CONFIG
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as fh:
        json.dump(config, fh, indent=1)
        fh.write("\n")
    h = config["history"]
    print(f"panel: {len(config['panel'])} countries; scored {h['scored_days']} days from {h['scored_from']}")
    for stat, th in config["thresholds"].items():
        print(f"{stat:8s} {th}  events in scored period: {config['events_in_scored_period'][stat]}")


def backtest_behaviour(args):
    """Replay a history dump: which events would have fired?"""
    with open(config_path(args)) as fh:
        config = json.load(fh)
    start, end = watch.cache_span(args.cache)
    res = watch.run(watch.load_products(start, end, args.cache), start, end, config["panel"], config["tails"])
    first = (max(parse_time(args.scored_from) or 0, start + watch.WARMUP_DAYS * 86400) - start) // ioda.BIN
    incidents = watch.find(res, config["thresholds"], config["persist"], config["merge_bins"], first=first)
    items = [watch.describe(res, inc, config["thresholds"]) for inc in incidents]
    if args.json:
        with open(args.json, "w") as fh:
            json.dump(items, fh, indent=1)
    days = sum(1 for v in res["breadth"][first:] if v is not None) / 48
    print(f"{len(items)} events in {days:.0f} scored days = {len(items) / days * 365:.1f} per year "
          f"({sum(1 for i in items if i['tier'] == 'major')} major)\n")
    for inc in items:
        print_incident(inc)


def cmd_calibrate(args):
    if args.layer == "behaviour":
        return calibrate_behaviour(args)
    start = end = None
    for ds in pipeline.ORDER:
        _, s, e = ioda.load_cached(args.cache, ds)
        start, end = (s, e) if start is None else (max(start, s), min(end, e))
    res = pipeline.analyse(pipeline.load_window(start, end, args.cache), start, end)
    n_signals = len(res)
    config = {
        "period_days_per_signal": args.period_days,
        "persist": 2,
        "merge_bins": 8,
        "calibrated_at": pipeline.iso(time.time()),
        "history": {"from": pipeline.iso(start), "until": pipeline.iso(end)},
        "expected_events_per_30d_total": round(
            30 / args.period_days * n_signals + 30 / args.regional_period_days * len(regional.PLANES), 2
        ),
        "signals": {},
    }
    for ds, r in res.items():
        cal = calibrate_signal(r["z"], SIGNALS[ds]["sides"], r["mask"], args.period_days)
        sig = sorted(v for v in r["sigma"] if v is not None)
        sigma = sig[len(sig) // 2]
        k = choose_k(cal)
        config["signals"][ds] = {
            "k": k,
            "sides": SIGNALS[ds]["sides"],
            "sigma_pct_median": round(sigma * 100, 4),
            # smallest sustained world-level change that reaches the threshold
            "min_detectable_drop_pct": round((math.exp(-k * sigma) - 1) * 100, 3),
            "min_detectable_rise_pct": round((math.exp(k * sigma) - 1) * 100, 3) if SIGNALS[ds]["sides"] == "both" else None,
            "masked_common_mode_bins": sum(r["mask"]),
            "calibration": cal,
        }
    config["regional"] = calibrate_regional(res, args.regional_period_days)
    out = args.out or CONFIG
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as fh:
        json.dump(config, fh, indent=2)
        fh.write("\n")
    for ds, c in config["signals"].items():
        cal = c["calibration"]
        print(
            f"{ds:13s} k={c['k']:<6} sigma={c['sigma_pct_median']}%  min_drop={c['min_detectable_drop_pct']}%  "
            f"gpd={cal['gpd']}  P(exceed 3.5)={cal['exceed_frac_at_3p5']} (gaussian {cal['gaussian_frac_at_3p5']})"
        )
    for ds, c in config["regional"]["planes"].items():
        print(
            f"{ds + '/regional':22s} k={c['k']:<7} sigma_people = {c['a']} * P^{c['alpha']}  beta={c['beta']}  "
            f"kappa={c['kappa']}  min_population={c['min_population']:,}  threshold%={c['threshold_pct_by_population']}  "
            f"emp={c['calibration']['empirical_k']} gpd={c['calibration']['gpd']}"
        )


def cmd_backtest(args):
    """Replay the whole history dump: which incidents would have fired?"""
    if args.layer == "behaviour":
        return backtest_behaviour(args)
    with open(config_path(args)) as fh:
        config = json.load(fh)
    start = end = None
    for ds in pipeline.ORDER:
        _, s, e = ioda.load_cached(args.cache, ds)
        start, end = (s, e) if start is None else (max(start, s), min(end, e))
    res = pipeline.analyse(pipeline.load_window(start, end, args.cache), start, end)
    t2e = lambda t: start + t * ioda.BIN  # noqa: E731
    events = []
    days = 0.0
    for ds, r in res.items():
        days = max(days, sum(1 for v in r["z"] if v is not None) / 48)
        k = config["signals"][ds]["k"]
        found = find_events(r["z"], k, SIGNALS[ds]["sides"], config["persist"], config["merge_bins"], r["mask"])
        for ev in found:
            ev.update(
                signal=ds,
                change=(math.exp(r["r"][ev["peak"]]) - 1) * 100,
                top=attribution(r["mat"], r["info"]["panel"], ev["peak"], ev["direction"], r["info"]["contrib"], top=3),
            )
        events += found
        print(f"{ds:13s} k={k:<6} events={len(found):3d}  masked_common_mode_bins={sum(r['mask'])}")
    reg = pipeline.regional_layer(res, config.get("regional"))
    for ds in reg:
        found = pipeline.regional_events(res, reg, ds, reg[ds]["score"], config["persist"], config["merge_bins"])
        events += found
        print(f"{ds + '/regional':22s} k={reg[ds]['law']['k']:<7} events={len(found):3d}  masked_common_mode_bins={sum(reg[ds]['mask'])}")
    incidents = merge_incidents(events, config["merge_bins"])
    print(f"\n{len(incidents)} incidents in {days:.0f} evaluated days = {len(incidents) / days * 30:.2f} per 30 days\n")
    for inc in incidents:
        print(f"{pipeline.iso(t2e(inc['onset']))}  {(inc['end'] - inc['onset'] + 1) / 2:5.1f} h")
        for ev in inc["events"]:
            if ev.get("kind") == "regional":
                top = ", ".join(
                    f"{a['country']} {a['change_pct']:+.0f}% (needs {a['threshold_pct']:+.0f}%, {a['people_equiv_m']:.1f}M people-equiv)"
                    for a in ev["attribution"][:3]
                )
                seen = ", ".join(f"{o} {v['change_pct']:+.0f}%" for o, v in ev["supporting"].items())
                print(f"    {ev['signal']:22s} score={ev['peak_z']:8.1f}  {top}   | same country elsewhere: {seen}")
            else:
                top = ", ".join(f"{a['country']} {a['share']:.0%} ({a['change_pct']:+.0f}%)" for a in ev["top"])
                print(f"    {ev['signal']:22s} z={ev['peak_z']:+8.1f}  world {ev['change']:+7.3f}%   {top}")


def cmd_ledger(args):
    entries = read_ledger(args.ledger)
    entry = next((e for e in entries if e["id"] == args.id), None)
    if entry is None:
        if args.onset_epoch is None:
            sys.exit("new ledger entry needs --onset-epoch")
        entry = {"id": args.id, "onset_epoch": args.onset_epoch, "claimed_at": pipeline.iso(time.time())}
        entries.append(entry)
    now = int(time.time())
    for key in ("until_epoch", "status", "classification", "report"):
        value = getattr(args, key)
        if value is not None:
            entry[key] = value
    if args.revision or args.checked or args.final or args.check_at:
        if not followup.eligible(entry) and not args.check_at:
            sys.exit(f"{args.id} is not followed up (status {entry.get('status')}, classification {entry.get('classification')})")
        check_at = None if not args.check_at else now if args.check_at == "now" else parse_time(args.check_at)
        followup.apply(entry, now, args.revision, args.checked, args.final, check_at)
    elif args.status == "done":
        followup.on_close(entry, now)
    entry["updated_at"] = pipeline.iso(now)
    os.makedirs(os.path.dirname(args.ledger), exist_ok=True)
    with open(args.ledger, "w") as fh:
        for e in entries:
            fh.write(json.dumps(e, sort_keys=True) + "\n")
    print(json.dumps(entry, sort_keys=True))


def main(argv=None):
    parser = argparse.ArgumentParser(prog="sentinel", description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    layer = argparse.ArgumentParser(add_help=False)
    layer.add_argument(
        "--layer",
        choices=["behaviour", "connectivity"],
        default="behaviour",
        help="behaviour: societal events in how people use the Internet (default); connectivity: outages",
    )
    layer.add_argument("--config", help="thresholds file (default: the layer's file under config/)")

    p = sub.add_parser("detect", parents=[layer], help="evaluate the latest settled bins and report new incidents")
    p.add_argument("--ledger", default=LEDGER)
    p.add_argument("--as-of", help="evaluate as of this UTC time (YYYY-MM-DDTHH:MM or epoch)")
    p.add_argument("--cache", help="read history from a `fetch` dump instead of the network")
    p.add_argument(
        "--lookback-hours",
        type=int,
        help="report events that ended within this many hours (behaviour 36, connectivity 12): "
        "36 h lets the next good observation cover up to 24 h of failed ones",
    )
    p.add_argument("--handoff", help="also write a compact summary of new incidents to this file")
    p.set_defaults(func=cmd_detect)

    p = sub.add_parser("fetch", parents=[layer], help="download history for calibration")
    p.add_argument("--days", type=int, default=196)
    p.add_argument("--cache", required=True)
    p.set_defaults(func=cmd_fetch)

    p = sub.add_parser("calibrate", parents=[layer], help="derive thresholds from a history dump")
    p.add_argument("--cache", required=True)
    p.add_argument("--period-days", type=float, default=30.0, help="connectivity: one event per signal per this many days")
    p.add_argument("--regional-period-days", type=float, default=30.0)
    p.add_argument("--notable-per-year", type=float, default=BUDGETS["notable"], help="behaviour: events per statistic")
    p.add_argument("--major-per-year", type=float, default=BUDGETS["major"])
    p.add_argument("--scored-from", help="behaviour: first UTC time that counts towards the budget")
    p.add_argument("--out")
    p.set_defaults(func=cmd_calibrate)

    p = sub.add_parser("backtest", parents=[layer], help="replay a history dump with the current thresholds")
    p.add_argument("--cache", required=True)
    p.add_argument("--scored-from")
    p.add_argument("--json", help="behaviour: also write the events to this file")
    p.set_defaults(func=cmd_backtest)

    p = sub.add_parser("ledger", help="claim or update an incident so it is not fired twice")
    p.add_argument("id")
    p.add_argument("--ledger", default=LEDGER)
    p.add_argument("--onset-epoch", type=int)
    p.add_argument("--until-epoch", type=int)
    p.add_argument("--status", choices=["analyzing", "done"])
    p.add_argument("--classification")
    p.add_argument("--report")
    p.add_argument("--revision", help="follow-up: one line saying what changed since the last report")
    p.add_argument("--checked", action="store_true", help="follow-up: checked, nothing material changed")
    p.add_argument("--final", action="store_true", help="follow-up: figures are final, stop checking")
    p.add_argument("--check-at", help="follow-up: schedule the next check (YYYY-MM-DDTHH:MM, epoch or 'now')")
    p.set_defaults(func=cmd_ledger)

    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
