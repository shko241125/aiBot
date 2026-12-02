"""Regional layer: a threshold that mixes absolute, relative and noise-relative criteria.

For region c with population P_c, relative deficit rho_c (share of the region's own
baseline that is missing) and own relative noise s_c, the region alone crosses the
threshold when

    rho_c  >=  kappa * s_c  +  k * a * P_c ** (alpha - 1)
    (in people:  P_c * rho_c  >=  kappa * sigma_c  +  k * a * P_c ** alpha)

`a` and `alpha` are not chosen: they are the cross-country noise scaling law
sigma_people = a * P ** alpha fitted to the data. alpha = 0 would make this a pure
absolute threshold, alpha = 1 a pure relative one. Derivation, sources and the
comparison against standard rules are in docs/HYBRID_THRESHOLD.md.
"""

import json
import math
import os

from .model import COMMON_MODE_LAGS, DAY, mad_scale, weighted_median

PLANES = {"ping-slash24": {"guard": True}, "gtr": {"guard": False}}  # user-facing planes only
POPULATION_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "population.json")
MIN_FIT_POPULATION = 50_000  # below this the population table mixes in territories and micro-states
MIN_PRESENT = 0.9  # share of the panel that must report for a bin to be scored
ARTIFACT_SIGMAS = 5.0  # the world must be this far down before a common-mode artifact is considered
COMMON_MODE_RATIO = 0.5


def load_population(path=POPULATION_FILE):
    with open(path) as fh:
        return {c: float(v) for c, v in json.load(fh)["population"].items()}


def _fit_line(xs, ys):
    """Theil-Sen line: median of pairwise slopes, robust to a minority of odd countries."""
    slopes = [
        (ys[j] - ys[i]) / (xs[j] - xs[i]) for i in range(len(xs)) for j in range(i + 1, len(xs)) if xs[j] != xs[i]
    ]
    slopes.sort()
    slope = slopes[len(slopes) // 2]
    resid = sorted(y - slope * x for x, y in zip(xs, ys))
    return slope, resid[len(resid) // 2]


def people(population, size):
    """Population per region; where the table has none, predict it from network size."""
    known = [c for c in size if c in population and size[c] > 0]
    if len(known) < 3:  # nothing to learn the relation from: score only the regions in the table
        return dict(population)
    slope, icpt = _fit_line([math.log(size[c]) for c in known], [math.log(population[c]) for c in known])
    out = dict(population)
    for c, m in size.items():
        if c not in out and m > 0:
            out[c] = math.exp(icpt + slope * math.log(m))
    return out


def relative_deficits(mat):
    """rho_c(t) = 1 - x_c(t) / ref_c(t), ref = median of the same slot 1, 2, 3 and 7 days earlier."""
    out = {}
    for code, row in mat.items():
        n = len(row)
        rho = [None] * n
        for t in range(n):
            cur = row[t]
            if cur is None:
                continue
            refs = sorted(row[t - lag] for lag in COMMON_MODE_LAGS if t >= lag and row[t - lag] is not None)
            k = len(refs)
            if k < 2:
                continue
            ref = refs[k // 2] if k % 2 else (refs[k // 2 - 1] + refs[k // 2]) / 2
            if ref > 0:
                rho[t] = 1 - cur / ref
        out[code] = rho
    return out


def prepare(mat):
    """Deficits, each region's own noise, and its typical level."""
    rho = relative_deficits(mat)
    noise, level = {}, {}
    for code, row in rho.items():
        vals = [v for v in row if v is not None]
        raw = sorted(v for v in mat[code] if v is not None)
        if len(vals) < 2 * DAY or not raw or raw[len(raw) // 2] <= 0:
            continue
        level[code] = raw[len(raw) // 2]
        # one-unit resolution floor: a count that never moves has MAD 0, not zero uncertainty
        noise[code] = math.hypot(mad_scale(vals)[1], 1 / level[code])
    return {"rho": rho, "noise": noise, "level": level}


def fit_scaling_law(noise, population):
    """sigma_people = s_c * P_c = a * P_c ** alpha across regions (fluctuation scaling)."""
    codes = [c for c in noise if population.get(c, 0) >= MIN_FIT_POPULATION]
    xs = [math.log(population[c]) for c in codes]
    ys = [math.log(noise[c] * population[c]) for c in codes]
    alpha, icpt = _fit_line(xs, ys)
    return {"a": math.exp(icpt), "alpha": alpha, "regions": len(codes)}


def structural_noise(law, pop):
    return law["a"] * pop ** (law["alpha"] - 1)


def region_threshold(law, kappa, k, pop, own_noise=0.0):
    """Smallest relative deficit at which a region of this population fires on its own."""
    return kappa * own_noise + k * structural_noise(law, pop)


def min_population(law, k):
    """Regions smaller than this cannot fire even when completely dark (rho = 1)."""
    return (k * law["a"]) ** (1 / (1 - law["alpha"]))


def region_scores(prep, pop, law, kappa, t):
    """u_c(t) = (rho_c - kappa * s_c)_+ / structural_noise(P_c) for every scored region."""
    out = {}
    for code, s in prep["noise"].items():
        p = pop.get(code, 0)
        rho = prep["rho"][code][t]
        if p > 0 and rho is not None:
            out[code] = max(rho - kappa * s, 0.0) / structural_noise(law, p)
    return out


def norm(values, beta):
    """l_beta norm, computed relative to the maximum so large exponents cannot overflow."""
    top = max(values, default=0.0)
    if top <= 0:
        return 0.0
    return top * sum((v / top) ** beta for v in values) ** (1 / beta)


def score_series(prep, pop, law, kappa, guard):
    """World-level regional statistic T(t) = || u(t) ||_beta with beta = 1 / (1 - alpha).

    At that exponent sum_c P_c * rho_c ** beta, an impact index additive over regions, has
    the same noise distribution for every region size, so no size class dominates the alarms.
    """
    beta = 1 / (1 - law["alpha"])
    panel = [c for c in prep["noise"] if pop.get(c, 0) > 0]
    n = len(next(iter(prep["rho"].values()))) if prep["rho"] else 0
    need = MIN_PRESENT * len(panel)
    score = [None] * n
    for t in range(n):
        u = region_scores(prep, pop, law, kappa, t)
        if len(u) >= need:
            score[t] = norm(u.values(), beta)
    mask = common_mode_mask(prep, panel, score) if guard else [False] * n
    return [None if m else v for v, m in zip(score, mask)], mask


def common_mode_mask(prep, panel, score):
    """Bins where the whole world is clearly down and the typical region fell at least half as
    far: a measurement-side failure scales every region alike, a real outage does not."""
    n = len(score)
    weights = prep["level"]
    world = [None] * n
    for t in range(n):
        num = den = 0.0
        for c in panel:
            rho = prep["rho"][c][t]
            if rho is not None:
                num += weights[c] * rho
                den += weights[c]
        if den > 0:
            world[t] = num / den
    centre, scale = mad_scale([w for w in world if w is not None])
    mask = [False] * n
    for t in range(n):
        if score[t] and world[t] is not None and world[t] - centre > ARTIFACT_SIGMAS * scale:
            pairs = [(prep["rho"][c][t], weights[c]) for c in panel if prep["rho"][c][t] is not None]
            mask[t] = weighted_median(pairs) >= COMMON_MODE_RATIO * world[t]
    return mask


def top_regions(prep, pop, law, kappa, k, t, top=6):
    u = region_scores(prep, pop, law, kappa, t)
    ranked = sorted((c for c in u if u[c] > 0), key=u.get, reverse=True)[:top]
    return [
        {
            "country": c,
            "change_pct": round(-prep["rho"][c][t] * 100, 1),
            "threshold_pct": round(-region_threshold(law, kappa, k, pop[c], prep["noise"][c]) * 100, 1),
            "people_equiv_m": round(pop[c] * prep["rho"][c][t] / 1e6, 2),
            "population_m": round(pop[c] / 1e6, 2),
            "score": round(u[c], 1),
        }
        for c in ranked
    ]


def deficit_near(mat, code, t, span=2):
    """Largest relative deficit of one region around bin t, with its own-noise multiple."""
    if code not in mat:
        return None
    rho = relative_deficits({code: mat[code]})[code]
    vals = [v for v in rho if v is not None]
    window = [v for v in rho[max(0, t - span) : t + span + 1] if v is not None]
    if len(vals) < 2 * DAY or not window:
        return None
    level = sorted(v for v in mat[code] if v is not None)
    noise = math.hypot(mad_scale(vals)[1], 1 / max(level[len(level) // 2], 1e-9))
    worst = max(window)
    return {"change_pct": round(-worst * 100, 1), "noise_multiple": round(worst / noise, 1)}
