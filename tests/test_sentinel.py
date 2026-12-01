import math
import random
import unittest

from sentinel import model
from sentinel.evt import gpd_fit_pwm, return_level
from sentinel.model import DAY, WEEK
from sentinel.pipeline import _is_known

N = 8 * WEEK


def seasonal_series(seed=0, noise=0.01, n=N):
    """Daily + weekly pattern with multiplicative Gaussian noise."""
    rng = random.Random(seed)
    out = []
    for t in range(n):
        daily = 0.3 * math.sin(2 * math.pi * t / DAY)
        weekend = -0.2 if (t // DAY) % 7 >= 5 else 0.0
        out.append(1000 * math.exp(daily + weekend + rng.gauss(0, noise)))
    return out


def scale(x, start, length, factor):
    y = list(x)
    for t in range(start, start + length):
        y[t] *= factor
    return y


class RobustScale(unittest.TestCase):
    def test_mad_is_consistent_for_gaussian(self):
        rng = random.Random(1)
        _, sigma = model.mad_scale([rng.gauss(5, 2) for _ in range(20000)])
        self.assertAlmostEqual(sigma, 2.0, delta=0.06)

    def test_mad_ignores_a_minority_of_outliers(self):
        rng = random.Random(2)
        values = [rng.gauss(0, 1) for _ in range(5000)] + [50.0] * 500
        self.assertLess(model.mad_scale(values)[1], 1.3)


class Forecast(unittest.TestCase):
    def test_seasonality_is_removed(self):
        res = model.zscores(seasonal_series())
        z = [v for v in res["z"] if v is not None]
        self.assertGreater(len(z), 2 * WEEK)
        # raw swing is ~exp(0.8); residual z stays in a Gaussian-like range
        self.assertLess(sum(abs(v) > 5 for v in z) / len(z), 0.002)

    def test_sustained_drop_is_detected_at_onset(self):
        onset = 7 * WEEK + 100
        res = model.zscores(scale(seasonal_series(), onset, 6, 0.8))
        events = model.find_events(res["z"], 6.0, "down")
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]["onset"], onset)
        self.assertEqual(events[0]["detect"], onset + 1)
        self.assertEqual(events[0]["direction"], -1)

    def test_single_bin_glitch_is_not_an_event(self):
        res = model.zscores(scale(seasonal_series(), 7 * WEEK + 100, 1, 0.5))
        self.assertEqual(model.find_events(res["z"], 6.0, "both"), [])

    def test_surge_only_counts_for_two_sided_signals(self):
        res = model.zscores(scale(seasonal_series(), 7 * WEEK + 100, 4, 1.3))
        self.assertEqual(model.find_events(res["z"], 6.0, "down"), [])
        self.assertEqual(len(model.find_events(res["z"], 6.0, "both")), 1)

    def test_missing_data_is_never_an_event(self):
        x = seasonal_series()
        for t in range(7 * WEEK + 50, 7 * WEEK + 150):
            x[t] = None
        res = model.zscores(x)
        self.assertTrue(all(res["z"][t] is None for t in range(7 * WEEK + 50, 7 * WEEK + 150)))
        self.assertEqual(model.find_events(res["z"], 6.0, "both"), [])


class Events(unittest.TestCase):
    def test_nearby_runs_merge_and_strength_is_weakest_of_best_pair(self):
        z = [0.0] * 40
        z[5:8] = [-9.0, -7.0, -8.0]
        z[12:14] = [-6.5, -6.2]
        events = model.find_events(z, 6.0, "down")
        self.assertEqual(len(events), 1)
        self.assertEqual((events[0]["onset"], events[0]["end"]), (5, 13))
        self.assertEqual(events[0]["peak"], 5)
        self.assertAlmostEqual(events[0]["strength"], 7.0)

    def test_distant_runs_stay_separate(self):
        z = [0.0] * 60
        z[5:7] = [-7.0, -7.0]
        z[30:32] = [-7.0, -7.0]
        self.assertEqual(len(model.find_events(z, 6.0, "down")), 2)

    def test_masked_bins_break_runs(self):
        z = [0.0] * 20
        z[5:7] = [-7.0, -7.0]
        mask = [False] * 20
        mask[6] = True
        self.assertEqual(model.find_events(z, 6.0, "down", mask=mask), [])

    def test_incidents_merge_across_signals(self):
        a = {"onset": 10, "detect": 11, "end": 14, "signal": "gtr"}
        b = {"onset": 16, "detect": 17, "end": 18, "signal": "bgp"}
        c = {"onset": 60, "detect": 61, "end": 62, "signal": "bgp"}
        incidents = model.merge_incidents([c, a, b])
        self.assertEqual([len(i["events"]) for i in incidents], [2, 1])
        self.assertEqual((incidents[0]["onset"], incidents[0]["end"]), (10, 18))


def country_matrix(n=2 * WEEK, sizes=None):
    sizes = sizes or {"AA": 400.0, "BB": 300.0, "CC": 200.0, "DD": 100.0}
    return {c: [v] * n for c, v in sizes.items()}


class CommonMode(unittest.TestCase):
    def test_uniform_drop_is_a_measurement_artifact(self):
        mat = country_matrix()
        t = 2 * WEEK - 1
        for row in mat.values():
            row[t] *= 0.6
        world, typical, artifact = model.common_mode(mat, list(mat), t)
        self.assertAlmostEqual(world, math.log(0.6), places=6)
        self.assertAlmostEqual(typical, math.log(0.6), places=6)
        self.assertTrue(artifact)

    def test_concentrated_drop_is_real(self):
        mat = country_matrix()
        t = 2 * WEEK - 1
        mat["BB"][t] = 0.0
        world, typical, artifact = model.common_mode(mat, list(mat), t)
        self.assertLess(world, -0.3)
        self.assertAlmostEqual(typical, 0.0, places=6)
        self.assertFalse(artifact)

    def test_attribution_names_the_country(self):
        mat = country_matrix()
        t = 2 * WEEK - 1
        mat["BB"][t] = 30.0
        top = model.attribution(mat, list(mat), t, -1)
        self.assertEqual(top[0]["country"], "BB")
        self.assertAlmostEqual(top[0]["share"], 1.0)
        self.assertAlmostEqual(top[0]["change_pct"], -90.0)


class GlobalSeries(unittest.TestCase):
    def test_sum_and_coverage_rule(self):
        mat = country_matrix(n=200)
        mat["DD"][10] = None  # 10% of the weight missing
        mat["DD"][11] = None
        x, info = model.global_series(mat, "sum")
        self.assertAlmostEqual(x[0], 1000.0)
        self.assertIsNone(x[10])
        self.assertEqual(info["panel"], ["AA", "BB", "CC", "DD"])

    def test_all_missing_bin_is_none_not_zero(self):
        mat = country_matrix(n=200)
        for row in mat.values():
            row[50] = None
        self.assertIsNone(model.global_series(mat, "sum")[0][50])

    def test_precision_weights_penalise_only_noisy_countries(self):
        rng = random.Random(3)
        n = 4 * WEEK
        mat = {
            "QUIET1": [100 * math.exp(rng.gauss(0, 0.02)) for _ in range(n)],
            "QUIET2": [100 * math.exp(rng.gauss(0, 0.02)) for _ in range(n)],
            "NOISY": [100 * math.exp(rng.gauss(0, 0.2)) for _ in range(n)],
        }
        w = model.precision_weights(mat, {"QUIET1": 1.0, "QUIET2": 1.0, "NOISY": 1.0})
        self.assertAlmostEqual(w["QUIET1"], 1.0, delta=0.15)
        self.assertLess(w["NOISY"], 0.03)
        self.assertLessEqual(max(w.values()), 1.0)


class Calibration(unittest.TestCase):
    def test_gpd_fit_recovers_parameters(self):
        rng = random.Random(4)
        xi, sigma = 0.3, 2.0
        sample = [sigma / xi * ((1 - rng.random()) ** (-xi) - 1) for _ in range(20000)]
        est_xi, est_sigma = gpd_fit_pwm(sample)
        self.assertAlmostEqual(est_xi, xi, delta=0.05)
        self.assertAlmostEqual(est_sigma, sigma, delta=0.1)

    def test_return_level_exponential_limit(self):
        self.assertAlmostEqual(return_level(3.0, 0.0, 2.0, 1.0, 30.0), 3.0 + 2.0 * math.log(30.0))


class Ledger(unittest.TestCase):
    def test_same_or_overlapping_incident_is_known(self):
        ledger = [{"id": "INC-A", "onset_epoch": 100000, "until_epoch": 150000}]
        self.assertTrue(_is_known({"onset_epoch": 100000 + 3 * 3600}, ledger))  # onset drifted
        self.assertTrue(_is_known({"onset_epoch": 150000 + 3600}, ledger))  # rebound within 4 h
        self.assertFalse(_is_known({"onset_epoch": 150000 + 10 * 3600}, ledger))
        self.assertFalse(_is_known({"onset_epoch": 100000}, []))


if __name__ == "__main__":
    unittest.main()
