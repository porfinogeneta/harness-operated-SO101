---
task: pick up the red cube
skill_used: none (improvised, scripts/learned/locate_cube.py)
outcome: success
verification: human
auto_check: "cube off the table in side_left and side_right, shadow detached, jaws stopped at 13.4, still held on a second look"
human_feedback: "yes, really nice"
failure_mode: null
---

Top grasp, locating the cube from camera frames. Start: cube seen by side_left, partly hidden in side_right, edge only in wrist. 39 robot calls, 4 closes.
Closes 1-2 were empty (jaw axis tilted about 19 deg). Close 3, with level jaws, gripped the near edge (9.3); the cube held through the lift but slipped out before the second look.
Close 4: 8 mm deeper along the gripper's horizontal pointing direction, ee (0.247, 0.170, 0.019), jaws stopped at 13.2 and held. Arm left holding the cube at z 0.12.
The deeper offset is manual; locate_cube.py does not include it.
