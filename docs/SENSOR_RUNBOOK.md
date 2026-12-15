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

If the command fails, run it once more. If it fails again, reply with the last line of the error and stop.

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
`detect` and otherwise proceed exactly as above, including arming the analysis task on `FIRE`, so
that a drill exercises the whole sensor path. The one difference: in a drill, ignore the 2-hour
rule in step 2 (a drill is deliberate; still do not re-arm a task that is already armed). Add the
content of `/tmp/handoff.json` to your reply.

The analysis task carries no text, so the analyst it wakes will look at the present, not at the
replayed moment. To have the past incident analysed too, a person sends the analyst session the
same `DRILL` line with that hand-off.

## Limits

Do not analyse the incident yourself. Do not edit, commit or push anything. Do not change
thresholds, task prompts, settings or the environment. Nobody is watching, so do not ask questions.
