"""Behaviour layer: societal events seen as changes in how people use the Internet.

The connectivity layer asks "is the network broken?". This layer asks "are people doing
something unusual?": a final being watched, a holiday, a night of breaking news, a country
jolted by an earthquake. It reads four Google products per country, because they answer
different questions (Search: looking for information, YouTube: watching, Maps: moving about,
Gmail: working), and an event shows as a pattern across them rather than as a loss.

For each country and product, in 30-minute bins:

    expectation   median of the same local weekday slot in the 4 most recent ordinary weeks
                  (or in the last 4 weeks, if that explains the bin better), times the
                  country's level over the previous 24 h
    deviation     d = log(actual / expectation)
    own scale     q = max(99th percentile of |d| in ordinary bins, 3.2 robust sigmas)
    evidence      u = |d| / q, counted only when u >= 1

A country is unusual when two independent evidence groups agree (Search/Maps, YouTube, Gmail);
its level is the second largest group value. Two world statistics follow: the share of
countries that are unusual at once (breadth), and the highest single-country level.
Derivation, sources and measured limits: docs/BEHAVIOUR.md.
"""

import json
import math
import os
from statistics import median

from .model import DAY, MAD_TO_SIGMA, WEEK

PRODUCTS = {"search": "WEB_SEARCH", "youtube": "YOUTUBE", "maps": "MAPS", "gmail": "GMAIL"}
GROUPS = (("search", "maps"), ("youtube",), ("gmail",))  # Search and Maps share Google-side artifacts
MIN_POPULATION = 5e6
EXCLUDE = {"CN"}  # Google products are blocked: the residue is not the population's behaviour

REF_WEEKS, REF_USE, REF_NEED = 10, 4, 2
LEVEL_WINDOW, LEVEL_GUARD, LEVEL_STRIDE, LEVEL_NEED = DAY, 4, 4, DAY // 2
TAIL_QUANTILE = 0.99
KAPPA = 3.2  # sqrt(2 ln 123) = 3.1: the largest of 123 Gaussian values is rarely beyond it
LN_BLACKOUT = math.log(0.4)  # a product at 40% of expectation or less
DARK_RULE = "three"  # see is_dark; "two" was the rule before 2026-12-26
STEP = math.log(1 / 0.6)  # a one-bin jump by a factor 1/0.6
MASS_STEP, MIN_OFFSETS, HOLD_BINS = 8, 4, DAY
QUARANTINE_BINS = 14 * DAY
REPEAT_SLACK = 3  # bins: "the same clock time" means within 1.5 h
REPEAT_RATIO = 1.5
MIN_PANEL = 0.8

# Simultaneous surge: a country whose products all jump at once, as when people are woken in the
# night by an attack, an explosion or an earthquake (docs/BEHAVIOUR.md, section 14)
SURGE_QUANTILE = 0.995  # a product's own rise at night that only one bin in 200 exceeds
SURGE_NIGHT = 6  # local hours 00:00-06:00, when the products swing most: the scale is set there
SURGE_PRODUCTS = 3  # the third-largest rise counts: three products together, not one
# After a day that was low for everyone (a holiday, a national blackout, a fast) the 24-hour level
# is low, and an ordinary hour reads as a rise once that level is taken out; after a high day an
# ordinary hour reads as a fall. A change therefore counts at most this many times its size before
# the level correction, in the same direction: in the surge and in the country level (and so in
# breadth). None switches the cap off.
REBOUND = 2.0
SURGE_REBOUND = LEVEL_REBOUND = REBOUND
# A product can also step down for good. Its change before the level correction then stays negative
# until the 4-week reference has caught up, and the cap alone counts every real rise as zero for
# two to three weeks. At night a rise that the cap would cut is therefore also measured against
# the product's own last SETTLED_DAYS days at the same clock time (own_rise). None: off.
SETTLED_DAYS = 7
SETTLED_MARGIN = 1.5  # own night scales below the usual where such a rise stops counting
OFFSETS_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "utc_offsets.json")


def bounded(d):
    """Symmetric change in [-1, 1]: -0.5 is "half gone", +0.5 is "half of what is there is new"."""
    r = math.exp(d)
    return (r - 1) / max(r, 1.0)


def utc_offsets(codes, start, n, step=1800, path=OFFSETS_FILE):
    """{code: [UTC offset in bins] * n}; countries missing from the table are treated as UTC."""
    with open(path) as fh:
        table = json.load(fh)["countries"]
    out = {}
    for code in codes:
        row = [0] * n
        for since, minutes in table.get(code, {"offsets": []})["offsets"]:
            first = max(0, -(-(since - start) // step))
            if first < n:
                row[first:] = [round(minutes * 60 / step)] * (n - first)
        out[code] = row
    return out


def references(row, soft, hard, off, t):
    """Two expectations for bin t, each the median of the same local weekday slot in four weeks:
    `usual` over the most recent ordinary weeks, `recent` over the most recent weeks whatever
    they were (unless dark).

    `soft` marks bins that differed from the usual; they do not count as ordinary. The two
    expectations differ only while a regime is under way or just over: three weeks into Ramadan
    the nights match `recent`, and the week after it they match `usual` again. Neither is news.
    """
    clean, lit = [], []
    here = off[t]
    for k in range(1, REF_WEEKS + 1):
        base = t - WEEK * k
        if base < 0:
            break
        i = max(base + here - off[base], 0)  # same local time across a clock change
        v = row[i]
        if v is None or hard[i]:
            continue
        if len(lit) < REF_USE:
            lit.append(v)
        if not soft[i]:
            clean.append(v)
            if len(clean) == REF_USE:
                break
    usual = median(clean) if len(clean) >= REF_NEED else None
    recent = median(lit) if len(lit) >= REF_NEED else None
    return usual, recent


def log_ratios(x, usual, recent):
    """log(actual / expectation): against the usual, and against whichever expectation
    explains the bin better."""
    if x is None or x <= 0:
        return None, None
    a = math.log(x / usual) if usual is not None and usual > 0 else None
    b = math.log(x / recent) if recent is not None and recent > 0 else None
    if a is None or b is None:
        one = b if a is None else a
        return one, one
    return a, (a if abs(a) <= abs(b) else b)


def is_dark(values):
    """A country is dark (shutdown, blackout) when its products collapse together.

    `values` maps product to log ratio for one bin (None: no data). Three products at 40% of
    expectation or less are needed, or every product that reports when fewer do. On a holiday
    morning two of them fall that far (Maps and Gmail, or Maps and YouTube after New Year's Eve)
    while people still do the rest; with the earlier rule (any two) the mornings of 2026-01-01
    and 2026-12-25 put most of Europe in a 14-day quarantine.
    """
    vals = [v for v in values.values() if v is not None]
    low = sum(1 for v in vals if v <= LN_BLACKOUT)
    if DARK_RULE == "two":
        return low >= 2
    return low >= 3 or (low >= 2 and low == len(vals))


def quantile(sorted_vals, q):
    pos = (len(sorted_vals) - 1) * q
    lo = int(pos)
    hi = min(lo + 1, len(sorted_vals) - 1)
    return sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (pos - lo)


def own_tail(devs):
    """The size a country's deviation reaches in only 1% of its ordinary bins, never below
    3.2 robust sigmas."""
    if len(devs) < 2 * WEEK:
        return None
    m = median(devs)
    sigma = MAD_TO_SIGMA * median(abs(v - m) for v in devs)
    return max(quantile(sorted(abs(v) for v in devs), TAIL_QUANTILE), KAPPA * sigma)


def rebound_cap(v, before, k):
    """`v` (after the level correction) at most `k` times its size before it, in the same direction."""
    if not k or before is None:
        return v
    if v > 0:
        return min(v, k * max(before, 0.0))
    if v < 0:
        return max(v, k * min(before, 0.0))
    return v


def own_rise(row, ratios, off, t, scale, days):
    """How far bin t is above the product's own last `days` at the same local clock time.

    The smallest of three readings, because each is fooled by something another is not:
      raw traffic against its median       unmoved when the reference crosses over to a new level
                                           (2026-04-15: usage flat, the ratio to it jumped)
      log ratio against its median         unmoved by weekday habits (a Saturday night after a
                                           Friday holiday is above most nights of the week)
      the part of the rise that ends SETTLED_MARGIN scales below the usual: above that it may be
                                           the return from a long holiday, which is no news
    The medians stay at the usual level through a low spell shorter than half of `days`, so the
    day after a holiday or a blackout still reads as ordinary. None when too few days report.
    """
    if row[t] is None or row[t] <= 0:
        return None
    raw, rel = [], []
    for d in range(1, days + 1):
        base = t - DAY * d
        if base < 0:
            break
        i = max(base + off[t] - off[base], 0)
        if row[i] is not None and row[i] > 0 and ratios[i] is not None:
            raw.append(row[i])
            rel.append(ratios[i])
    if len(raw) <= days // 2:
        return None
    settled = median(rel)
    return min(math.log(row[t] / median(raw)), ratios[t] - settled, -SETTLED_MARGIN * scale - settled)


def agreement(devs, tails_c):
    """Level of one country in one bin: the second largest evidence group, in own-tail units.
    Returns (level, number of groups that reported)."""
    mags = []
    for group in GROUPS:
        best, present = 0.0, False
        for p in group:
            v = devs.get(p)
            if v is None:
                continue
            present = True
            q = tails_c.get(p)
            if q:
                u = abs(v) / q
                if u >= 1 and u > best:
                    best = u
        if present:
            mags.append(best)
    if len(mags) < 2:
        return 0.0, len(mags)
    mags.sort()
    return mags[-2], len(mags)


def scan(X, off, codes, n, tails=None):
    """One causal pass over time: every bin is judged with what was known before it.

    Without `tails` (first calibration pass) no country level can be computed; only dark bins
    are kept out of the references.
    """
    names = list(X)
    lq = {p: {c: [None] * n for c in codes} for p in names}
    dev = {p: {c: [None] * n for c in codes} for p in names}
    hold = {p: [False] * n for p in names}
    lf = {p: dict.fromkeys(codes) for p in names}
    faint = {c: [False] * n for c in codes}  # dark before the level correction
    dark = {c: [False] * n for c in codes}
    soft = {c: [False] * n for c in codes}
    level = {c: [0.0] * n for c in codes}
    groups = {c: [0] * n for c in codes}
    by_country = {c: {p: tails[p].get(c) for p in names} for c in codes} if tails else None
    vs_usual = {p: {} for p in names}
    for t in range(n):
        for p in names:
            ups, downs = [], []
            for c in codes:
                row = X[p][c]
                if t < WEEK or row[t] is None:
                    a = b = None
                else:
                    a, b = log_ratios(row[t], *references(row, soft[c], dark[c], off[c], t))
                vs_usual[p][c] = a
                lq[p][c][t] = b
                if b is not None and t and lq[p][c][t - 1] is not None:
                    d = b - lq[p][c][t - 1]
                    if d >= STEP:
                        ups.append(off[c][t])
                    elif d <= -STEP:
                        downs.append(off[c][t])
            # People in different time zones do not act in the same half hour; a data source
            # that is being re-based does. The product is ignored for the following 24 h.
            for offsets in (ups, downs):
                if len(offsets) >= MASS_STEP and len(set(offsets)) >= MIN_OFFSETS:
                    hold[p][t : t + HOLD_BINS] = [True] * (min(t + HOLD_BINS, n) - t)
        for c in codes:
            faint[c][t] = is_dark({p: lq[p][c][t] for p in names})
        if t % LEVEL_STRIDE == 0 and t >= LEVEL_WINDOW + LEVEL_GUARD:
            # level of the previous 24 h, kept 2 h behind so an onset cannot hide itself
            window = range(t - LEVEL_WINDOW - LEVEL_GUARD, t - LEVEL_GUARD)
            for p in names:
                h = hold[p]
                for c in codes:
                    row, f, s = lq[p][c], faint[c], soft[c]
                    vals = [row[i] for i in window if row[i] is not None and (h[i] or not (f[i] or s[i]))]
                    lf[p][c] = median(vals) if len(vals) >= LEVEL_NEED else None
        for c in codes:
            here, judged, usual = {}, {}, {}
            for p in names:
                v, f = lq[p][c][t], lf[p][c]
                if v is None or f is None or hold[p][t]:
                    continue
                dev[p][c][t] = here[p] = v - f
                judged[p] = rebound_cap(v - f, v, LEVEL_REBOUND)
                usual[p] = vs_usual[p][c] - f
            dark[c][t] = is_dark(here)
            soft[c][t] = dark[c][t]
            if by_country:
                level[c][t], groups[c][t] = agreement(judged, by_country[c])
                soft[c][t] = dark[c][t] or agreement(usual, by_country[c])[0] > 0
    return {"dev": dev, "unadjusted": lq, "dark": dark, "soft": soft, "hold": hold, "level": level, "groups": groups, "tails": tails}


def estimate_tails(res, codes):
    return {
        p: {c: own_tail([v for t, v in enumerate(row[c]) if v is not None and not res["soft"][c][t]]) for c in codes}
        for p, row in res["dev"].items()
    }


def evaluate(X, off, codes, n, tails=None):
    """Scan, then quarantine, repeat suppression and the two world statistics.

    Calibration (no `tails`) scans three times: once to get a first scale, once to find the
    ordinary bins with it, and once with the tail of those ordinary bins, which is what a live
    run with the stored tails reproduces. The history must be long enough that no regime fills
    more than 1% of a country's bins (a year holds Ramadan nights at about that share).
    """
    if tails is None:
        tails = estimate_tails(scan(X, off, codes, n), codes)
        tails = estimate_tails(scan(X, off, codes, n, tails), codes)
    res = scan(X, off, codes, n, tails)

    quarantine, novel = {}, {}
    for c in codes:
        dark, o = res["dark"][c], off[c]
        quar = [False] * n
        last_dark = None
        for t in range(n):
            if dark[t]:
                last_dark = t
            # not judged while dark, for 14 days after, or for 24 h after its clocks changed
            quar[t] = (last_dark is not None and t - last_dark < QUARANTINE_BINS) or (t >= DAY and o[t] != o[t - DAY])
        beh = [0.0 if quar[t] else res["level"][c][t] for t in range(n)]
        nov = [0.0] * n
        for t in range(n):
            if beh[t] > 0:
                # the same country at the same clock time yesterday: a regime, not news
                prior = max((beh[t - lag] for lag in range(DAY - REPEAT_SLACK, DAY + REPEAT_SLACK + 1) if t >= lag), default=0.0)
                if beh[t] >= REPEAT_RATIO * prior:
                    nov[t] = beh[t]
        quarantine[c], novel[c] = quar, nov

    breadth, peak = [None] * n, [None] * n
    for t in range(n):
        judged = sum(1 for c in codes if res["groups"][c][t] >= 2 or quarantine[c][t])
        if judged > MIN_PANEL * len(codes):
            vals = [novel[c][t] for c in codes]
            breadth[t] = sum(1 for v in vals if v > 0) / len(codes)
            peak[t] = max(vals)
    held = [any(res["hold"][p][t] for p in res["hold"]) for t in range(n)]
    res.update(quarantine=quarantine, novel=novel, breadth=breadth, peak=peak, held=held, codes=codes)
    return res


def night_bins(start, off, n, step=1800):
    """For every bin, whether it falls between 00:00 and 06:00 in the country's own time."""
    return {c: [((start // step + t + o[t]) % DAY) < SURGE_NIGHT * 2 for t in range(n)] for c, o in off.items()}


def estimate_surge_tails(res, night):
    """Per country and product: the rise (log ratio, after the level correction) that only 0.5% of
    the country's night bins exceed, outside quarantine. Night is when the products swing most, so
    the same scale is a higher bar by day."""
    out = {p: {} for p in res["dev"]}
    for p, rows in res["dev"].items():
        for c, row in rows.items():
            vals = sorted(v for t, v in enumerate(row) if v is not None and night[c][t] and not res["quarantine"][c][t])
            out[p][c] = quantile(vals, SURGE_QUANTILE) if len(vals) >= WEEK // 2 and quantile(vals, SURGE_QUANTILE) > 0 else None
    return out


def surge(res, tails, rebound=SURGE_REBOUND, night=None):
    """Simultaneous surge of every country in every bin, in units of its own night rise: the
    third-largest rise among the products that report (at least three must). Zero while the
    country is quarantined, and zero when the same clock time yesterday was nearly as high
    (a Ramadan night, a nightly match: a regime, not news).

    The rise is the one after the level correction, but at most `rebound` times the third-largest
    rise before it, so the day after a holiday or a blackout is not news by itself. `rebound`
    None, or a result without the unadjusted ratios, leaves the correction alone.

    With `night` (see night_bins) a product that has settled at a lower level is judged by that
    level between 00:00 and 06:00: see own_rise. By day the way back from a long holiday looks the
    same, so there the cap stays as it is."""
    n = len(res["breadth"])
    pre = res.get("unadjusted") if rebound else None
    k = SURGE_PRODUCTS - 1
    settled = bool(pre and night and SETTLED_DAYS)
    out = {}
    for c in res["codes"]:
        raw = [0.0] * n
        for t in range(n):
            if res["quarantine"][c][t]:
                continue
            units, plain = [], []
            for p in res["dev"]:
                v, q = res["dev"][p][c][t], (tails.get(p) or {}).get(c)
                if v is None or not q:
                    continue
                units.append(v / q)
                if pre is not None:
                    before = pre[p][c][t]
                    if settled and night[c][t] and v > rebound * max(before, 0.0):  # the cap would cut it
                        own = own_rise(res["X"][p][c], pre[p][c], res["off"][c], t, q, SETTLED_DAYS)
                        before = before if own is None else max(before, own)
                    plain.append(before / q)
            if len(units) >= SURGE_PRODUCTS:
                value = sorted(units, reverse=True)[k]
                if plain:
                    value = min(value, rebound * sorted(plain, reverse=True)[k])
                raw[t] = max(0.0, value)
        nov = [0.0] * n
        for t in range(n):
            if raw[t] > 0:
                prior = max((raw[t - lag] for lag in range(DAY - REPEAT_SLACK, DAY + REPEAT_SLACK + 1) if t >= lag), default=0.0)
                if raw[t] >= REPEAT_RATIO * prior:
                    nov[t] = raw[t]
        out[c] = nov
    peak = [None if res["breadth"][t] is None else max((out[c][t] for c in res["codes"]), default=0.0) for t in range(n)]
    return out, peak


def fingerprint(res, code, t):
    """Bounded change per product, in percent: the pattern that says what kind of event it is."""
    out = {}
    for p in res["dev"]:
        v = res["dev"][p][code][t]
        out[p] = None if v is None else round(bounded(v) * 100)
    return out


def contributors(res, t, top=8):
    ranked = sorted((c for c in res["codes"] if res["novel"][c][t] > 0), key=lambda c: res["novel"][c][t], reverse=True)
    return ranked[:top], len(ranked)


def panel(products, population):
    """Countries large enough for a national pattern to mean something, present in every product."""
    common = None
    for series in products.values():
        common = set(series) if common is None else common & set(series)
    return sorted(c for c in common or () if population.get(c, 0) >= MIN_POPULATION and c not in EXCLUDE)
