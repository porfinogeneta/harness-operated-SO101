---
name: run-and-log
description: Runs a robot task as a recorded run, from the human's success criteria to the final camera frames. Use when the human asks the arm to achieve a result in the scene, such as picking, placing, pushing or stacking one object, including a retry. Don't use for compound tasks that need several skills or one skill over several objects (see plan-task), for looking only, direct one-off commands such as homing or opening the gripper, probing moves made only to observe the environment, or reading and editing files.
---

# run-and-log — running a task

Paths starting with `../` or `scripts/` are relative to this folder. `runs/` is `../../runs/`.

## Outcomes
| `outcome` | Meaning |
|---|---|
| `success` | every criterion is met in the final frames |
| `partial` | at least one criterion is met, not all |
| `failure` | no criterion is met |
| `aborted` | the attempt was cut short (server, hard limit, safety, human). Takes precedence over the others |

Keep every run folder, whatever the outcome.

## Steps
If the task needs several skills, or one skill over several objects, run the skill in
`../plan-task/SKILL.md` instead.

1. If a `../../runs/*/run.md` has `outcome: null`, that run was interrupted: set it to `aborted` and say so
   in its narrative.
2. Read `../../constraints/soft.md`.
3. Open the `SKILL.md` of every skill under "Skills" in `../../AGENTS.md` that fits the task, approved or
   not, and read its `constraints/soft.md`. Where an entry there contradicts a step of that `SKILL.md`,
   follow the entry.
4. Ask the human for the success criteria. If the request already states them, repeat them back and ask
   for confirmation. Do not move the arm before the human answers. If a fitting skill has different
   success criteria, state the difference and ask how to proceed.
5. Create `../../runs/<YYYYMMDD-HHMMSS>-<task-slug>/`. Copy `assets/run.md` into it as `run.md` and fill
   `task`, `success_criteria` and `skills_used`.
6. Call `get_robot_state`, then record it as in step 9.
7. State the next tool call and the result expected from it: the pose, and what a camera will show.
8. Make that one call.
9. Record it, also when the call failed or was rejected. Pass each camera image the harness saved to a
   file, straight after the call, before another one:
   `python3 scripts/record.py <run-folder> step '<json>' side_left=<image> side_right=<image> wrist=<image>`
   See `assets/steps.jsonl` for the keys of `<json>`; the script adds `step`, `t` and `frames`.
10. Compare the status, warnings, pose and all camera images with step 7. If they differ (including
    `completed_with_warnings`), put the likely cause in the next call's `note` and change the call. After
    three calls in a row miss the same sub-goal, ask the human how to proceed.
11. If the task is not finished, return to step 7.
12. `python3 scripts/record.py <run-folder> final side_left=<image> side_right=<image> wrist=<image>`
13. Check each criterion against the final frames. Fill `outcome`, `end_result`, `failure_mode` and the
    narrative in `run.md`.
14. Report the result per criterion to the human and ask for comments. Write them verbatim into
    `human_feedback`, or leave `null`.
15. If the run showed something about the arm, cameras, table or lighting, record it as described at the top of
    `../../constraints/soft.md`, whatever the outcome.
16. If `outcome` is `success` or `failure`, run the skill in `../write-skill/SKILL.md`.

A retry is a new run: confirm that the criteria still apply, and ask the human to reset the scene if it
needs it. If the human changes the criteria mid-run, close the run as `aborted` and start a new one.

## Error handling
A run that stops early still gets steps 13 to 15, with `outcome: aborted` and the reason in `failure_mode`.
- If the robot server does not answer, tell the human, including that the gripper may still be holding an
  object, and stop.
- If clipping, a rejection or a hard limit blocks the task, do not work around it. Tell the human and stop.
- If anything looks unsafe, stop and ask the human.
- If an argument is rejected, nothing moved: correct the argument and record both calls.
- If the cameras do not show what a criterion needs, ask the human to judge it. If the human is not
  available, count it as not met and say so in the narrative.
- If the tool images are not saved as files, record the steps without images, judge from the images in the
  replies, leave `end_result` empty and tell the human that the run has no frames.
