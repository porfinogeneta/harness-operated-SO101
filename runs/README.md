# Run log format

One folder per episode, named `<YYYYMMDD-HHMMSS>-<task-slug>/`.

| Episode | Goes in |
|---|---|
| Uses one skill | `skills/<name>/runs/` (`skills/_proposed/<name>/runs/` for a draft) |
| Uses several skills, or no skill yet | `runs/` |

```
run.md          # frontmatter + short narrative
steps.jsonl     # one JSON object per tool call
frames/         # step-<NNN>-<camera>.jpg, copied from the harness's tool-results folder
```

## run.md frontmatter

```yaml
task: pick up the red cube
skill_used: pick-cube             # or "none (improvised)"
outcome: success                  # success | partial | failure | aborted
verification: human               # human | auto
auto_check: "cube off the table in side_left and side_right"   # what was checked, if auto
human_feedback: "ok"              # free text, verbatim
failure_mode: null                # short label if not success, e.g. "cube slipped on lift"
```

Body: 3–10 lines — what you intended, what happened, what surprised you.

## steps.jsonl line

```json
{"step": 7, "t": "12:03:41", "tool": "move_up", "args": {"z": -3.0},
 "status": "ok", "warnings": [],
 "pose_before": {"ee.x": 0.24, "ee.y": 0.0, "ee.z": 0.05}, "pose_after": {"ee.x": 0.24, "ee.y": 0.0, "ee.z": 0.02},
 "frames": [], "note": "descending to cube; side_left shows jaws around it"}
```

`pose_*` use the keys of the pose JSON in tool replies. Log failures and errors too.
Failed runs are as valuable as successful ones; never delete them.
