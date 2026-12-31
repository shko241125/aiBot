import unittest
from unittest import mock

from sentinel import ioda
from sentinel.ioda import BIN


def fake_server(refuse=lambda codes: False):
    """Stand-in for ioda.get: answers one flat series per country, or 400 when `refuse` says so."""
    calls = []

    def get(path, params=None, **_):
        codes = path.rsplit("/", 1)[1].split(",")
        calls.append(codes)
        if refuse(codes):
            raise ioda.BadRequest("400")
        n = (params["until"] - params["from"]) // BIN
        return {"data": [[{"entityCode": c, "from": params["from"], "step": BIN, "values": [1.0] * n} for c in codes]]}

    return get, calls


CODES = [f"{a}{b}" for a in "ABCDEFGHIJ" for b in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"][:250]
START, END = 1_000_000 * BIN, 1_000_000 * BIN + 2 * 86400


class FetchSignalTest(unittest.TestCase):
    def test_requests_are_batched(self):
        get, calls = fake_server(refuse=lambda codes: len(codes) > ioda.BATCH)
        with mock.patch.object(ioda, "get", get):
            series = ioda.fetch_signal("gtr", START, END, CODES)
        self.assertEqual(sorted(series), sorted(CODES))
        self.assertTrue(all(len(c) <= ioda.BATCH for c in calls))
        self.assertEqual(len(series["AA"]), (END - START) // BIN)

    def test_one_refused_country_is_left_out(self):
        get, _ = fake_server(refuse=lambda codes: "BC" in codes)
        with mock.patch.object(ioda, "get", get), mock.patch("sys.stderr"):
            series = ioda.fetch_signal("gtr", START, END, CODES)
        self.assertNotIn("BC", series)
        self.assertEqual(len(series), len(CODES) - 1)

    def test_refused_country_is_not_asked_again_in_later_chunks(self):
        get, calls = fake_server(refuse=lambda codes: "BC" in codes)
        with mock.patch.object(ioda, "get", get), mock.patch("sys.stderr"):
            ioda.fetch_signal("gtr", START, START + 2 * ioda.CHUNK, CODES)
        self.assertEqual(sum(1 for c in calls if c == ["BC"]), 1)

    def test_request_broken_for_everyone_still_fails(self):
        get, calls = fake_server(refuse=lambda codes: True)
        with mock.patch.object(ioda, "get", get), mock.patch("sys.stderr"):
            with self.assertRaises(ioda.BadRequest):
                ioda.fetch_signal("gtr", START, END, CODES)
        self.assertLess(len(calls), 120)

    def test_client_error_is_not_retried(self):
        err = ioda.urllib.error.HTTPError("u", 400, "Bad Request", {}, None)
        with mock.patch.object(ioda.urllib.request, "urlopen", side_effect=err) as op, mock.patch.object(ioda.time, "sleep"):
            with self.assertRaises(ioda.BadRequest):
                ioda.get("/x")
        self.assertEqual(op.call_count, 1)

    def test_a_passing_403_is_retried_and_a_lasting_one_is_a_refusal(self):
        err = ioda.urllib.error.HTTPError("u", 403, "Forbidden", {}, None)
        ok = mock.MagicMock()
        ok.__enter__.return_value.read.return_value = b'{"data": [{"code": "FR"}]}'
        with mock.patch.object(ioda.urllib.request, "urlopen", side_effect=[err, err, ok]) as op, mock.patch.object(ioda.time, "sleep"):
            self.assertEqual(ioda.country_codes(), ["FR"])
        self.assertEqual(op.call_count, 3)
        with mock.patch.object(ioda.urllib.request, "urlopen", side_effect=err) as op, mock.patch.object(ioda.time, "sleep"):
            with self.assertRaises(ioda.BadRequest):
                ioda.get("/x")
        self.assertEqual(op.call_count, 4)


if __name__ == "__main__":
    unittest.main()
