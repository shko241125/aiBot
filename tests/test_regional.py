import math
import random
import unittest

from sentinel import regional
from sentinel.model import DAY, WEEK, find_events

N = 3 * WEEK


def world(seed=0, noise=0.01, n=N):
    """Thirty regions spanning four orders of magnitude in size, with small multiplicative noise."""
    rng = random.Random(seed)
    sizes = {f"C{i:02d}": 10 ** (2 + 4 * i / 29) for i in range(30)}
    mat = {c: [m * math.exp(rng.gauss(0, noise)) for _ in range(n)] for c, m in sizes.items()}
    pop = {c: m * 5e3 for c, m in sizes.items()}
    return mat, pop


LAW = {"a": 0.2, "alpha": 0.8}
KAPPA = 3.0


class Deficits(unittest.TestCase):
    def test_flat_series_has_no_deficit_and_a_drop_is_measured(self):
        row = [100.0] * (2 * WEEK)
        row[-1] = 60.0
        rho = regional.relative_deficits({"X": row})["X"]
        self.assertAlmostEqual(rho[-2], 0.0)
        self.assertAlmostEqual(rho[-1], 0.4)

    def test_needs_two_earlier_days_to_judge(self):
        rho = regional.relative_deficits({"X": [100.0] * (2 * DAY)})["X"]
        self.assertIsNone(rho[DAY])  # only one reference so far
        self.assertIsNone(rho[2 * DAY - 1])

    def test_a_count_that_never_moves_still_has_one_unit_of_uncertainty(self):
        prep = regional.prepare({"X": [250.0] * (2 * WEEK)})
        self.assertAlmostEqual(prep["noise"]["X"], 1 / 250)


class ScalingLaw(unittest.TestCase):
    def test_exponent_is_recovered(self):
        rng = random.Random(5)
        pop = {f"R{i}": 10 ** rng.uniform(5, 9) for i in range(150)}
        noise = {c: 0.3 * p ** (0.7 - 1) * math.exp(rng.gauss(0, 0.3)) for c, p in pop.items()}
        law = regional.fit_scaling_law(noise, pop)
        self.assertAlmostEqual(law["alpha"], 0.7, delta=0.03)
        self.assertAlmostEqual(law["a"], 0.3, delta=0.12)

    def test_tiny_territories_do_not_enter_the_fit(self):
        pop = {"BIG1": 1e7, "BIG2": 1e8, "BIG3": 1e9, "TINY": 1e3}
        noise = {c: 0.3 * p ** -0.3 for c, p in pop.items()}
        noise["TINY"] = 5.0  # wildly off the line
        self.assertEqual(regional.fit_scaling_law(noise, pop)["regions"], 3)

    def test_people_fallback_follows_network_size(self):
        size = {"A": 100.0, "B": 1000.0, "C": 10000.0, "NEW": 1000.0}
        out = regional.people({"A": 1e6, "B": 1e7, "C": 1e8}, size)
        self.assertAlmostEqual(out["NEW"], 1e7, delta=1e5)


class Threshold(unittest.TestCase):
    def test_closed_form_is_where_the_score_reaches_k(self):
        k, p, s = 50.0, 2e7, 0.004
        rho = regional.region_threshold(LAW, KAPPA, k, p, s)
        prep = {"rho": {"X": [rho]}, "noise": {"X": s}}
        self.assertAlmostEqual(regional.region_scores(prep, {"X": p}, LAW, KAPPA, 0)["X"], k)

    def test_threshold_sits_between_pure_absolute_and_pure_relative(self):
        k = 50.0
        small, big = (regional.region_threshold(LAW, KAPPA, k, p) for p in (1e7, 1e9))
        self.assertGreater(small, big)  # relative threshold falls with size (not pure relative)
        self.assertLess(small * 1e7, big * 1e9)  # people threshold rises with size (not pure absolute)
        self.assertAlmostEqual((big * 1e9) / (small * 1e7), 100 ** LAW["alpha"])

    def test_regions_below_the_minimum_population_cannot_fire(self):
        k = 50.0
        floor = regional.min_population(LAW, k)
        self.assertGreater(regional.region_threshold(LAW, KAPPA, k, floor * 0.9), 1.0)
        self.assertLess(regional.region_threshold(LAW, KAPPA, k, floor * 1.1), 1.0)

    def test_norm(self):
        self.assertAlmostEqual(regional.norm([3.0, 4.0], 2), 5.0)
        self.assertAlmostEqual(regional.norm([3.0, 4.0], 60), 4.0, places=3)
        self.assertAlmostEqual(regional.norm([1e150, 1e150], 20), 1e150 * 2 ** 0.05)
        self.assertEqual(regional.norm([], 5), 0.0)


class Detection(unittest.TestCase):
    def setUp(self):
        self.mat, self.pop = world()
        self.k = 60.0

    def events(self, mat, guard=True):
        prep = regional.prepare(mat)
        score, mask = regional.score_series(prep, self.pop, LAW, KAPPA, guard)
        return find_events(score, self.k, "up"), prep, mask

    def test_quiet_world_is_quiet(self):
        self.assertEqual(self.events(self.mat)[0], [])

    def test_blackout_of_one_large_region_fires_and_names_it(self):
        for t in range(N - 6, N - 2):
            self.mat["C25"][t] *= 0.2
        found, prep, _ = self.events(self.mat)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["onset"], N - 6)
        top = regional.top_regions(prep, self.pop, LAW, KAPPA, self.k, found[0]["peak"])
        self.assertEqual(top[0]["country"], "C25")
        self.assertAlmostEqual(top[0]["change_pct"], -80, delta=3)
        self.assertLess(top[0]["threshold_pct"], 0)

    def test_blackout_of_a_micro_region_does_not_fire(self):
        self.pop["C00"] = 1e5
        self.assertLess(self.pop["C00"], regional.min_population(LAW, self.k))
        for t in range(N - 6, N - 2):
            self.mat["C00"][t] = 0.0
        self.assertEqual(self.events(self.mat)[0], [])

    def test_same_loss_everywhere_is_a_measurement_artifact(self):
        for row in self.mat.values():
            for t in range(N - 6, N - 2):
                row[t] *= 0.2
        found, _, mask = self.events(self.mat)
        self.assertEqual(found, [])
        self.assertTrue(all(mask[N - 6 : N - 2]))
        self.assertEqual(len(self.events(self.mat, guard=False)[0]), 1)

    def test_supporting_evidence_from_another_plane(self):
        for t in range(N - 6, N - 2):
            self.mat["C25"][t] *= 0.5
        seen = regional.deficit_near(self.mat, "C25", N - 4)
        self.assertAlmostEqual(seen["change_pct"], -50, delta=3)
        self.assertGreater(seen["noise_multiple"], 20)
        self.assertIsNone(regional.deficit_near(self.mat, "ZZ", N - 4))


class UpwardEvents(unittest.TestCase):
    def test_one_sided_up(self):
        z = [0.0] * 20
        z[5:7] = [9.0, 9.0]
        z[12:14] = [-9.0, -9.0]
        self.assertEqual([e["onset"] for e in find_events(z, 6.0, "up")], [5])
        self.assertEqual([e["onset"] for e in find_events(z, 6.0, "down")], [12])
        self.assertEqual(len(find_events(z, 6.0, "both")), 1)  # 4 h merge joins them


if __name__ == "__main__":
    unittest.main()
