---
task: pick up the red cube
skill_used: none (improvised, scripts/learned/locate_cube.py)
outcome: success
verification: human
auto_check: "cube off the table in side_left and side_right, shadow detached, jaws stopped at 13.3, still held on a second look"
human_feedback: "lgtm"
failure_mode: null
---

Start: arm at the previous run's end pose with empty jaws; whole cube visible in all three cameras.
Located from frames, rolled the wrist 9 deg (jaw axis 57 vs cube yaw 62, tilt 9 deg), moved above the script's grasp point plus 0.8 cm along the pointing direction, descended to z 0.015.
Held on the first close (12 robot calls). Arm left holding the cube at z 0.12.
