import calendar
import unittest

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

    def test_same_earthquake_from_two_catalogues_is_one_event(self):
        a = {"id": "CAT-USGS-a", "source": "usgs", "kind": "earthquake", "country": "VE", "onset_epoch": T0, "tier": "notable"}
        b = {"id": "CAT-GDACS-EQ9", "source": "gdacs", "kind": "earthquake", "country": "VE", "onset_epoch": T0 + 600, "tier": "major"}
        (one,) = catalog.merge([b, a])
        self.assertEqual((one["id"], one["also"], one["tier"]), ("CAT-USGS-a", ["CAT-GDACS-EQ9"], "major"))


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
