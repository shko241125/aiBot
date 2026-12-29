"""Simultaneous surge: three products of one country jumping together (docs/BEHAVIOUR.md, section 14)."""

import calendar
import json
import math
import random
import tempfile
import unittest
from unittest import mock

from sentinel import behaviour, watch
from sentinel.ioda import BIN, save_cache
from sentinel.model import DAY

PRODUCTS = list(behaviour.PRODUCTS)


def fake(n, codes, dev, quarantine=None):
    """A result as behaviour.evaluate returns it, with only what surge() reads."""
    return {
        "codes": codes,
        "dev": {p: {c: dev.get(c, {}).get(p, [0.0] * n) for c in codes} for p in PRODUCTS},
        "quarantine": {c: (quarantine or {}).get(c, [False] * n) for c in codes},
        "breadth": [0.0] * n,
    }


TAILS = {p: {"AA": 0.2, "BB": 0.2} for p in PRODUCTS}


class Pieces(unittest.TestCase):
    def test_the_third_largest_rise_counts(self):
        n = 3 * DAY
        rise = lambda *ps: {p: [0.3 if p in ps and t == n - 1 else 0.0 for t in range(n)] for p in PRODUCTS}  # noqa: E731
        for products, want in ((PRODUCTS, 1.5), (PRODUCTS[:3], 1.5), (PRODUCTS[:2], 0.0)):
            per, peak = behaviour.surge(fake(n, ["AA"], {"AA": rise(*products)}), TAILS)
            self.assertAlmostEqual(per["AA"][n - 1], want, msg=products)
            self.assertAlmostEqual(peak[n - 1], want)

    def test_three_reporting_products_are_enough_and_two_are_not(self):
        n = 3 * DAY
        dev = {p: [0.3] * n for p in PRODUCTS[:3]}
        dev["gmail"] = [None] * n  # Cuba's Search was missing on 2026-12-28; here it is Gmail
        dev["search"] = [0.0] * (n - 1) + [0.3]
        dev["youtube"] = [0.0] * (n - 1) + [0.3]
        dev["maps"] = [0.0] * (n - 1) + [0.3]
        per, _ = behaviour.surge(fake(n, ["AA"], {"AA": dev}), TAILS)
        self.assertAlmostEqual(per["AA"][n - 1], 1.5)
        dev["maps"] = [None] * n
        per, _ = behaviour.surge(fake(n, ["AA"], {"AA": dev}), TAILS)
        self.assertEqual(per["AA"][n - 1], 0.0)

    def test_the_day_after_a_low_day_is_not_news_by_itself(self):
        n = 3 * DAY
        rise = {p: [0.0] * (n - 1) + [0.3] for p in PRODUCTS}  # +1.5 night scales after the level correction
        for before, want in ((0.0, 0.0), (0.05, 0.5), (0.1, 1.0), (0.3, 1.5)):
            res = fake(n, ["AA"], {"AA": rise})
            # before the correction: an ordinary hour (Khmer New Year, Cuba's grid restored), a small
            # rise, a rise half the size (the Colombian quake the morning after a Monday holiday), the same
            res["unadjusted"] = {p: {"AA": [0.0] * (n - 1) + [before]} for p in PRODUCTS}
            per, _ = behaviour.surge(res, TAILS)
            self.assertAlmostEqual(per["AA"][n - 1], want, msg=before)
            per, _ = behaviour.surge(res, TAILS, rebound=None)
            self.assertAlmostEqual(per["AA"][n - 1], 1.5)  # without the cap the correction stands
        res = fake(n, ["AA"], {"AA": rise})  # three products rose before the correction, one fell
        res["unadjusted"] = {p: {"AA": [0.0] * (n - 1) + [v]} for p, v in zip(PRODUCTS, (0.4, 0.3, 0.3, -0.2))}
        self.assertAlmostEqual(behaviour.surge(res, TAILS)[0]["AA"][n - 1], 1.5)

    def settled(self, before, after, days, end_rise, dev=0.3, raw=None, night=True):
        """Surge of a country whose products moved from `before` to `after` (log ratio to the
        reference) `days` days ago and rose by `end_rise` in the last bin, at 02:00 local time."""
        n = 20 * DAY + 5
        first = n - 1 - days * DAY
        ratio = [before if t < first else after for t in range(n)]
        ratio[-1] = after + end_rise
        res = fake(n, ["AA"], {"AA": {p: [0.0] * (n - 1) + [dev] for p in PRODUCTS}})
        raw = raw or [100 * math.exp(v) for v in ratio]
        res.update(unadjusted={p: {"AA": ratio} for p in PRODUCTS}, X={p: {"AA": raw} for p in PRODUCTS}, off={"AA": [0] * n})
        return behaviour.surge(res, TAILS, night={"AA": [night] * n})[0]["AA"][n - 1]

    def test_a_rise_on_a_lower_level_that_has_settled_counts(self):
        self.assertAlmostEqual(self.settled(0.0, -1.2, 6, 0.3), 1.5)  # a week after a step to 30%
        self.assertEqual(self.settled(0.0, -1.2, 6, 0.3, night=False), 0.0)  # by day the cap stays
        with mock.patch.object(behaviour, "SETTLED_DAYS", None):
            self.assertEqual(self.settled(0.0, -1.2, 6, 0.3), 0.0)  # what the cap alone does

    def test_a_short_low_spell_is_not_a_settled_level(self):
        for days in (1, 2, 3):
            self.assertEqual(self.settled(0.0, -0.6, days, 0.6, dev=0.6), 0.0, msg=days)

    def test_the_way_back_from_a_long_holiday_is_not_news(self):
        self.assertEqual(self.settled(0.0, -0.3, 6, 0.3), 0.0)  # within SETTLED_MARGIN of the usual
        # a deeper spell passes in part: 0.2 of the 0.5 lies more than the margin below the usual
        self.assertAlmostEqual(self.settled(0.0, -0.5, 6, 0.5, dev=0.5), 2.0)

    def test_a_reference_that_crosses_over_is_not_a_rise(self):
        n = 20 * DAY + 5  # usage flat for two weeks after the step; only the ratio jumps (2026-04-15)
        self.assertEqual(self.settled(0.0, -3.2, 14, 3.2, dev=3.2, raw=[4.0] * n), 0.0)

    def test_same_clock_time_yesterday_is_a_regime(self):
        n = 3 * DAY
        nightly = {p: [0.3 if t % DAY == 5 else 0.0 for t in range(n)] for p in PRODUCTS}
        per, _ = behaviour.surge(fake(n, ["AA"], {"AA": nightly}), TAILS)
        self.assertGreater(per["AA"][5], 0)  # the first night is news
        self.assertEqual(per["AA"][DAY + 5], 0.0)  # the second is a habit (a Ramadan night)

    def test_quarantined_country_is_not_judged(self):
        n = 3 * DAY
        up = {p: [0.3] * n for p in PRODUCTS}
        per, _ = behaviour.surge(fake(n, ["AA"], {"AA": up}, {"AA": [True] * n}), TAILS)
        self.assertEqual(max(per["AA"]), 0.0)

    def test_night_is_the_country_s_own(self):
        start = calendar.timegm((2026, 12, 28, 0, 0, 0))
        night = behaviour.night_bins(start, {"CU": [-10] * DAY, "JP": [18] * DAY}, DAY)  # UTC-5, UTC+9
        cu = [t for t in range(DAY) if night["CU"][t]]
        jp = [t for t in range(DAY) if night["JP"][t]]
        self.assertEqual((cu[0], cu[-1], len(cu)), (10, 21, 12))  # 05:00-10:30 UTC = 00:00-05:30 Havana
        self.assertEqual((jp[0], jp[-1], len(jp)), (30, 41, 12))  # 15:00-20:30 UTC = 00:00-05:30 Tokyo

    def test_scale_is_a_high_night_quantile(self):
        n = 30 * DAY
        rng = random.Random(1)
        row = [rng.gauss(0, 0.05) for _ in range(n)]
        res = {"dev": {p: {"AA": row} for p in PRODUCTS}, "quarantine": {"AA": [False] * n}}
        tails = behaviour.estimate_surge_tails(res, {"AA": [t % DAY < 12 for t in range(n)]})
        self.assertTrue(0.1 < tails["search"]["AA"] < 0.2)  # about 2.6 sigma
        tails = behaviour.estimate_surge_tails(res, {"AA": [False] * n})
        self.assertIsNone(tails["search"]["AA"])  # no night seen: no scale, no surge


def result(n, novel, surge):
    """A minimal evaluate() result for watch.find: countries' levels and surges by bin."""
    codes = sorted(set(novel) | set(surge))
    row = lambda d, c: d.get(c, [0.0] * n)  # noqa: E731
    res = {
        "n": n,
        "codes": codes,
        "novel": {c: row(novel, c) for c in codes},
        "surge": {c: row(surge, c) for c in codes},
        "hold": {p: [False] * n for p in PRODUCTS},
    }
    res["breadth"] = [sum(1 for c in codes if res["novel"][c][t] > 0) / len(codes) for t in range(n)]
    res["peak"] = [max(res["novel"][c][t] for c in codes) for t in range(n)]
    res["surge_peak"] = [max(res["surge"][c][t] for c in codes) for t in range(n)]
    return res


TH = {"breadth": {"notable": 0.5, "major": 0.9}, "country": {"notable": 9.0, "major": 9.5}, "surge": dict(watch.SURGE_THRESHOLDS)}


def span(n, a, b, v):
    return [v if a <= t < b else 0.0 for t in range(n)]


class Grouping(unittest.TestCase):
    def test_surge_next_to_an_unrelated_event_stays_separate(self):
        # 2026-12-28: a late night in Europe until 07:00 UTC, then Cuba from 08:30 UTC
        n = 40
        novel = {c: span(n, 10, 20, 1.6) for c in ("SK", "HU", "NO")}
        novel["CU"] = span(n, 22, 26, 1.4)
        res = result(n, novel, {"CU": span(n, 22, 26, 1.14)})
        first, second = watch.find(res, TH, 2, 8)
        self.assertEqual({e["statistic"] for e in first["events"]}, {"breadth"})
        self.assertTrue(second["surge_only"])
        self.assertEqual((second["onset"], second["end"]), (22, 25))
        self.assertEqual(watch.ranked(res, 22, 25, 1.0, surge_first=True)[0], "CU")
        self.assertEqual(watch.ranked(res, 22, 25, 1.0)[0], "CU")  # 1.4 against nobody else

    def test_surge_of_a_leading_country_joins_its_event(self):
        # 2026-01-03: Venezuela's own level and its surge are one event
        n = 40
        res = result(n, {"VE": span(n, 10, 16, 3.1), "AA": [0.0] * n}, {"VE": span(n, 11, 17, 2.4)})
        th = dict(TH, country={"notable": 2.5, "major": 3.8})
        (inc,) = watch.find(res, th, 2, 8)
        self.assertLessEqual({"country", "surge"}, {e["statistic"] for e in inc["events"]})
        self.assertNotIn("surge_only", inc)

    def test_surge_is_known_only_as_itself(self):
        europe = {"id": "EVT-20261227T2330Z", "onset_epoch": 1798414200, "until_epoch": 1798423200}
        cuba = {"id": "EVT-20261228T0900Z-CU", "onset_epoch": 1798448400, "duration_hours": 2.0, "surge_only": True}
        self.assertFalse(watch._is_known(cuba, [europe]))
        self.assertFalse(watch._is_known(cuba, [dict(europe, onset_epoch=cuba["onset_epoch"], until_epoch=1798460000)]))
        self.assertTrue(watch._is_known(cuba, [europe, {"id": "EVT-20261228T0830Z-CU", "onset_epoch": 1798446600}]))
        self.assertFalse(watch._is_known(cuba, [{"id": "EVT-20261228T0830Z-VE", "onset_epoch": 1798446600}]))
        # an ordinary incident keeps the time rule
        self.assertTrue(watch._is_known({"onset_epoch": 1798437600}, [europe]))

    def test_configuration_without_the_statistic_does_not_use_it(self):
        n = 40
        res = result(n, {"AA": [0.0] * n}, {"CU": span(n, 22, 26, 1.5)})
        self.assertEqual(watch.find(res, {k: v for k, v in TH.items() if k != "surge"}, 2, 8), [])
        self.assertEqual(len(watch.find(res, TH, 2, 8)), 1)


class EndToEnd(unittest.TestCase):
    CODES = ["BR", "DE", "FR", "IN", "JP", "MX", "NG", "US"]
    END = calendar.timegm((2026, 8, 20, 12, 0, 0))

    def cache(self, tmp, factors, low=None, by=0.93):
        start = self.END - watch.HISTORY_DAYS * 86400
        n = (self.END - start) // BIN
        rng = random.Random(3)
        for product in behaviour.PRODUCTS:
            series = {}
            for i, c in enumerate(self.CODES):
                series[c] = {}
                for t in range(n):
                    v = 100.0 * (i + 1) * (1 + 0.5 * math.sin(2 * math.pi * t / DAY)) * math.exp(rng.gauss(0, 0.02))
                    if n - 9 <= t < n - 3:
                        v *= factors.get(c, {}).get(product, 1.0)
                    if t in (low or {}).get(c, ()):
                        v *= by  # enough to move the 24-hour level, not so much that the day is unusual
                    series[c][start + t * BIN] = v
            save_cache(tmp, watch.cache_name(behaviour.PRODUCTS[product]), series, start, self.END)
        return start

    def config(self, tmp):
        start = self.cache(tmp, {})
        res = watch.run(watch.load_products(start, self.END, tmp), start, self.END, self.CODES)
        return {
            "persist": 2,
            "merge_bins": 8,
            "catalog": {"enabled": False},
            "panel": self.CODES,
            "tails": res["tails"],
            "surge_tails": res["surge_tails"],
            "thresholds": {"breadth": {"notable": 0.3, "major": 0.9}, "country": {"notable": 2.3, "major": 9.0}, "surge": dict(watch.SURGE_THRESHOLDS)},
        }

    def test_an_ordinary_night_after_a_holiday_is_quiet_and_a_strike_still_fires(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = self.config(tmp)
            start = self.END - watch.HISTORY_DAYS * 86400
            n = (self.END - start) // BIN
            low = range(n - 9 - DAY, n - 9)  # a whole quiet day, then an ordinary night
            self.cache(tmp, {}, low={"JP": low})
            self.assertEqual(watch.detect(config, self.END, tmp)["fire"], [])
            res = watch.run(watch.load_products(start, self.END, tmp), start, self.END, self.CODES, config["tails"], config["surge_tails"])
            self.assertGreater(max(behaviour.surge(res, config["surge_tails"], rebound=None)[0]["JP"][n - 9 :]), 1.0)  # without the cap it would fire
            self.cache(tmp, {"JP": dict.fromkeys(behaviour.PRODUCTS, 1.5)}, low={"JP": low})
            (strike,) = watch.detect(config, self.END, tmp)["fire"]
            self.assertEqual(strike["countries"][0]["country"], "JP")
            self.assertIn("surge", [s["statistic"] for s in strike["statistics"]])

    def test_the_day_after_a_low_or_a_high_day_moves_no_country_level(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = self.config(tmp)
            start = self.END - watch.HISTORY_DAYS * 86400
            n = (self.END - start) // BIN
            for by in (0.93, 1.07):  # a holiday, then a day everyone was online; each followed by an ordinary morning
                self.cache(tmp, {}, low={"JP": range(n - 9 - DAY, n - 9)}, by=by)
                data = watch.load_products(start, self.END, tmp)
                res = watch.run(data, start, self.END, self.CODES, config["tails"], config["surge_tails"])
                self.assertEqual(max(res["level"]["JP"][n - 9 :]), 0.0, msg=by)
                with mock.patch.object(behaviour, "LEVEL_REBOUND", None):  # without the cap it reads as a change
                    res = watch.run(data, start, self.END, self.CODES, config["tails"], config["surge_tails"])
                self.assertGreater(max(res["level"]["JP"][n - 9 :]), 1.0, msg=by)

    def test_strike_on_one_country_fires_beside_a_wider_event_and_stays_news(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = self.config(tmp)
            self.assertEqual(watch.detect(config, self.END, tmp)["status"], "QUIET")
            wide = {"search": 1.7, "youtube": 1.7}  # two products: an event in breadth, no surge
            self.cache(tmp, {"BR": wide, "MX": wide, "US": wide, "JP": dict.fromkeys(behaviour.PRODUCTS, 1.25)})
            result = watch.detect(config, self.END, tmp)
            self.assertEqual(result["status"], "FIRE")
            wider, strike = sorted(result["fire"], key=lambda i: i.get("surge_only", False))
            self.assertIn("breadth", {s["statistic"] for s in wider["statistics"]})
            self.assertEqual(([s["statistic"] for s in strike["statistics"]], strike["countries"][0]["country"]), (["surge"], "JP"))
            self.assertEqual(strike["id"], wider["id"] + "-JP")  # same onset bin, its own id
            json.dumps(result)
            hand = watch.handoff(result)["incidents"]
            self.assertEqual(hand[1]["top_countries"][0] if hand[1]["id"] == strike["id"] else hand[0]["top_countries"][0], "JP")
            ledger = [{"id": wider["id"], "onset_epoch": wider["onset_epoch"], "until_epoch": wider["until_epoch"]}]
            again = watch.detect(config, self.END, tmp, ledger=ledger)
            self.assertEqual([i["id"] for i in again["fire"]], [strike["id"]])


if __name__ == "__main__":
    unittest.main()
