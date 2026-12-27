import calendar
import json
import math
import random
import tempfile
import unittest

from sentinel import behaviour, holiday, watch
from sentinel.ioda import BIN, save_cache
from sentinel.model import DAY


def rows(text):
    """country, level, local date, local time, search, youtube, maps, gmail"""
    out = []
    for line in text.strip().splitlines():
        c, level, date, clock, *change = line.split()
        out.append(
            {
                "country": c,
                "level": float(level),
                "local_date": date,
                "local_time": clock,
                "change_pct": dict(zip(("search", "youtube", "maps", "gmail"), map(int, change))),
            }
        )
    return out


# What the detector printed on 24 December 2026 (reports/EVT-20261224T0530Z.md, EVT-20261224T1200Z.md)
MORNING = rows("""
SK 2.16 2026-12-24 07:00 -30 -51 -60 1
HU 2.15 2026-12-24 07:00 -26 -50 -51 3
SE 1.96 2026-12-24 07:30 -29 -45 -71 0
IT 1.61 2026-12-24 08:00 -13 -38 -46 12
DE 1.49 2026-12-24 07:00 -20 -35 -50 4
PL 1.47 2026-12-24 07:30 -33 -44 -68 0
AT 1.42 2026-12-24 07:00 -21 -33 -55 6
CH 1.38 2026-12-24 07:00 -19 -31 -53 1
ES 1.37 2026-12-24 08:00 -22 -38 -45 9
BG 1.32 2026-12-24 07:30 -18 -35 -59 5
""")
EVENING = rows("""
TD 2.12 2026-12-24 16:30 -53 -41 -41 -58
PL 1.74 2026-12-24 17:30 -30 -45 -44 -25
PH 1.71 2026-12-25 00:30 27 42 11 10
SE 1.55 2026-12-24 17:00 -20 -38 -41 -17
PG 1.49 2026-12-25 02:30 25 28 49 15
NO 1.41 2026-12-24 17:30 -25 -37 -42 -20
SK 1.37 2026-12-24 17:30 -25 -38 -41 -14
US 1.33 2026-12-24 07:30 -7 -18 -25 6
DK 1.33 2026-12-24 17:30 -19 -35 -35 -24
CA 1.31 2026-12-24 07:30 -5 -20 -35 6
""")
# The ten strongest of 88 countries on 1 January 2026, from the replay of 2 December 2026
NEW_YEAR = rows("""
MZ 4.46 2026-01-01 03:30 51 73 80 3
GT 4.44 2026-01-01 02:00 45 68 71 15
CI 4.28 2026-01-01 03:00 48 65 80 8
VE 4.12 2026-01-01 03:00 38 68 79 7
EC 3.95 2026-01-01 02:30 41 71 78 12
MX 3.95 2026-01-01 03:00 37 60 68 -1
PE 3.83 2026-01-01 02:30 41 69 76 9
CR 3.67 2026-01-01 01:30 33 55 66 7
BO 3.57 2026-01-01 02:30 30 65 72 -2
BY 3.49 2026-01-01 03:00 48 52 67 -17
""")
# Christmas night in central Europe and the morning after in New Zealand (reports/EVT-20261225T2000Z.md)
REBOUND = rows("""
SK 1.65 2026-12-25 23:00 15 14 47 27
CZ 1.26 2026-12-25 21:30 8 0 37 23
HU 1.19 2026-12-25 21:30 7 -9 32 22
IT 1.15 2026-12-25 23:00 18 14 33 29
AT 1.15 2026-12-25 21:30 11 -1 38 19
NZ 1.08 2026-12-26 09:30 28 -4 35 24
""")
# Strongest country of every 2026 event caused by a power, network or earthquake failure
# (reports/2026-societal-events.md, reports/EVT-20261209T0200Z.md), as if it happened on a holiday
FAILURES = rows("""
PY 4.4 2026-12-25 16:00 -49 -75 -35 -54
VE 2.6 2026-12-25 19:00 -26 -48 -19 -36
CU 1.5 2026-12-25 17:30 -27 -51 -55 -36
AO 2.6 2026-12-25 07:00 -50 -50 -52 -36
HN 4.6 2026-12-25 12:30 -46 -68 -23 -38
CI 3.5 2026-12-25 17:00 -38 -55 -6 -45
PY 3.7 2026-12-25 00:00 -55 -58 -27 -51
""")


CHRISTMAS_NEW_YEAR = ["12-24", "12-25", "12-31", "01-01"]  # the date logic below is tested on these


def judge(countries, **options):
    options.setdefault("dates", CHRISTMAS_NEW_YEAR)
    return holiday.judge(countries, options, need=4, strong=2.5)


class Judgement(unittest.TestCase):
    def test_christmas_eve_morning_is_only_logged(self):
        self.assertEqual(judge(MORNING), {"dates": ["12-24"], "fits": 10, "odd": [], "minor": [], "log_only": True})

    def test_christmas_eve_evening_is_analysed_because_of_chad(self):
        verdict = judge(EVENING)
        self.assertEqual((verdict["fits"], verdict["log_only"]), (9, False))
        self.assertEqual(verdict["odd"], [{"country": "TD", "why": "all-down"}])
        self.assertTrue(judge(EVENING[1:])["log_only"])  # without Chad it is the holiday alone

    def test_new_year_2026_is_only_logged(self):
        self.assertEqual(judge(NEW_YEAR), {"dates": ["01-01"], "fits": 10, "odd": [], "minor": [], "log_only": True})
        # Every one of these ten is stronger than Chad was on 24 December: an accident of that size
        # would only be named in the record, one strong enough to be an event by itself is analysed.
        chad = dict(EVENING[0], local_date="2026-01-01")
        self.assertEqual(judge(NEW_YEAR + [chad])["minor"], ["TD"])
        self.assertFalse(judge(NEW_YEAR + [dict(chad, level=2.5)])["log_only"])

    def test_a_holiday_morning_that_used_to_count_as_a_blackout_fits(self):
        # France, 25 December 2026, no longer dark since the three-product rule (docs/BEHAVIOUR.md, section 12)
        france = rows("FR 2.3 2026-12-25 08:00 -32 -63 -67 4")
        self.assertTrue(judge([dict(c, local_date="2026-12-25") for c in MORNING[:9]] + france)["log_only"])

    def test_every_failure_of_2026_would_be_seen_on_a_holiday(self):
        for failure in FAILURES:
            self.assertFalse(judge(MORNING[:9] + [failure])["log_only"], failure)

    def test_other_days_are_not_touched(self):
        for day in ("2026-12-23", "2026-12-26", "2027-04-02"):
            self.assertIsNone(judge([dict(c, local_date=day) for c in MORNING]))
        self.assertTrue(judge([dict(c, local_date="2027-01-01") for c in MORNING])["log_only"])

    def test_the_date_is_the_country_s_own(self):
        late = dict(MORNING[0], country="NZ", local_date="2026-12-26")
        self.assertEqual(judge(MORNING[:9] + [late])["odd"], [{"country": "NZ", "why": "date"}])

    def test_rebound_after_a_quiet_holiday_is_only_logged(self):
        self.assertEqual(judge(REBOUND), {"dates": ["12-25"], "fits": 6, "odd": [], "minor": [], "log_only": True})
        news = dict(REBOUND[1], change_pct=dict(REBOUND[1]["change_pct"], search=45))  # looking things up
        self.assertEqual(judge(REBOUND[:1] + REBOUND[2:] + [news])["odd"], [{"country": "CZ", "why": "search-up"}])
        strong = dict(REBOUND[5], level=2.5)
        self.assertEqual(judge(REBOUND[:5] + [strong])["odd"], [{"country": "NZ", "why": "date"}])
        self.assertIsNone(judge([dict(c, local_date="2026-12-28") for c in REBOUND]))

    def test_too_few_countries_are_not_a_holiday(self):
        self.assertIsNone(judge(MORNING[:3]))
        self.assertIsNone(judge(FAILURES[:1]))

    def test_shapes_a_holiday_does_not_make(self):
        def why(**change):
            return holiday.odd(dict(MORNING[0], change_pct=dict(MORNING[0]["change_pct"], **change)), ["12-24"], -30, 2.5)

        self.assertIsNone(why())
        self.assertEqual(why(search=35), "search-up")
        self.assertEqual(why(maps=0), "maps-not-down")
        self.assertEqual(why(maps=None), "maps-not-down")
        self.assertEqual(why(gmail=None), "gmail-missing")
        # a weekday holiday: work mail stops, people still watch (Chile, 12 October 2026)
        self.assertIsNone(why(search=-32, youtube=-14, maps=-60, gmail=-36))
        # a failure takes everything (Honduras grid, 10 September 2026)
        self.assertEqual(why(search=-46, youtube=-68, maps=-23, gmail=-38), "all-down")
        self.assertEqual(why(search=-46, youtube=None, maps=-23, gmail=-38), "all-down")

    def test_weak_odd_countries_beyond_the_listed_ones_are_noted_not_analysed(self):
        weak = dict(FAILURES[2], country="ML", level=1.1)
        verdict = judge(MORNING + [weak])
        self.assertTrue(verdict["log_only"])
        self.assertEqual(verdict["minor"], ["ML"])
        self.assertFalse(judge(MORNING + [dict(weak, level=2.5)])["log_only"])  # an event by itself

    def test_default_dates_cover_the_fixed_holidays_seen_in_2026(self):
        for day in ("12-26", "01-06", "01-07", "05-01", "10-12", "11-02"):
            self.assertIn(day, holiday.DEFAULTS["dates"])

    def test_can_be_switched_off(self):
        self.assertIsNone(judge(MORNING, enabled=False))


class EndToEnd(unittest.TestCase):
    CODES = ["ID", "IN", "JP", "KE", "NG", "PH", "TR", "ZA"]  # no clock changes
    END = calendar.timegm((2026, 12, 24, 12, 0, 0))

    def cache(self, tmp, end, factors):
        start = end - watch.HISTORY_DAYS * 86400
        n = (end - start) // BIN
        rng = random.Random(3)
        for name, product in behaviour.PRODUCTS.items():
            series = {}
            for i, c in enumerate(self.CODES):
                series[c] = {}
                for t in range(n):
                    v = 100.0 * (i + 1) * (1 + 0.5 * math.sin(2 * math.pi * t / DAY)) * math.exp(rng.gauss(0, 0.02))
                    if n - 9 <= t < n - 3:
                        v *= factors.get(c, {}).get(name, 1.0)
                    series[c][start + t * BIN] = v
            save_cache(tmp, watch.cache_name(product), series, start, end)
        return start

    def run_detect(self, end, factors, ledger=None):
        with tempfile.TemporaryDirectory() as tmp:
            start = self.cache(tmp, end, {})
            res = watch.run(watch.load_products(start, end, tmp), start, end, self.CODES)
            config = {
                "persist": 2,
                "merge_bins": 8,
                "catalog": {"enabled": False},
                "panel": self.CODES,
                "tails": res["tails"],
                "thresholds": {
                    "breadth": {"notable": 0.3, "major": 0.95, "notable_countries": 4},
                    "country": {"notable": 50.0, "major": 90.0},
                },
            }
            self.cache(tmp, end, factors)
            return watch.detect(config, end, tmp, ledger=ledger)

    HOLIDAY = {"maps": 0.5, "youtube": 0.6, "search": 0.8}
    FAILURE = {"maps": 0.55, "youtube": 0.5, "search": 0.5, "gmail": 0.45}

    def test_holiday_is_quiet_and_leaves_a_record(self):
        result = self.run_detect(self.END, {c: self.HOLIDAY for c in self.CODES[:6]})
        self.assertEqual((result["status"], result["fire"], len(result["holidays"])), ("QUIET", [], 1))
        json.dumps(result)
        hand = watch.handoff(result)
        self.assertEqual(hand["incidents"], [])
        (doc,) = hand["holidays"]
        self.assertEqual(doc["id"], result["holidays"][0]["id"])
        self.assertEqual((doc["cls"], doc["size"], doc["auto"]), ("달력·종교", "6개국", "holiday"))
        self.assertNotIn("conclusion", doc)
        self.assertTrue(all(isinstance(v, str) for v in doc.values()))

    def test_accident_inside_the_holiday_fires_and_names_the_country(self):
        factors = {c: self.HOLIDAY for c in self.CODES[:6]}
        factors["NG"] = self.FAILURE
        result = self.run_detect(self.END, factors)
        self.assertEqual((result["status"], result["holidays"]), ("FIRE", []))
        (item,) = watch.handoff(result)["incidents"]
        self.assertEqual(item["holiday"]["odd"], [{"country": "NG", "why": "all-down"}])

    def test_same_pattern_on_an_ordinary_day_fires(self):
        result = self.run_detect(self.END - 14 * 86400, {c: self.HOLIDAY for c in self.CODES[:6]})
        self.assertEqual((result["status"], result["holidays"]), ("FIRE", []))
        self.assertNotIn("holiday", watch.handoff(result)["incidents"][0])


if __name__ == "__main__":
    unittest.main()
