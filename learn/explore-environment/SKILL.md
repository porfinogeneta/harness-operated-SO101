---
name: explore-environment
description: Measures the arm's reach, accuracy, gripper, wrist and camera views by moving it, and records them in `constraints/soft.md`. Use when the human asks to explore or map the setup, when `constraints/soft.md` lacks measured entries about the arm (before the first task, or to finish an earlier exploration), or when the arm, cameras or table have changed. Don't use for a task once those entries exist, for recording a single observation (see `learn/understand-environment/SKILL.md`), or for reading documented limits.
---

# explore-environment — measuring a new setup

The result is measured entries in `constraints/soft.md`, not a skill in `skills/`. This skill replaces `run-and-log` for the exploration: do not run `run-and-log` or `write-skill`, and keep the run even if it is partial or aborted, because the entries cite it.

Paths starting with `../` are relative to this folder; all others are relative to the repository root. Positions below are in cm; tool replies give metres.

## Before moving

1. Read `constraints/hard.md`, `constraints/soft.md`, `scripts/README.md` and the server's tool list. If they disagree about a tool, follow the tool list. If `constraints/soft.md` holds an unfinished exploration of this setup, do only the rows still "not tested".
2. Ask the human for the success criteria, for permission to move, and for any object or area to stay away from. Do not move before the human answers. Suggest this criterion: every row of the table in step 8 is measured, or marked "not tested" with the reason.
3. Create `runs/<YYYYMMDD-HHMMSS>-explore-environment/` with a `frames/` folder. Copy the structure of `../run-and-log/assets/run.md` into `run.md`, and append one line per tool call to `steps.jsonl` with the structure of `../run-and-log/assets/steps.jsonl`.
4. Call `get_robot_state`. Record the pose and, per camera, what is visible, what is hidden and where the objects are.

## Getting to the centre pose

5. If the gripper holds something, ask the human to take it. If the human cannot, ask permission to lower it onto a clear spot and open the jaws.
6. Raise the gripper with `move_up` to z 20. Call `move_position("HOME")`, record its pose and jaw opening, then raise to z 20 again. This is the **centre pose**. `move_position` moves in joint space and returns no warnings, so check the cameras; if its path from the current pose could cross an object, ask the human first.

## Measuring

7. After every call, compare the requested change with the change in the returned pose and check the cameras. Save the images that show a limit or a surprise as `frames/step-<NNN>-<camera>.jpg`.
8. Work through the rows in order. Return to the centre pose after each row and after each probed direction.

| Row | Learn | How |
|---|---|---|
| 1 | Start pose | The HOME pose and jaw opening from step 6. |
| 2 | Axis directions | +5 then -5 along x, y and z. Record which way the gripper goes in each camera image. |
| 3 | Accuracy | +1, -1, +5, -5, +10, -10 along each axis. Record achieved minus requested, and drift on the other axes and in `ee.wx/wy/wz`. |
| 4 | Repeatability | +5 then -5 along x, three times. Record the spread of the returned pose. |
| 5 | Gripper | `open_gripper` 0, 50, 100. Record what the wrist camera shows at each, then restore the HOME opening. |
| 6 | Wrist | `rotate_gripper` 45, -90, 45, then 90, -180, 90. Record the direction in the wrist image and any shift of the pose. |
| 7 | Reach at z 20 | Probe +x, -x, +y, -y, then the four corners (x and y increments in turn). Follow step 9. |
| 8 | Reach at z 8 | As row 7, only in directions where the side cameras show no object within 5 cm of the path down and across. Go down first, then across. |
| 9 | Height | Probe +z. Then, over a spot with no object within 5 cm, go down in 5 cm increments to z 5 and 1 cm increments to z 2. |

9. Probe in 5 cm increments. After each, apply the first case that fits. On a limit, return to the last pose that had no warning. Probe each limit once; probe again only if a result contradicts an earlier one.
   - **Unsafe:** any part of the arm is within 5 cm of an object or of the arm itself, or the cameras cannot show whether it is, or the gripper has left all views. The workspace box covers only the point between the fingertips, and there is no collision checking.
   - **Clipped:** `warnings` reports the workspace box on the probed axis. Record the value. Do not try to pass it. A warning about an axis that was not requested is drift, not a limit.
   - **Unreachable:** the pose changed by less than half the increment, or `warnings` reports that the target was not reached. That warning can also mean contact, so check for Unsafe first. Record the pose reached; this limit is often inside the box.

## Recording

10. After each row, record its findings in the entry format of step 3 in `../understand-environment/SKILL.md`, with the run ID as source. Record only what a move showed, not values read from documents. Recording per row keeps the findings if the session stops.
11. Give numbers and their conditions: "x reaches 33 cm at y 0, z 20", not "the far side is limited". Mark moves that caused contact, drift or an error as `avoid`. Mark older entries that a measurement contradicts as `superseded by <run>`; keep human entries and tell the human.
12. Return to the centre pose, call `move_position("HOME")` and save the last image of each camera as `frames/final-<camera>.jpg`. Fill `run.md`: `outcome` is `success` if the human's criteria are met, otherwise `failure`.
13. Report to the human what was measured, what was not tested and anything surprising. Commit the run and `constraints/soft.md`.

## Error handling

- If an object moved, stop, record it and ask the human to reset the scene. Then resume at the interrupted row, after step 4.
- If no spot is clear enough for row 8 or 9, mark the row "not tested" and ask the human whether to clear one.
- If the pose and the cameras disagree, stop probing and tell the human.
- If the same request gives different results, record both and lower the confidence.
- If the server stops answering, keep what is written and tell the human.
- If the session must end early, mark the remaining rows "not tested" in `constraints/soft.md` and `run.md`.
