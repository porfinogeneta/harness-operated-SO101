---
name: pick-flat-sock                # kebab-case, matches folder name
description: One line — when to use this skill (the harness reads only this to decide relevance)
status: verified                    # proposed | verified | stale | deprecated
last_verified: 2026-01-01           # MANDATORY. Updated only by learn/reverify-skill.md
verified_by: human                  # human | auto
success_rate: 3/3                   # successes/attempts across supporting runs
supporting_runs:                    # run folder names from runs/
  - 20260101-120000-pick-sock
primitives: [rotate_base, move, tilt_gripper, open_gripper, close_gripper]
preconditions:                      # must be true BEFORE starting (check via camera)
  - Sock is flat inside the workspace, not overlapping other socks
postconditions:                     # must be true AFTER (check via camera); used for auto-verification
  - Sock is held in gripper and lifted above the table
parameters:                         # what the harness fills in per use
  - sock_cell: grid cell label from the overlay (e.g. "C4")
recovery:                           # skills/recovery/ entries for known failure modes
  - recovery/regrasp-after-slip
---

# <Skill title>

## Steps
1. Numbered, concrete, in terms of primitives and parameters.
2. Include a verification look (grid-overlaid frames) after steps that can fail.

## Reference images
Paths under `images/<skill-name>/`, loaded on demand — do not load unless unsure.
- `images/pick-flat-sock/success-after-grasp.jpg` — what a good grasp looks like
- `images/pick-flat-sock/fail-sock-slipped.jpg` — what a failed grasp looks like

## Known failure modes
- Symptom → likely cause → recovery skill.

## Notes
Anything learned that doesn't fit above. Cite run IDs.
