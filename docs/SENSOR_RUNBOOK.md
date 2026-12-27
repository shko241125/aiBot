# Sensor runbook

One tick of the traffic sentinel's sensor. You are a standing session woken on a schedule.
Do exactly this and nothing else; keep every reply to a few lines.

## 1. Detect

From the repository root, on the default branch with the latest code, run:

```
python3 -m sentinel detect --handoff /tmp/handoff.json > /tmp/detect.json; tail -n 1 /tmp/detect.json
```

It takes about three minutes and needs only the Python standard library. It looks for societal
events in how people use the Internet (what it measures: `docs/BEHAVIOUR.md`). The printed line
looks like `SENTINEL_STATUS=<status> new_incidents=<n> as_of=<time> [stale=...]`.

If the command fails, run it once more. If it fails again, do step 1b with `ERROR`, then reply with
the last line of the error and stop.

## 1b. Leave a heartbeat for the site

The site (https://claude.ai/artifact/Fx4D6eeqs3MXjeLeQXYFtA) shows when the sensor last observed
successfully and warns when that is too long ago (7 h late, 13 h stopped, 36 h gap). It can only
know this from the document `sensor` in the collection `status` of its data store, so write it on
every tick, also when detect failed. Skip this step in a drill (section 3).

Use the `ArtifactData` tool (load it through tool search if it is deferred), passing that URL.
If you do not have it, add `site=no-tool` to your reply and go on. `get` the document first.

- `QUIET` or `FIRE`: `set` it with string fields `last_ok` and `last_try` (both the `as_of` value
  of the status line, `YYYY-MM-DDTHH:MMZ`), `last_result` (the status) and `note` (empty).
- `DEGRADED` or `ERROR`: traffic was not judged, so keep `last_ok`. If the document exists,
  `update` it with `last_try` (the `as_of` value, or for `ERROR` the current UTC time as
  `date -u +%Y-%m-%dT%H:%MZ`), `last_result` and `note` (the `stale=` part of the status line, or
  the last line of the error, at most 120 characters), passing the `version` you read as
  `if_version`. If it does not exist, `set` it with those fields and no `last_ok`.

Apart from step 1c, never write anything else in the store. A failed write does not stop the tick: add `site=failed`
to your reply and go on.

## 1c. Log a holiday that needs no analysis

When the status line ends with `holidays=<n>`, `/tmp/handoff.json` has a list `holidays`: events of
a fixed-date holiday that the detector chose to log without an analysis (`sentinel/holiday.py`).
Skip this step in a drill. For each entry, in the same data store, `get` the document whose id is
the entry's `id` in the collection `events`:

- absent: `set` it with exactly the fields of the entry, unchanged;
- present: leave it.

If you `set` at least one document, wake the page keeper so the holiday also reaches the Page's
event history: find the task named `traffic-sentinel-page-sync` with `list_triggers`
(`include_completed: true`) and, unless it is already armed (`enabled` true and `run_once_at` in
the future), call `update_trigger` with its `trigger_id`, `enabled: true` and `run_once_at` two
minutes from now, as in section 2, step 3. Nothing else.

A holiday alone does not make the status `FIRE`: go on with section 2 by the status, as usual. Add
`holidays logged: <ids>` to your reply, or `site=failed` if a write failed (the next tick lists
the event again for 36 hours).

## 2. Act on the status

The line also says `revisits_due=<n>`: analysed events whose figures (deaths, injured, damage,
cause) are due to be checked again.

**`QUIET` or `DEGRADED` with `revisits_due=0`** — reply with the status line exactly, and stop.

**`FIRE`, or any status with `revisits_due` above 0** — arm the analysis task. It is a scheduled
task with no time schedule of its own; it runs only when this step gives it a run time.

1. Call `list_triggers` with `include_completed: true` and find the task named
   `traffic-sentinel-analysis`. (It switches itself off after every run, and the default list
   hides such tasks.) If there is none, reply `analysis task missing` with the status line, and stop.
2. Do not arm it again if it is already armed (`enabled` is true and `run_once_at` is in the
   future) or its last run was fired less than 2 hours ago: an analysis is pending or under way.
   Say so and stop. A task that is not enabled is not armed, whatever its `next_run_at` shows.
3. Otherwise call `update_trigger` with that task's `trigger_id`, `enabled: true`, and
   `run_once_at` set two minutes from now in UTC. Get the value with
   `date -u -d '+2 minutes' +%Y-%m-%dT%H:%M:00Z`.
   Pass nothing else: never `prompt`, never `cron_expression`.
4. Reply with the status line, the incident and revisit ids from `/tmp/handoff.json`, and the
   armed time.

Never use `fire_trigger` for this. It starts a fresh session that cannot push to the repository,
so its analysis would be lost.

If `list_triggers` or `update_trigger` is not available to you, say so plainly instead of
working around it.

## 3. Drills

If the message that woke you contains a line `DRILL as_of=<time>`, add `--as-of <time>` after
`detect`, skip step 1b (a replayed moment is not an observation), and otherwise proceed exactly as above, including arming the analysis task on `FIRE`, so
that a drill exercises the whole sensor path. The one difference: in a drill, ignore the 2-hour
rule in step 2 (a drill is deliberate; still do not re-arm a task that is already armed). Add the
content of `/tmp/handoff.json` to your reply.

The analysis task carries no text, so the analyst it wakes will look at the present, not at the
replayed moment. To have the past incident analysed too, a person sends the analyst session the
same `DRILL` line with that hand-off.

## Limits

Do not analyse the incident yourself. Do not edit, commit or push anything; the only thing you
write is the heartbeat document of step 1b and the holiday entries of step 1c. Do not change
thresholds, task prompts, settings or the environment. Nobody is watching, so do not ask questions.
