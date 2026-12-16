import calendar
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout

from sentinel import cli, followup

DAY = 86400
ONSET = calendar.timegm((2026, 12, 12, 0, 0, 0))


def entry(**kw):
    e = {"id": "CAT-X", "onset_epoch": ONSET, "status": "done", "classification": "disaster", "updated_at": "2026-12-12T06:00Z"}
    e.update(kw)
    return e


class Schedule(unittest.TestCase):
    def test_checks_come_one_three_and_seven_days_after_onset_then_stop(self):
        self.assertEqual(followup.next_check(ONSET, ONSET + 3600), ONSET + DAY)
        self.assertEqual(followup.next_check(ONSET, ONSET + DAY), ONSET + 3 * DAY)
        self.assertEqual(followup.next_check(ONSET, ONSET + 5 * DAY), ONSET + 7 * DAY)
        self.assertIsNone(followup.next_check(ONSET, ONSET + 7 * DAY))

    def test_only_closed_events_of_changing_kinds_are_followed(self):
        now = ONSET + 2 * DAY
        ledger = [
            entry(id="a"),
            entry(id="b", classification="calendar"),
            entry(id="c", classification="duplicate"),
            entry(id="d", status="analyzing"),
            entry(id="e", followup_closed=True),
            entry(id="f", classification="shock", next_check_epoch=now + 1),
        ]
        self.assertEqual([r["id"] for r in followup.due(ledger, now)], ["a"])

    def test_entry_closed_before_followups_existed_is_due_from_its_last_update(self):
        e = entry(updated_at="2026-12-15T01:12Z")  # closed three days after onset
        self.assertEqual(followup.due_at(e), ONSET + 7 * DAY)
        self.assertEqual(followup.due([e], ONSET + 4 * DAY), [])

    def test_revision_counts_and_moves_the_next_check(self):
        e = entry()
        followup.apply(e, ONSET + DAY + 60, revision="사망 13명")
        followup.apply(e, ONSET + 3 * DAY + 60, checked=True)
        self.assertEqual([r["n"] for r in e["revisions"]], [1])
        self.assertEqual(e["next_check_epoch"], ONSET + 7 * DAY)
        followup.apply(e, ONSET + 7 * DAY + 60, revision="최종 집계", final=True)
        self.assertEqual((len(e["revisions"]), e["next_check_epoch"], e["followup_closed"]), (2, None, True))
        self.assertIsNone(followup.due_at(e))

    def test_figures_still_moving_at_the_last_check_buy_weekly_checks_up_to_four_weeks(self):
        e = entry()
        followup.apply(e, ONSET + 7 * DAY + 60, revision="사망 13명 → 15명")
        self.assertEqual(e["next_check_epoch"], ONSET + 14 * DAY + 60)
        followup.apply(e, ONSET + 14 * DAY + 60, checked=True)
        self.assertIsNone(e["next_check_epoch"])  # nothing new: follow-up ends
        late = entry()
        followup.apply(late, ONSET + 22 * DAY, revision="x")
        self.assertIsNone(late["next_check_epoch"])  # a week later would pass 28 days

    def test_a_person_can_ask_for_an_early_check(self):
        e = entry(next_check_epoch=ONSET + 7 * DAY)
        followup.apply(e, ONSET + DAY, check_at=ONSET + DAY)
        self.assertEqual([r["id"] for r in followup.due([e], ONSET + DAY)], ["CAT-X"])


class LedgerCommand(unittest.TestCase):
    def run_cli(self, path, *args):
        with redirect_stdout(io.StringIO()):
            cli.main(["ledger", *args, "--ledger", path])
        with open(path) as fh:
            return {e["id"]: e for e in map(json.loads, fh)}

    def test_closing_schedules_the_first_check_and_revision_is_recorded(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "l.jsonl")
            self.run_cli(path, "EVT-1", "--onset-epoch", str(ONSET), "--status", "analyzing")
            got = self.run_cli(path, "EVT-1", "--status", "done", "--classification", "disaster")["EVT-1"]
            self.assertIn("next_check_epoch", got)
            got = self.run_cli(path, "EVT-1", "--revision", "사망 13명, 부상 1,772명")["EVT-1"]
            self.assertEqual(got["revisions"][0]["summary"], "사망 13명, 부상 1,772명")
            got = self.run_cli(path, "EVT-1", "--checked", "--final")["EVT-1"]
            self.assertTrue(got["followup_closed"])

    def test_events_that_are_not_followed_refuse_a_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "l.jsonl")
            self.run_cli(path, "EVT-2", "--onset-epoch", str(ONSET), "--status", "done", "--classification", "calendar")
            with self.assertRaises(SystemExit), redirect_stdout(io.StringIO()):
                cli.main(["ledger", "EVT-2", "--revision", "x", "--ledger", path])


if __name__ == "__main__":
    unittest.main()
