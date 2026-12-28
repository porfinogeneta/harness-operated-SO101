---
name: pick-cube
description: Pick up the red 4 cm cube from the sim table with a top grasp, locating it from the camera frames
status: stale                      # the cube is no longer in the sim (2026-12-28)
last_verified: 2026-12-27
verified_by: human                  # all 3 successes confirmed by human
success_rate: 3/4
supporting_runs:
  - 20261227-191652-pick-red-cube   # success (human)
  - 20261227-193635-pick-red-cube   # success (human)
  - 20261227-193758-pick-red-cube   # success (human)
provides:
  - scripts/locate_cube.py — cube x, y, yaw and grasp point from the three camera frames and the gripper pose
  - Top grasp of the 4 cm cube, squaring the jaws to its faces and keeping them level
primitives: [get_robot_state, move_forward, move_sideways, move_up, rotate_gripper, open_gripper]
preconditions:
  - Cube on the table, mostly unhidden in the camera views
  - Gripper empty, at z >= 0.11 m
postconditions:
  - Cube off the table in side_left and side_right (shadow detached)
  - Jaws stopped between about 10 and 13.5 and the cube is still held on a second get_robot_state
parameters:
  - cube_position and yaw: from scripts/locate_cube.py
---

# Pick up the red cube

Paths are relative to this folder. Read `constraints.md` first.

## Steps
1. `get_robot_state`. Confirm in the images that the jaws are empty (the gripper reading alone does not show this).
2. `open_gripper` 70.
3. Run `scripts/locate_cube.py --pose <ee pose> side_left.jpg side_right.jpg wrist.jpg`.
4. `rotate_gripper` to bring the jaw axis within ~7 deg of a cube face normal while keeping it within ~10 deg of level (first column of the pose rotation matrix). Positive degrees increased the axis yaw in run 193758.
5. Move above the grasp point, then run the script again from the new view.
6. Target = script's grasp point plus 0.8 cm along the gripper's horizontal pointing direction (third column of the rotation matrix). Correct x, y at height.
7. `move_up` down to ee z 0.015-0.019 in two or three steps, checking images; the fixed jaw must pass outside the cube face.
8. `open_gripper` 0. Expect a warning that the jaws stopped between about 10 and 13.5.
9. `move_up` +10, then `get_robot_state` again and check the postconditions.

## Reference images
- `images/success-held-side_left.jpg`, `success-held-wrist.jpg`: good grasp after lift
- `images/fail-cube-slipped.jpg`: shallow grasp (stopped at 9.3), cube slipped out

## Known failure modes
- Jaws close to ~0: cube missed or jaw axis tilted. Lift, re-locate, fix roll.
- Jaws stop near 9 and the cube slips: grasp too shallow. Go deeper along the pointing direction.

## Notes
- 2026-12-28: the sim object changed from the cube to a sock, so this skill cannot be run or re-verified. `scripts/locate_cube.py` only fits a 4 cm cube. The grasp facts may still help with other objects.
- Weak evidence on variety: all runs in one sim on one day, cube always front-left (y about 0.17-0.22); the right side is untested.
- 3/4 counts run 20261227-191150 (failure, before locate_cube.py existed).
- The 0.8 cm offset comes from runs 193635 and 193758 only.
