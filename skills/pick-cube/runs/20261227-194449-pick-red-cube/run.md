---
task: pick up the red cube
skill_used: pick-cube
outcome: success
verification: auto
auto_check: "cube off the table in side_left and side_right, shadow detached, jaws stopped at 11.3, still held on a second look"
human_feedback: null
failure_mode: null
---

Start: HOME-like pose, jaws empty, cube near the centre line (about x 0.245, y 0.024, yaw 27 deg), a region no earlier run covered.
Level jaws could not be fully square to this cube; settled on 7.6 deg off the face with 9 deg tilt. Held on the first close.
First fit from the start pose was about 1 cm short in x (rms 9 px); the fit from above was better (5 px).
Frames are numbered by locate_cube.py call (01-03) and final check (04). Arm left holding the cube at z 0.12.
