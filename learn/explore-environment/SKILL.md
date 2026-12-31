---
name: explore-environment
description: Measures a new setup by moving the arm (reach, accuracy, gripper, wrist, camera views) and records the results as soft constraints. Use when the human asks to explore, map or resume exploring the setup, after the arm, cameras or table change, or before a first task when `constraints/soft.md` has no reach measurements (run this, then the task). Don't use for tasks in a measured setup, for recording a single observation, or for reading documented limits.
---

# explore-environment — measuring a new setup

The result is measured entries in `../../constraints/soft.md`, not a skill in `skills/`. This skill replaces `run-and-log` for the exploration: do not run `run-and-log` or `write-skill`. Run scripts from this folder; paths starting with `../` or `assets/` are relative to it. Positions are in cm; tool replies give metres.

## Always

**A small move can end far from its target.** Near the joint limits a move of 1 to 5 cm can drop the gripper by more than 10 cm or swing it into the arm, sometimes with `status: ok` and no warning. Nothing prevents this: there is no collision checking, and the workspace box covers only the point between the fingertips.

- **Record** every tool call straight after it, before the next one:
  `python3 ../run-and-log/scripts/record.py <run-folder> step '<json>' side_left=<image> side_right=<image> wrist=<image>`
  See `../run-and-log/assets/steps.jsonl` for the keys of `<json>`. If the images are not saved as files, leave the image arguments out, skip the `final` call in step 11, leave `end_result: []` and tell the human.
- **Check** after every call: compare the returned pose with the requested one on all three axes and in `ee.wx/wy/wz`, and look at all cameras.
- **Stop the direction** at the first move where any of these holds: `warnings` is not empty; the requested axis fell short by more than 0.5 cm; the other axes moved more than 1 cm in total since the direction began; `ee.wx/wy/wz` differs from the centre pose by more than 0.3 rad on any axis; a camera shows the arm close to itself, to an object or, above z 5, to the table; or the gripper is out of both side views.
- **Retreat** by reversing the moves of this direction one at a time, last first, including the move that stopped it. Check after each. If the pose does not come back, or a camera shows contact, stop and ask the human. Do not call `move_position` to get out: it moves in joint space along an unpredictable path and returns no warnings.

## Steps

1. Read `../../constraints/hard.md`, `../../constraints/soft.md`, `../../scripts/README.md` and the server's tool list. If they disagree about a tool, follow the tool list.
2. Ask the human to clear the table, for the success criteria, for permission to move, and for any area to stay away from. Do not move before the human answers. Suggest this criterion: every row of the table in step 9 is measured, or marked "not tested" with the reason. If the table cannot be cleared, do rows 1 to 6 only if nothing stands higher than 5 cm, and leave rows 7 to 9 "not tested".
3. Create `../../runs/<YYYYMMDD-HHMMSS>-explore-environment/` and copy `assets/run.md` into it as `run.md`. Fill `success_criteria`.
4. If an earlier `../../runs/*-explore-environment/run.md` has rows "not tested", ask the human whether the arm, cameras and table are unchanged. If they are, do only those rows. Set an earlier `outcome: null` to `aborted`.
5. Call `get_robot_state`. Fill "Table clear" and "Cameras" in `run.md`.
6. If the gripper may be holding something, ask the human to take it, or for permission to lower it onto the table and open the jaws.
7. If `ee.z` is below 20 cm, call `move_up` with 20 − 100·`ee.z`, rounded. If it falls short, or the gripper is more than 10 cm in x or y from x 27, y 0, ask the human before the next step.
8. Call `move_position("HOME")`, note the pose and jaw opening, then call `move_up` to z 20. This is the **centre pose**. To return to it later, retreat as described above; correct any error above 1 cm with relative moves.
9. Work through the rows in order, returning to the centre pose after each axis, direction and row. Mark each row in `run.md` when it ends, then do step 10.

| Row | How |
|---|---|
| 1 | Record the HOME pose and jaw opening from step 8. |
| 2 | +5 then -5 along x, y and z. Record which way the gripper goes in each camera image. |
| 3 | +1, -1, +5, -5 along each axis, then +10, -10 along x and y. Record achieved minus requested, and drift. |
| 4 | +5 then -5 along x, three times. Record the spread of the returned pose. |
| 5 | `open_gripper` 0, 50, 100. Record what the wrist camera shows at each, then `open_gripper(25)`. |
| 6 | `rotate_gripper` 45, -90, 45, then 90, -180, 90. Record the direction in the wrist image and any shift of the pose. |
| 7 | Probe +x, -x, +y, -y in 2 cm increments. Then probe the four corners, alternating x and y; a corner ends at the first stop. |
| 8 | Move down to z 8 in 2 cm increments, then as row 7. Retreat across before going up. |
| 9 | Probe +z in 2 cm increments. From the centre pose, go down in 2 cm increments to z 6, then 1 cm increments to z 2. |

10. Add the row's findings to `../../constraints/soft.md` in the entry format at the top of that file, with the run folder name as source. Record only what the pose or the cameras showed. Give numbers and their conditions: "x reaches 33 cm at y 0, z 20", not "the far side is limited". For each stop, give the last good pose and the cause: workspace box warning, not reached, drift, or too close. Mark moves that caused a jump or contact as `avoid`.
11. Return to the centre pose, call `move_position("HOME")`, and run `python3 ../run-and-log/scripts/record.py <run-folder> final side_left=<image> side_right=<image> wrist=<image>`.
12. Fill `outcome` (`success` if all criteria are met, `partial` if some are, `failure` if none are), `end_result` and `failure_mode` in `run.md`.
13. Report to the human what was measured, what was not tested and anything surprising. Commit the run and `constraints/soft.md`. If a task was waiting, continue with it.

## Error handling

- If the exploration stops early, do not move further. Set `outcome: aborted` with the reason in `failure_mode`, tell the human where the arm is, and keep the run: `constraints/soft.md` cites it.
- If an object moved, stop and ask the human to reset the scene. Then repeat steps 5 to 8 and resume at the interrupted row.
- If the pose and the cameras disagree, stop and tell the human.
- If the same request gives different results, record both and lower the confidence.
- If an argument is rejected, nothing moved: correct the argument and record both calls.
- If the server stops answering, tell the human and close the run as `aborted`.
