---
name: pick-cube                     # kebab-case, matches folder name
description: One line — when to use this skill (the harness reads only this to decide relevance)
status: verified                    # proposed | verified | stale | deprecated
last_verified: 2026-01-01           # MANDATORY. Set when proposed; afterwards only learn/reverify-skill.md updates it
verified_by: human                  # human | auto
success_rate: 3/3                   # successes/attempts across supporting runs
supporting_runs:                    # run folder names from runs/
  - 20260101-120000-pick-cube
primitives: [get_robot_state, move_forward, move_sideways, move_up, rotate_gripper, open_gripper]
preconditions:                      # must be true BEFORE starting (check via camera)
  - Cube is on the table inside the workspace
postconditions:                     # must be true AFTER (check via camera); used for auto-verification
  - Cube is held in gripper and lifted above the table
parameters:                         # what the harness fills in per use
  - cube_position: x, y in metres in the robot frame
recovery:                           # skills/recovery/ entries for known failure modes
  - recovery/regrasp-after-slip
---

# <Skill title>

## Steps
1. Numbered, concrete, in terms of tools and parameters. Moves are relative, in cm.
2. Check the returned pose and camera images after steps that can fail.

## Reference images
Paths under `images/<skill-name>/`, loaded on demand — do not load unless unsure.
Leave empty until frames can be saved.
- `images/pick-cube/success-after-grasp.jpg` — what a good grasp looks like
- `images/pick-cube/fail-cube-slipped.jpg` — what a failed grasp looks like

## Known failure modes
- Symptom → likely cause → recovery skill.

## Notes
Anything learned that doesn't fit above. Cite run IDs.
