import calendar
import io
import time
import unittest
import zipfile
from unittest import mock

from sentinel import catalog

NAMES = {"China": "CN", "Serbia": "RS", "Washington": "US", "Venezuela": "VE"}
T0 = calendar.timegm((2026, 12, 12, 2, 40, 0))


def usgs(place, kind="earthquake", alert=None, mag=5.4, t=T0, eid="x1"):
    return {"id": eid, "properties": {"place": place, "type": kind, "alert": alert, "mag": mag, "time": t * 1000, "title": place, "url": "u"}, "geometry": {"coordinates": [1.0, 2.0, 3.0]}}


class Parsers(unittest.TestCase):
    def test_usgs_keeps_alerts_and_named_non_earthquakes_only(self):
        body = {"features": [
            usgs("73 km ENE of Dingxi, China", alert="yellow", eid="a"),
            usgs("10 km N of Nowhere, China", alert="green", eid="b"),
            usgs("Prva Iskra Factory Explosion - 0 km NNE of Barič, Serbia", kind="explosion", mag=2.8, eid="c"),
            usgs("2 km ENE of Granite Falls, Washington", kind="explosion", mag=2.6, eid="d"),
            usgs("20 km W of Catia La Mar, Venezuela", alert="red", mag=7.5, eid="e"),
        ]}
        got = {e["id"]: e for e in catalog.parse_usgs(body, NAMES)}
        self.assertEqual(set(got), {"CAT-USGS-a", "CAT-USGS-c", "CAT-USGS-e"})
        self.assertEqual((got["CAT-USGS-a"]["country"], got["CAT-USGS-a"]["tier"]), ("CN", "notable"))
        self.assertEqual((got["CAT-USGS-c"]["country"], got["CAT-USGS-c"]["kind"]), ("RS", "explosion"))
        self.assertEqual(got["CAT-USGS-e"]["tier"], "major")
        self.assertEqual(got["CAT-USGS-c"]["onset_epoch"], T0)

    def test_gdacs_keeps_fresh_red_alerts_and_drops_droughts(self):
        f = lambda kind, level, date, eid: {"properties": {"eventtype": kind, "alertlevel": level, "fromdate": date, "eventid": eid, "name": "n", "country": "Nowhere, Serbia"}}  # noqa: E731
        body = {"features": [f("DR", "Red", "2026-12-12T00:00:00", 1), f("TC", "Orange", "2026-12-12T00:00:00", 2), f("EQ", "Red", "2026-12-12T03:00:00", 3), f("FL", "Red", "2026-11-01T00:00:00", 4)]}
        got = catalog.parse_gdacs(body, NAMES, T0 - 86400)
        self.assertEqual([(e["id"], e["country"], e["kind"]) for e in got], [("CAT-GDACS-EQ3", "RS", "earthquake")])

    def test_wikipedia_wants_this_year_a_disaster_word_and_a_high_rank(self):
        day = calendar.timegm((2026, 12, 12, 0, 0, 0))
        body = {"items": [{"articles": [
            {"article": "2026_Barič_explosion", "rank": 68, "views": 41858},
            {"article": "2026_FIFA_World_Cup", "rank": 5, "views": 9},
            {"article": "2020_Beirut_explosion", "rank": 40, "views": 9},
            {"article": "2026_Some_town_fire", "rank": 400, "views": 9},
        ]}]}
        got = catalog.parse_wikipedia(body, day, 100)
        self.assertEqual([e["title"] for e in got], ["2026 Barič explosion"])
        self.assertTrue(got[0]["id"].startswith("CAT-WIKI-2026-Bari"))

    def test_wikipedia_sees_wars_and_strikes(self):
        day = calendar.timegm((2026, 1, 3, 0, 0, 0))
        body = {"items": [{"articles": [
            {"article": "Venezuela", "rank": 3, "views": 9},
            {"article": "2026_United_States_strikes_in_Venezuela", "rank": 4, "views": 9},
            {"article": "American_strikes_on_Iranian_nuclear_sites", "rank": 7, "views": 9},
            {"article": "United_States_invasion_of_Panama", "rank": 25, "views": 9},  # history read beside the news
            {"article": "October_2023_Gaza−Israel_conflict", "rank": 6, "views": 9},
            {"article": "2022_Russian_invasion_of_Ukraine", "rank": 9, "views": 9},
            {"article": "World_War_II", "rank": 11, "views": 9},  # read every day
            {"article": "2026_Grammy_Awards", "rank": 12, "views": 9},  # "war" inside a word
            {"article": "India", "rank": 13, "views": 9},  # high the day before too
            {"article": "2026_Crans-Montana_bar_fire", "rank": 30, "views": 9},
        ]}]}
        previous = {"items": [{"articles": [{"article": "World_War_II", "rank": 20}, {"article": "India", "rank": 40}]}]}
        names = catalog.load_names()
        got = catalog.merge(catalog.parse_wikipedia(body, day, 100, previous, names))
        by_title = {e["title"]: e for e in got}
        self.assertEqual(
            set(by_title),
            {"2026 United States strikes in Venezuela", "American strikes on Iranian nuclear sites", "2026 Crans-Montana bar fire"},
        )
        self.assertEqual((by_title["2026 United States strikes in Venezuela"]["country"], by_title["2026 United States strikes in Venezuela"]["also"]), ("VE", ["CAT-WIKI-Venezuela"]))
        self.assertIsNone(by_title["2026 Crans-Montana bar fire"]["country"])  # not the state of Montana
        # without the previous day's list only dated titles are judged; and the year must be this year's
        got = catalog.parse_wikipedia(body, day, 100, None, names)
        self.assertEqual({e["title"] for e in got}, {"2026 United States strikes in Venezuela", "2026 Crans-Montana bar fire"})
        old = catalog.parse_wikipedia(body, calendar.timegm((2023, 10, 7, 0, 0, 0)), 100, None, names)
        self.assertEqual([(e["title"], e["country"]) for e in old], [("October 2023 Gaza−Israel conflict", "IL")])
        cuba = catalog.parse_wikipedia({"items": [{"articles": [{"article": "Cuba", "rank": 5}]}]}, day, 100, {"items": [{"articles": []}]}, names)
        self.assertEqual([(e["kind"], e["country"]) for e in cuba], [("country in the news", "CU")])

    def test_news_burst_is_a_country_taking_over_the_war_headlines(self):
        names = catalog.load_names()
        art = lambda title, at="20261228T080000Z": {"title": title, "seendate": at, "url": "u"}  # noqa: E731
        ukraine = [art("Russian missile attack hits Kyiv, Ukraine")] * 60
        cuba = [art("Trump says US launched strikes on Cuba", f"20261228T0{7 + i % 3}0000Z") for i in range(120)]
        now = calendar.timegm((2026, 12, 28, 13, 0, 0))
        before = {"articles": ukraine + [art("Explosion in Havana? No: drills off Cuba")] * 3}
        (ev,) = catalog.parse_news({"articles": cuba + ukraine}, before, names, now)
        self.assertEqual((ev["id"], ev["country"], ev["tier"], ev["kind"]), ("CAT-NEWS-CU-20261228", "CU", "major", "news burst"))
        self.assertEqual(ev["onset_epoch"], calendar.timegm((2026, 12, 28, 7, 0, 0)))
        self.assertEqual((ev["facts"]["headlines"], ev["facts"]["share"]), (120, 0.67))
        # the war that is in the headlines every day is not news, however many headlines it has
        self.assertEqual(catalog.parse_news({"articles": ukraine * 3}, {"articles": ukraine}, names, now), [])
        # a country already taking the headlines in the window before is not new either
        self.assertEqual(catalog.parse_news({"articles": cuba}, {"articles": cuba}, names, now), [])
        self.assertEqual(catalog.parse_news({}, {}, names, now), [])

    def test_same_earthquake_from_two_catalogues_is_one_event(self):
        a = {"id": "CAT-USGS-a", "source": "usgs", "kind": "earthquake", "country": "VE", "onset_epoch": T0, "tier": "notable"}
        b = {"id": "CAT-GDACS-EQ9", "source": "gdacs", "kind": "earthquake", "country": "VE", "onset_epoch": T0 + 600, "tier": "major"}
        (one,) = catalog.merge([b, a])
        self.assertEqual((one["id"], one["also"], one["tier"]), ("CAT-USGS-a", ["CAT-GDACS-EQ9"], "major"))


def gkg(slot, *titles):
    """A raw GDELT file as it is published: zipped, 27 tab-separated columns, the title in the last."""
    rows = [f"{slot}-{i}\t{slot}\t1\texample.com\thttps://example.com/{i}" + "\t" * 22 + f"<PAGE_LINKS>x</PAGE_LINKS><PAGE_TITLE>{t}</PAGE_TITLE>" for i, t in enumerate(titles)]
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr(f"{slot}.gkg.csv", "\n".join(rows) + "\n")
    return buf.getvalue()


class NewsFiles(unittest.TestCase):
    NOW = calendar.timegm((2026, 12, 28, 12, 59, 0))

    def fetch(self, absent=()):
        """fetch_news with a file for every slot but the `absent` ones (0 = the newest)."""
        asked = []

        def get(url, parse=None, **_):
            slot = url.rsplit("/", 1)[1].split(".")[0]
            asked.append(slot)
            age = (self.NOW - calendar.timegm((int(slot[:4]), int(slot[4:6]), int(slot[6:8]), int(slot[8:10]), int(slot[10:12]), 0))) // 900
            if age in absent:
                raise RuntimeError("404")
            return parse(gkg(slot, "US missile strikes hit Cuba" if age < 24 else "Missile hits Kyiv, Ukraine", "Quiet day"))

        with mock.patch.object(catalog, "_get", get):
            return catalog.fetch_news(self.NOW), asked

    def test_only_headlines_about_attacks_are_kept(self):
        got = catalog.parse_gkg(gkg("20261228080000", "Trump says US launched air strikes &#x2013; AP", "Dismissile of a case", "Cup final tonight", "Missiles hit Cuba&#39;s capital"))
        self.assertEqual([a["title"] for a in got], ["Trump says US launched air strikes \u2013 AP", "Missiles hit Cuba's capital"])
        self.assertEqual((got[1]["seendate"], got[1]["url"]), ("20261228T080000Z", "https://example.com/3"))

    def test_a_file_without_headlines_is_an_error_not_a_quiet_day(self):
        self.assertEqual(catalog.parse_gkg(gkg("20261228080000", "Cup final tonight")), [])
        with self.assertRaises(ValueError):
            catalog.parse_gkg(gkg("20261228080000"))

    def test_files_of_every_window_none_from_the_future(self):
        files, asked = self.fetch()
        self.assertEqual((len(asked), min(asked), max(asked)), (76, "20261227180000", "20261228124500"))
        self.assertEqual({a["title"] for f in files[:24] for a in f}, {"US missile strikes hit Cuba"})
        self.assertEqual({a["title"] for f in files[24:] for a in f}, {"Missile hits Kyiv, Ukraine"})

    def test_a_few_absent_files_are_tolerated_more_are_a_failed_source(self):
        files, _ = self.fetch(absent=range(6))
        self.assertEqual(sum(map(len, files[:24])), 18)
        with self.assertRaises(RuntimeError):
            self.fetch(absent=range(7))
        _, failed = self.failed_sources()
        self.assertEqual(failed, ["news"])

    def test_a_burst_between_two_looks_is_found_and_found_again_by_the_analyst(self):
        names = catalog.load_names()
        art = lambda title, slot: {"title": title, "url": "u", "seendate": slot[:8] + "T" + slot[8:] + "Z"}  # noqa: E731
        # as on 2027-01-02: the strike is news in the middle of the interval, so at the next look the
        # window before already holds it and its share cannot be three times as large
        start = calendar.timegm((2027, 1, 1, 23, 30, 0))

        def file(t):
            slot = time.strftime("%Y%m%d%H%M%S", time.gmtime(t))
            return [art("Missile hits Kyiv, Ukraine", slot)] * 3 + [art("US launches airstrikes against Iran", slot)] * (6 if t >= start else 0)

        def look(now):
            last = now - now % 900
            files = [file(last - i * 900) for i in range(76)]
            old = catalog.parse_news(*({"articles": [a for f in part for a in f]} for part in (files[:24], files[24:48])), names, now)
            return [e["country"] for e in old], catalog.news_bursts(files, names, now)

        tick = calendar.timegm((2027, 1, 2, 6, 59, 0))
        for now in (tick, tick + 12 * 60, tick + 3600):
            old, (ev,) = look(now)
            self.assertEqual((old, ev["id"]), ([], "CAT-NEWS-IR-20270101"))
        # six hours on a later window may date it a day later: the ledger still knows it
        ledger = [{"id": ev["id"], "onset_epoch": ev["onset_epoch"]}]
        later = dict(ev, id="CAT-NEWS-IR-20270102", onset_epoch=start + 7 * 3600)
        self.assertTrue(catalog.same_burst(later, ledger))
        self.assertFalse(catalog.same_burst(dict(later, onset_epoch=start + 36 * 3600), ledger))  # a new strike
        self.assertFalse(catalog.same_burst(dict(later, country="IQ"), ledger))

    def failed_sources(self):
        with mock.patch.object(catalog, "_get", side_effect=RuntimeError("down")):
            return catalog.fetch(self.NOW, {"usgs": False, "gdacs": False, "wikipedia": False})


class Response(unittest.TestCase):
    def res(self, maps):
        n = len(maps)
        flat = [0.01] * n
        return {"codes": ["RS"], "n": n, "dev": {"search": {"RS": flat}, "maps": {"RS": maps}}, "dark": {"RS": [False] * n}, "level": {"RS": [0.0] * n}}

    TAILS = {"search": {"RS": 0.15}, "maps": {"RS": 0.26}}

    def test_one_product_beyond_its_range_for_three_hours_is_a_response(self):
        maps = [0.0] * 4 + [0.45] * 8 + [0.0] * 12
        r = catalog.traffic_response(self.res(maps), "RS", 2, self.TAILS, 6, 24)
        self.assertEqual(r["status"], "response")
        self.assertEqual(r["products"]["maps"]["bins_beyond_own_range"], 8)
        self.assertEqual(r["products"]["maps"]["peak_change_pct"], 36)

    def test_a_short_blip_is_not(self):
        maps = [0.0] * 4 + [0.45] * 3 + [0.0] * 17
        self.assertEqual(catalog.traffic_response(self.res(maps), "RS", 2, self.TAILS, 6, 24)["status"], "none")

    def test_countries_outside_the_panel_are_said_to_be_so(self):
        r = self.res([0.0] * 24)
        self.assertEqual(catalog.traffic_response(r, "CN", 2, self.TAILS, 6, 24)["status"], "not-in-panel")
        self.assertEqual(catalog.traffic_response(r, None, 2, self.TAILS, 6, 24)["status"], "no-country")
        self.assertEqual(catalog.traffic_response(dict(r, n=5), "RS", 2, self.TAILS, 6, 24)["status"], "too-early")


if __name__ == "__main__":
    unittest.main()
