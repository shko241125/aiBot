"""Follow-up of analysed events whose figures keep changing.

A disaster's death toll, the number of injured and what caused it are rarely final when the
event is first analysed: the 12 December 2026 Barič explosion was reported with 11 deaths on the
day and 13 two days later. Events of the classes below are therefore checked again 1, 3 and 7
days after their onset, and weekly after that for as long as each check still finds something
new (up to 28 days after onset). Each check either records a revision (what changed, with its source in
the report) or only moves the next check on. The analyst can also end the follow-up early, when
the authorities have published final figures.
"""

import calendar
import time

CLASSES = {"disaster", "shock", "weather", "infrastructure", "shutdown"}
OFFSETS = (1 * 86400, 3 * 86400, 7 * 86400)  # after onset
STILL_MOVING = 7 * 86400  # after the last scheduled check, a revision buys one more check a week later
MAX_AGE = 28 * 86400  # ...but never later than this after onset


def parse(stamp):
    """Ledger timestamps look like 2026-12-15T01:12Z."""
    if not stamp:
        return None
    return calendar.timegm(time.strptime(stamp.rstrip("Z"), "%Y-%m-%dT%H:%M"))


def next_check(onset, after):
    """The first scheduled check later than `after`, or None once the last one has passed."""
    return next((onset + off for off in OFFSETS if onset + off > after), None)


def eligible(entry):
    return entry.get("status") == "done" and entry.get("classification") in CLASSES and not entry.get("followup_closed")


def due_at(entry):
    """When this entry is next due for a check. An entry closed before follow-ups existed has no
    stored time; it is due at the first scheduled check after it was last updated."""
    if not eligible(entry):
        return None
    if "next_check_epoch" in entry:
        return entry["next_check_epoch"]
    last = parse(entry.get("last_checked_at")) or parse(entry.get("updated_at")) or entry["onset_epoch"]
    return next_check(entry["onset_epoch"], last)


def due(ledger, now):
    """Entries whose next check has come, oldest first, as the detector reports them."""
    out = []
    for entry in ledger:
        at = due_at(entry)
        if at is not None and at <= now:
            out.append(
                {
                    "id": entry["id"],
                    "classification": entry["classification"],
                    "report": entry.get("report"),
                    "onset_epoch": entry["onset_epoch"],
                    "due_epoch": at,
                    "revisions": len(entry.get("revisions", [])),
                    "last_checked_at": entry.get("last_checked_at") or entry.get("updated_at"),
                }
            )
    return sorted(out, key=lambda r: r["due_epoch"])


def stamp(epoch):
    return time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(epoch))


def apply(entry, now, revision=None, checked=False, final=False, check_at=None):
    """Change a ledger entry in place. Returns the entry.

    revision: one line saying what changed (a new revision is recorded);
    checked:  checked, nothing material changed;
    final:    no further checks (with or without a revision);
    check_at: schedule the next check at this time (a person asks for an early look).
    """
    if revision:
        revs = entry.setdefault("revisions", [])
        revs.append({"n": len(revs) + 1, "at": stamp(now), "summary": revision})
    if revision or checked or final:
        entry["last_checked_at"] = stamp(now)
        nxt = None if final else next_check(entry["onset_epoch"], now)
        if nxt is None and revision and not final and now + STILL_MOVING <= entry["onset_epoch"] + MAX_AGE:
            nxt = now + STILL_MOVING  # figures were still changing at the last scheduled check
        entry["next_check_epoch"] = nxt
        if final:
            entry["followup_closed"] = True
    if check_at is not None:
        entry["next_check_epoch"] = check_at
        entry.pop("followup_closed", None)
    return entry


def on_close(entry, now):
    """When an analysis closes, schedule the first follow-up if the event's class needs one."""
    if eligible(entry) and "next_check_epoch" not in entry:
        entry["last_checked_at"] = stamp(now)
        entry["next_check_epoch"] = next_check(entry["onset_epoch"], now)
    return entry
