"""Threshold calibration: empirical return levels and a peaks-over-threshold (GPD) check."""

import math

from .model import DAY, find_events


def gpd_fit_pwm(excesses):
    """Generalised Pareto fit by probability-weighted moments (Hosking & Wallis, 1987).

    Returns (xi, sigma) for  P(X - u > x | X > u) = (1 + xi * x / sigma) ** (-1 / xi).
    """
    xs = sorted(excesses)
    n = len(xs)
    if n < 8:
        return None
    a0 = sum(xs) / n
    a1 = sum((n - 1 - i) / (n - 1) * x for i, x in enumerate(xs)) / n
    if a0 <= 2 * a1 or a1 <= 0:
        return None
    return 2 - a0 / (a0 - 2 * a1), 2 * a0 * a1 / (a0 - 2 * a1)


def return_level(u, xi, sigma, rate_per_day, period_days):
    """Level exceeded on average once per `period_days` by events that exceed u
    `rate_per_day` times a day."""
    m = rate_per_day * period_days
    if m <= 0:
        return u
    if abs(xi) < 1e-6:
        return u + sigma * math.log(m)
    return u + sigma / xi * (m**xi - 1)


def gaussian_two_sided(k):
    return math.erfc(k / math.sqrt(2))


def calibrate_signal(z, sides, mask, period_days, persist=2, merge=8, k_min=3.0, k_max=400.0):
    """Find the z-threshold whose declustered event rate matches one per `period_days`."""
    valid = sum(1 for v in z if v is not None)
    days = valid / DAY
    budget = days / period_days
    grid = []
    k = k_min
    while k <= k_max:
        grid.append(round(k, 2))
        k *= 1.03
    counts = [(k, len(find_events(z, k, sides, persist, merge, mask))) for k in grid]
    empirical = next((k for k, n in counts if n <= budget), None)

    # peaks over threshold: u is the lowest threshold with at most ~60 events
    u, n_u = next(((k, n) for k, n in counts if n <= 60), counts[-1])
    events = find_events(z, u, sides, persist, merge, mask)
    fit = gpd_fit_pwm([e["strength"] - u for e in events]) if n_u >= 15 else None
    gpd = None
    if fit:
        xi, sigma = fit
        gpd = {
            "u": u,
            "n_exceed": n_u,
            "xi": round(xi, 3),
            "sigma": round(sigma, 3),
            "return_level": round(return_level(u, xi, sigma, n_u / days, period_days), 2),
        }
    tail = 1.0 if sides == "both" else 0.5

    def beyond(v):
        return (v <= -3.5 and sides != "up") or (v >= 3.5 and sides != "down")

    return {
        "days": round(days, 1),
        "budget_events": round(budget, 2),
        "empirical_k": empirical,
        "gpd": gpd,
        "curve": [{"k": k, "events": n, "per_30d": round(n / days * 30, 2)} for k, n in counts[::6]],
        "exceed_frac_at_3p5": round(sum(1 for v in z if v is not None and beyond(v)) / valid, 5),
        "gaussian_frac_at_3p5": round(gaussian_two_sided(3.5) * tail, 5),
    }
