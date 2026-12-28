---
task: pick up the red cube
skill_used: none (improvised)
outcome: failure
verification: auto
auto_check: "cube still on the table in side_left, side_right and wrist"
human_feedback: null
failure_mode: depth-misjudged-near-inner-reach-limit
---

Intended a top grasp. At start side cameras showed the cube left of and near the base; wrist did not see it. Position was estimated with ad hoc camera models fitted from gripper poses.
Jaws closed empty twice (1.0 and 0): first short of the cube, then about 4.5 cm off although it looked centred in the wrist view. Contact also moved the cube twice (about 9 cm, then about 4 cm).
Last attempt: descent blocked at z 0.034 (probably a jaw on the cube), then moving back was blocked near the arm's inner reach. After rotating the wrist 90 degrees the wrist model disagreed by 8 cm, so the run was stopped. Arm left at z 0.097, jaws open.
