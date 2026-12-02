"""Detection model: global series, robust seasonal forecast, z-scores, events.

All series live on a 30-minute grid. `None` means "no measurement" and is never
treated as zero: a silent data source must not look like a traffic collapse.
"""

import math
from statistics import median

DAY = 48  # bins per day
WEEK = 7 * DAY
GUARD = 4  # bins (2 h) kept out of every baseline so an onset cannot hide itself
MIN_LEVEL_BINS = 44  # of 48: tolerate isolated missing bins, not a partial day
SEASONAL_WEEKS = 4
MIN_SEASONAL = 3
SIGMA_DAYS = 28
MIN_SIGMA_DAYS = 7
MAD_TO_SIGMA = 1.4826  # 1 / Phi^-1(0.75): makes MAD consistent for a Gaussian
PANEL_AVAILABILITY = 0.99
MIN_COVERAGE = 0.99
COMMON_MODE_LAGS = (DAY, 2 * DAY, 3 * DAY, WEEK)
COMMON_MODE_RATIO = 0.5

# plane: what the signal measures. sides: which deviations count as events.
# common_mode: reject deviations shared by the typical country (vantage-point artifacts).
SIGNALS = {
    "gtr": {"plane": "traffic", "kind": "index", "sides": "both", "common_mode": False},
    "ping-slash24": {"plane": "data", "kind": "sum", "sides": "down", "common_mode": True},
    "bgp": {"plane": "control", "kind": "sum", "sides": "down", "common_mode": True},
    "merit-nt": {"plane": "telescope", "kind": "sum", "sides": "down", "common_mode": True},
}


def to_matrix(series, start, n, step):
    """{code: {epoch: value}} -> {code: [value or None] * n}."""
    mat = {}
    for code, pts in series.items():
        row = [None] * n
        for ts, val in pts.items():
            i = (ts - start) // step
            if 0 <= i < n and val is not None:
                row[i] = val
        mat[code] = row
    return mat


def panel_medians(mat):
    """Countries reporting in >= 99% of the bins where the platform reported at all."""
    n = len(next(iter(mat.values()))) if mat else 0
    any_data = [False] * n
    for row in mat.values():
        for i, v in enumerate(row):
            if v is not None:
                any_data[i] = True
    live = sum(any_data) or 1
    out = {}
    for code, row in mat.items():
        vals = [v for v in row if v is not None]
        if vals and len(vals) / live >= PANEL_AVAILABILITY:
            med = median(vals)
            if med > 0:
                out[code] = med
    return out


def precision_weights(mat, size):
    """Size weights tempered by reliability: W_c * min(1, (s_typ / s_c)^2).

    s_c is the robust scale of the country's week-over-week log ratio and s_typ its
    size-weighted median. Inverse-variance weighting is the minimum-variance way to pool
    noisy estimates; the min(1, .) cap keeps quiet countries from gaining weight, so a
    country only ever loses weight for being noisier than typical (e.g. where the
    measured service is blocked and the series is small and erratic).
    """
    scale = {}
    for c in size:
        row = mat[c]
        ratios = [
            math.log(row[t] / row[t - WEEK])
            for t in range(WEEK, len(row))
            if row[t] is not None and row[t - WEEK] is not None and row[t] > 0 and row[t - WEEK] > 0
        ]
        if len(ratios) >= WEEK:
            scale[c] = mad_scale(ratios)[1]
    scale = {c: v for c, v in scale.items() if v > 0}
    if not scale:
        return {}
    typical = weighted_median([(scale[c], size[c]) for c in scale])
    return {c: size[c] * min(1.0, (typical / scale[c]) ** 2) for c in scale}


def global_series(mat, kind, ext_weights=None):
    """Collapse a country matrix into one world series.

    sum:   X(t) = sum_c x_c(t)                      (additive counts: /24 blocks, source IPs)
    index: X(t) = sum_c W_c * x_c(t) / m_c / sum W  (per-country scales are arbitrary, so each
           country is normalised by its own median m_c and weighted by an external size W_c,
           tempered by the country's own noise: see precision_weights)

    A bin is valid only if the reporting countries carry >= 99% of the panel weight; the
    missing remainder is filled proportionally (bounded error < 1%).
    """
    med = panel_medians(mat)
    if kind == "index":
        weights = precision_weights(mat, {c: ext_weights[c] for c in med if c in (ext_weights or {})})
        contrib = {c: weights[c] / med[c] for c in weights}
        norm = sum(weights.values())
    else:
        weights = dict(med)
        contrib = {c: 1.0 for c in weights}
        norm = 1.0
    total_w = sum(weights.values())
    n = len(next(iter(mat.values()))) if mat else 0
    out = [None] * n
    if not total_w:
        return out, {"panel": [], "weights": {}, "contrib": {}}
    rows = [(mat[c], weights[c], contrib[c]) for c in weights]
    for i in range(n):
        acc = 0.0
        w = 0.0
        for row, wc, kc in rows:
            v = row[i]
            if v is not None:
                acc += kc * v
                w += wc
        cov = w / total_w
        if cov >= MIN_COVERAGE and acc > 0:
            out[i] = acc / cov / norm
    return out, {"panel": sorted(weights), "weights": weights, "contrib": contrib}


def rolling_level(y, win=DAY, guard=GUARD):
    """L(t): median of y over the 24 h ending `guard` bins before t (one full daily cycle)."""
    out = [None] * len(y)
    for t in range(win + guard, len(y)):
        seg = [v for v in y[t - guard - win : t - guard] if v is not None]
        # A partial day covers only part of the daily cycle and would bias the median,
        # so after a data gap the level is undefined until a (nearly) full day is back.
        if len(seg) >= MIN_LEVEL_BINS:
            out[t] = median(seg)
    return out


def forecast(y):
    """Expected log-level: recent level plus the usual time-of-week offset.

    yhat(t) = L(t) + median_{k=1..4} [ y(t - k weeks) - L(t - k weeks) ]
    """
    level = rolling_level(y)
    offset = [None if a is None or b is None else a - b for a, b in zip(y, level)]
    out = [None] * len(y)
    for t in range(len(y)):
        if level[t] is None:
            continue
        past = [offset[t - k * WEEK] for k in range(1, SEASONAL_WEEKS + 1) if t - k * WEEK >= 0]
        past = [p for p in past if p is not None]
        if len(past) >= MIN_SEASONAL:
            out[t] = level[t] + median(past)
    return out


def mad_scale(values):
    """(median, 1.4826 * MAD): a 50%-breakdown estimate of location and sigma."""
    m = median(values)
    return m, MAD_TO_SIGMA * median(abs(v - m) for v in values)


def zscores(x):
    """Robust z-score of the log-residual. Scale is re-estimated once per day-block
    from the previous 28 days of residuals, so past anomalies barely move it."""
    y = [math.log(v) if v is not None and v > 0 else None for v in x]
    yhat = forecast(y)
    r = [None if a is None or b is None else a - b for a, b in zip(y, yhat)]
    z = [None] * len(x)
    sigma = [None] * len(x)
    for block in range(0, len(x), DAY):
        hist = [v for v in r[max(0, block - SIGMA_DAYS * DAY) : block] if v is not None]
        if len(hist) < MIN_SIGMA_DAYS * DAY:
            continue
        centre, scale = mad_scale(hist)
        if scale <= 0:
            continue
        for t in range(block, min(block + DAY, len(x))):
            sigma[t] = scale
            if r[t] is not None:
                z[t] = (r[t] - centre) / scale
    return {"y": y, "yhat": yhat, "r": r, "z": z, "sigma": sigma}


def country_changes(mat, panel, t, contrib=None):
    """Per-country (log_ratio, reference, delta) at bin t versus the country's own
    same-slot values 1, 2, 3 and 7 days earlier."""
    rows = {}
    for c in panel:
        row = mat[c]
        cur = row[t]
        if cur is None:
            continue
        refs = [row[t - lag] for lag in COMMON_MODE_LAGS if t - lag >= 0 and row[t - lag] is not None]
        if len(refs) < 2:
            continue
        ref = median(refs)
        if ref <= 0:
            continue
        k = contrib[c] if contrib else 1.0
        rows[c] = (math.log(max(cur, ref * 1e-6) / ref), k * ref, k * (cur - ref))
    return rows


def weighted_median(pairs):
    pairs = sorted(pairs)
    half = sum(w for _, w in pairs) / 2
    acc = 0.0
    for value, w in pairs:
        acc += w
        if acc >= half:
            return value
    return pairs[-1][0] if pairs else 0.0


def common_mode(mat, panel, t):
    """Is the world-level drop shared by the *typical* country?

    A genuine outage is concentrated: most countries are unchanged, so the weighted
    median country ratio stays ~0 while the world total falls. A measurement-side
    failure (prober, collector, telescope) scales every country alike, so the median
    falls as far as the total. Returns (world_log_ratio, median_country_log_ratio, is_artifact).
    """
    rows = country_changes(mat, panel, t)
    if not rows:
        return None, None, False
    ref_total = sum(ref for _, ref, _ in rows.values())
    cur_total = ref_total + sum(delta for _, _, delta in rows.values())
    if ref_total <= 0 or cur_total <= 0:
        return None, None, False
    world = math.log(cur_total / ref_total)
    typical = weighted_median([(lr, ref) for lr, ref, _ in rows.values()])
    artifact = world < 0 and typical <= COMMON_MODE_RATIO * world
    return world, typical, artifact


def attribution(mat, panel, t, direction, contrib=None, top=8):
    """Which countries account for the world-level deviation at bin t."""
    rows = country_changes(mat, panel, t, contrib)
    same = {c: d * direction for c, (_, _, d) in rows.items() if d * direction > 0}
    total = sum(same.values()) or 1.0
    ranked = sorted(same, key=same.get, reverse=True)[:top]
    return [
        {"country": c, "share": round(same[c] / total, 3), "change_pct": round((math.exp(rows[c][0]) - 1) * 100, 1)}
        for c in ranked
    ]


def find_events(z, k, sides, persist=2, merge=8, mask=None):
    """Events = runs of >= `persist` consecutive bins beyond +-k on the same side;
    runs closer than `merge` bins (4 h) are one event. `sides`: "down", "up" or "both"."""
    runs = []
    start = None
    sign = 0
    for t in range(len(z) + 1):
        v = z[t] if t < len(z) else None
        s = 0
        if v is not None and not (mask and mask[t]):
            if v <= -k and sides != "up":
                s = -1
            elif v >= k and sides != "down":
                s = 1
        if s != sign:
            if sign and t - start >= persist:
                runs.append((start, t - 1))
            start, sign = t, s
    events = []
    for a, b in runs:
        if events and a - events[-1]["end"] <= merge:
            events[-1]["end"] = b
        else:
            events.append({"onset": a, "detect": a + persist - 1, "end": b})
    for ev in events:
        span = [t for t in range(ev["onset"], ev["end"] + 1) if z[t] is not None and not (mask and mask[t])]
        peak = max(span, key=lambda t: abs(z[t]))
        # strength: the largest threshold at which this event would still be detected,
        # i.e. the best `persist`-bin stretch judged by its weakest bin.
        strength = 0.0
        for a, b in runs:
            if ev["onset"] <= a and b <= ev["end"]:
                for t in range(a, b - persist + 2):
                    strength = max(strength, min(abs(z[u]) for u in range(t, t + persist)))
        ev.update(peak=peak, peak_z=z[peak], direction=1 if z[peak] > 0 else -1, strength=strength)
    return events


def merge_incidents(events, merge=8):
    """Events from different signals that overlap (within 4 h) form one incident."""
    incidents = []
    for ev in sorted(events, key=lambda e: e["onset"]):
        if incidents and ev["onset"] - incidents[-1]["end"] <= merge:
            inc = incidents[-1]
            inc["end"] = max(inc["end"], ev["end"])
            inc["detect"] = min(inc["detect"], ev["detect"])
            inc["events"].append(ev)
        else:
            incidents.append({"onset": ev["onset"], "detect": ev["detect"], "end": ev["end"], "events": [ev]})
    return incidents
