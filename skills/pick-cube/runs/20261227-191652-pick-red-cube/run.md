---
task: pick up the red cube
skill_used: none (improvised)
outcome: success
verification: human
auto_check: "cube off the table in side_left and side_right, shadow detached, jaws stopped at 11 around it, still held on a second look"
human_feedback: "yes, you did great"
failure_mode: null
---

Intended a top grasp, locating the cube with camera models fitted from gripper poses and cube outlines. 61 robot calls, 6 closes; success on the last (attempt steps: 20, 27, 35, 43, 50, 59).
Misses: the jaws meet 0.6 cm toward the base and 1.1 cm right of the reported ee point, so the fixed jaw landed on the cube. Two misses briefly lifted the cube by an edge and it slid out.
Fix: measured the closing point from closed-tip pixels, rotated the wrist -40 deg to square the jaws with the cube faces, put the fixed jaw 2.2 cm from the cube centre.
Final grasp: ee (0.164, 0.219, 0.019) for a cube at (0.169, 0.199). Arm left holding the cube at z 0.12.
New script: scripts/learned/locate_cube.py (read-only on images, awaiting human review).
