import calendar
import json
import math
import os
import random
import tempfile
import unittest

from sentinel import behaviour, watch
from sentinel.ioda import BIN, save_cache
from sentinel.model import DAY, WEEK

PRODUCTS = list(behaviour.PRODUCTS)


def world(weeks=6, countries=8, noise=0.02, seed=0, same_offset=False):
    """Countries with a daily and weekly rhythm in their own local time, plus small noise."""
    rng = random.Random(seed)
    n = weeks * WEEK
    codes = [f"C{i:02d}" for i in range(countries)]
    off = {c: [0 if same_offset else 4 * i - 12] * n for i, c in enumerate(codes)}
    X = {}
    for k, p in enumerate(PRODUCTS):
        X[p] = {}
        for i, c in enumerate(codes):
            level = 100.0 * (i + 1) * (k + 1)
            X[p][c] = [
                level
                * (1 + 0.5 * math.sin(2 * math.pi * (t + off[c][t]) / DAY))
                * (0.8 if ((t + off[c][t]) // DAY) % 7 >= 5 else 1.0)
                * math.exp(rng.gauss(0, noise))
                for t in range(n)
            ]
    return X, off, codes, n


def scale(X, products, code, bins, factor):
    for p in products:
        for t in bins:
            X[p][code][t] *= factor


class Pieces(unittest.TestCase):
    def test_bounded_change_is_symmetric(self):
        self.assertAlmostEqual(behaviour.bounded(math.log(2)), 0.5)
        self.assertAlmostEqual(behaviour.bounded(math.log(0.5)), -0.5)
        self.assertAlmostEqual(behaviour.bounded(0.0), 0.0)

    def test_reference_follows_local_time_across_a_clock_change(self):
        n = 6 * WEEK
        change = 5 * WEEK + 100
        off = [2 if t < change else 4 for t in range(n)]  # clocks go forward one hour
        row = [100.0 + (t + off[t]) % DAY for t in range(n)]  # a pure function of local time
        blank = [False] * n
        for t in (change, change + 7, change + DAY + 3):
            usual, recent = behaviour.references(row, blank, blank, off, t)
            self.assertAlmostEqual(usual, row[t])
            self.assertAlmostEqual(recent, row[t])

    def test_unusual_and_dark_weeks_do_not_serve_as_usual(self):
        n = 6 * WEEK
        row = [100.0] * n
        t = n - 1
        for k in (1, 2):
            row[t - WEEK * k] = 300.0
        soft = [v > 200 for v in row]
        blank = [False] * n
        usual, recent = behaviour.references(row, soft, blank, [0] * n, t)
        self.assertAlmostEqual(usual, 100.0)
        self.assertAlmostEqual(recent, 200.0)  # median of 300, 300, 100, 100
        self.assertEqual(behaviour.references(row, soft, soft, [0] * n, t), (100.0, 100.0))

    def test_closer_expectation_wins(self):
        a, b = behaviour.log_ratios(150.0, 100.0, 148.0)
        self.assertAlmostEqual(a, math.log(1.5))
        self.assertAlmostEqual(b, math.log(150 / 148))

    def test_own_tail_is_never_below_the_noise_multiple(self):
        rng = random.Random(1)
        devs = [rng.gauss(0, 0.05) for _ in range(4 * WEEK)]
        self.assertGreaterEqual(behaviour.own_tail(devs), behaviour.KAPPA * 0.05 * 0.9)
        self.assertIsNone(behaviour.own_tail(devs[:WEEK]))

    def test_a_change_counts_at_most_twice_its_size_before_the_level_correction(self):
        cap = behaviour.rebound_cap
        self.assertEqual(cap(0.3, 0.0, 2), 0.0)  # after a low day: an ordinary hour is no rise
        self.assertAlmostEqual(cap(0.3, 0.1, 2), 0.2)
        self.assertEqual(cap(0.3, 0.3, 2), 0.3)
        self.assertEqual(cap(-0.3, 0.1, 2), 0.0)  # after a high day: an hour above the reference is no fall
        self.assertAlmostEqual(cap(-0.3, -0.05, 2), -0.1)
        self.assertEqual(cap(-0.1, -0.3, 2), -0.1)  # the correction made the change smaller: unchanged
        self.assertEqual(cap(0.3, 0.0, None), 0.3)

    def test_agreement_needs_two_groups(self):
        tails = dict.fromkeys(PRODUCTS, 0.1)
        self.assertEqual(behaviour.agreement({"search": 0.5, "maps": 0.5, "youtube": 0.01, "gmail": 0.0}, tails), (0.0, 3))
        level, groups = behaviour.agreement({"search": 0.5, "maps": 0.0, "youtube": -0.3, "gmail": 0.0}, tails)
        self.assertAlmostEqual(level, 3.0)
        self.assertEqual(groups, 3)
        self.assertEqual(behaviour.agreement({"search": 0.5}, tails), (0.0, 1))


class Events(unittest.TestCase):
    def test_quiet_world_stays_below_any_threshold(self):
        X, off, codes, n = world()
        res = behaviour.evaluate(X, off, codes, n)
        self.assertLess(max(v for v in res["peak"] if v is not None), 2.0)
        self.assertLess(max(v for v in res["breadth"] if v is not None), 0.3)

    def test_two_products_of_different_groups_make_an_event_and_one_group_does_not(self):
        X, off, codes, n = world()
        a, b = n - 200, n - 100
        scale(X, ["search", "youtube"], "C00", range(a, a + 4), 1.6)
        scale(X, ["search", "maps"], "C01", range(b, b + 4), 1.6)  # Search and Maps are one group
        res = behaviour.evaluate(X, off, codes, n)
        self.assertTrue(all(res["novel"]["C00"][t] > 2.5 for t in range(a, a + 4)))
        self.assertEqual(max(res["novel"]["C01"][b - 4 : b + 8]), 0.0)
        self.assertGreater(max(res["peak"][a : a + 4]), 2.5)
        fp = behaviour.fingerprint(res, "C00", a + 1)
        self.assertGreater(fp["search"], 25)
        self.assertLess(abs(fp["gmail"]), 10)

    def test_same_clock_time_next_day_is_a_regime_not_news(self):
        X, off, codes, n = world()
        first = n - 3 * DAY - 20
        for day in range(3):
            scale(X, ["search", "youtube"], "C02", range(first + day * DAY, first + day * DAY + 4), 1.6)
        res = behaviour.evaluate(X, off, codes, n)
        self.assertGreater(min(res["novel"]["C02"][first : first + 4]), 0)
        for day in (1, 2):
            self.assertGreater(res["level"]["C02"][first + day * DAY + 1], 0)  # still unusual...
            self.assertEqual(max(res["novel"]["C02"][first + day * DAY : first + day * DAY + 4]), 0.0)  # ...but not new

    def test_long_regime_becomes_normal_and_its_end_is_quiet(self):
        X, off, codes, n = world(weeks=11)
        tails = behaviour.evaluate(X, off, codes, n)["tails"]  # the scale a live run has stored
        slot = 20
        for day in range(4 * 7, 8 * 7):  # four weeks of nightly surges, then back to normal
            scale(X, ["search", "youtube"], "C03", range(day * DAY + slot, day * DAY + slot + 4), 1.7)
        res = behaviour.evaluate(X, off, codes, n, tails)
        night = lambda day: range(day * DAY + slot, day * DAY + slot + 4)  # noqa: E731
        self.assertGreater(min(res["novel"]["C03"][t] for t in night(28)), 0)  # the first night is news
        self.assertEqual(max(res["level"]["C03"][t] for t in night(54)), 0.0)  # week four: the regime is normal
        for day in range(56, 70):  # after it ends, the nights match the usual again
            self.assertEqual(max(res["level"]["C03"][t] for t in night(day)), 0.0)

    def test_step_across_time_zones_is_a_data_problem_and_is_held(self):
        X, off, codes, n = world()
        t0 = n - 150
        for c in codes:
            scale(X, ["search", "youtube"], c, range(t0, n), 2.0)
        res = behaviour.evaluate(X, off, codes, n)
        self.assertTrue(res["hold"]["search"][t0] and res["hold"]["youtube"][t0 + behaviour.HOLD_BINS - 1])
        self.assertFalse(res["hold"]["gmail"][t0])
        self.assertTrue(all(res["held"][t0 : t0 + behaviour.HOLD_BINS]))
        self.assertEqual(max((v or 0.0) for v in res["peak"][t0 : t0 + behaviour.HOLD_BINS]), 0.0)

    def test_step_within_one_time_zone_can_be_people(self):
        X, off, codes, n = world(same_offset=True)
        t0 = n - 150
        for c in codes:
            scale(X, ["search", "youtube"], c, range(t0, t0 + 4), 2.0)  # midnight of a shared new year
        res = behaviour.evaluate(X, off, codes, n)
        self.assertFalse(any(res["hold"]["search"]))
        self.assertEqual(res["breadth"][t0 + 1], 1.0)

    def test_holiday_morning_is_not_dark(self):
        """Christmas 2026 in France: YouTube -63%, Maps -67%, Search -32%, Gmail +4%."""
        holiday = {"search": math.log(0.68), "youtube": math.log(0.37), "maps": math.log(0.33), "gmail": math.log(1.04)}
        self.assertFalse(behaviour.is_dark(holiday))
        self.assertTrue(behaviour.is_dark(dict(holiday, search=math.log(0.2))))
        self.assertTrue(behaviour.is_dark({"search": math.log(0.1), "youtube": math.log(0.1), "maps": None, "gmail": None}))

    def test_two_products_collapsing_on_a_holiday_do_not_quarantine_the_country(self):
        X, off, codes, n = world()
        t0 = n - 5 * DAY
        scale(X, ["maps", "youtube"], "C04", range(t0, t0 + 6), 0.3)
        res = behaviour.evaluate(X, off, codes, n)
        self.assertFalse(any(res["dark"]["C04"][t0:n]))
        self.assertFalse(any(res["quarantine"]["C04"][t0:n]))

    def test_dark_country_is_context_and_is_quarantined(self):
        X, off, codes, n = world()
        t0 = n - 5 * DAY
        scale(X, PRODUCTS, "C04", range(t0, t0 + 6), 0.05)
        scale(X, ["search", "youtube"], "C04", range(t0 + 2 * DAY + 10, t0 + 2 * DAY + 14), 1.8)
        res = behaviour.evaluate(X, off, codes, n)
        self.assertTrue(all(res["dark"]["C04"][t0 : t0 + 6]))
        self.assertTrue(all(res["quarantine"]["C04"][t0:n]))
        self.assertEqual(max(res["novel"]["C04"][t0:n]), 0.0)
        self.assertFalse(any(res["quarantine"]["C05"]))


class EndToEnd(unittest.TestCase):
    CODES = ["BR", "DE", "FR", "IN", "JP", "MX", "NG", "US"]
    END = calendar.timegm((2026, 8, 20, 12, 0, 0))  # no clock changes in the 84 days before

    def cache(self, tmp, surge):
        start = self.END - watch.HISTORY_DAYS * 86400
        n = (self.END - start) // BIN
        rng = random.Random(3)
        for k, product in enumerate(behaviour.PRODUCTS.values()):
            series = {}
            for i, c in enumerate(self.CODES):
                series[c] = {}
                for t in range(n):
                    v = 100.0 * (i + 1) * (1 + 0.5 * math.sin(2 * math.pi * t / DAY)) * math.exp(rng.gauss(0, 0.02))
                    if surge and c in surge and k < 2 and n - 9 <= t < n - 3:
                        v *= 1.7
                    series[c][start + t * BIN] = v
            save_cache(tmp, watch.cache_name(product), series, start, self.END)
        return start

    def config(self, tmp):
        start = self.cache(tmp, None)
        res = watch.run(watch.load_products(start, self.END, tmp), start, self.END, self.CODES)
        return {
            "persist": 2,
            "merge_bins": 8,
            "catalog": {"enabled": False},
            "panel": self.CODES,
            "tails": res["tails"],
            "thresholds": {"breadth": {"notable": 0.3, "major": 0.9}, "country": {"notable": 2.3, "major": 9.0}},
        }

    def test_detect_fires_once_then_knows_the_event(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = self.config(tmp)
            self.assertEqual(watch.detect(config, self.END, tmp)["status"], "QUIET")
            self.cache(tmp, {"BR", "MX", "US"})
            result = watch.detect(config, self.END, tmp)
            self.assertEqual(result["status"], "FIRE")
            (inc,) = result["fire"]
            self.assertEqual(inc["tier"], "notable")
            self.assertEqual({c["country"] for c in inc["countries"]}, {"BR", "MX", "US"})
            self.assertEqual({s["statistic"] for s in inc["statistics"]}, {"breadth", "country"})
            self.assertTrue(all(c["direction"] == "up" and c["change_pct"]["search"] > 30 for c in inc["countries"]))
            json.dumps(result)  # the whole result must be serialisable
            self.assertEqual(watch.handoff(result)["incidents"][0]["id"], inc["id"])
            ledger = [{"id": inc["id"], "onset_epoch": inc["onset_epoch"], "until_epoch": inc["until_epoch"]}]
            again = watch.detect(config, self.END, tmp, ledger=ledger)
            self.assertEqual((again["status"], len(again["known"])), ("QUIET", 1))

    def test_stale_products_degrade_instead_of_guessing(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = self.config(tmp)
            result = watch.detect(config, self.END + 12 * 3600, tmp)
            self.assertEqual(result["status"], "DEGRADED")
            self.assertTrue(all(p["stale"] for p in result["products"].values()))

    def test_offsets_table_covers_the_panel(self):
        with open(os.path.join(os.path.dirname(behaviour.OFFSETS_FILE), "..", "config", "behaviour.json")) as fh:
            panel = json.load(fh)["panel"]
        with open(behaviour.OFFSETS_FILE) as fh:
            table = json.load(fh)["countries"]
        self.assertEqual([c for c in panel if c not in table], [])
        off = behaviour.utc_offsets(["DE", "IN"], calendar.timegm((2026, 3, 28, 0, 0, 0)), 3 * DAY)
        self.assertEqual((off["DE"][0], off["DE"][-1], off["IN"][0]), (2, 4, 11))


if __name__ == "__main__":
    unittest.main()
