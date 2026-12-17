# Run log format

One folder per episode: `runs/<YYYYMMDD-HHMMSS>-<task-slug>/`

```
run.md          # frontmatter + short narrative
steps.jsonl     # one JSON object per primitive call
frames/         # step-<NNN>-<camera>.jpg (raw) and step-<NNN>-<camera>-grid.jpg (overlay)
```

## run.md frontmatter

```yaml
task: sort socks — move red sock to bin A
skill_used: pick-flat-sock        # or "none (improvised)"
outcome: success                  # success | partial | failure | aborted
verification: human               # human | auto
auto_check: "sock visible in bin A on cam2"   # what was checked, if auto
human_feedback: "ok"              # free text, verbatim
failure_mode: null                # short label if not success, e.g. "sock slipped on lift"
```

Body: 3–10 lines — what you intended, what happened, what surprised you.

## steps.jsonl line

```json
{"step": 7, "t": "12:03:41", "tool": "move", "args": {"forward": 2.0, "up": -3.0},
 "pose_before": {}, "pose_after": {}, "frames": ["frames/step-007-cam1-grid.jpg"],
 "note": "descending to sock at C4"}
```

`pose_*` use whatever `get_pose()` returns. Log failures and errors too.
Failed runs are as valuable as successful ones; never delete them.
