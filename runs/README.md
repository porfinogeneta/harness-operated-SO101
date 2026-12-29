# Run log format

One folder per episode, named `<YYYYMMDD-HHMMSS>-<task-slug>/`.

Every run starts in `runs/`. When it creates or updates a skill, move it to `skills/<name>/runs/`.
A run that used several skills stays in `runs/`.

```
run.md          # frontmatter + short narrative
steps.jsonl     # one JSON object per tool call
frames/         # step-<NNN>-<camera>.jpg, copied from the harness's tool-results folder
```

## run.md frontmatter

```yaml
task: pick up the red cube
success_criteria:                 # from the human, before the first move
  - cube is held clear of the table
skills_used: []                   # skill names; empty when improvised
outcome: success                  # success | failure; partial and aborted runs are deleted
end_result:                       # final frames, for the human to verify
  - frames/final-side_left.jpg
  - frames/final-side_right.jpg
  - frames/final-wrist.jpg
human_feedback: null              # free text, verbatim, if given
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
