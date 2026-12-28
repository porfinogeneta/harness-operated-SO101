# Hard constraints (read-only for the harness)

These limits are **enforced in the code** of the MCP server and simulator. This file only documents them so the harness can plan within them. If the server rejects a command or clips a target, do not try to work around it; if the limit blocks the task, stop and tell the human.

These values are for the **simulated** arm. They have not been reviewed for real hardware.

Paths are relative to `~/Documents/robotics/`.

| Limit | Value | Enforced in |
|---|---|---|
| Workspace box (point between fingertips) | x 0.05 to 0.40 m, y -0.35 to 0.35 m, z 0.01 to 0.35 m. Targets are clipped and reported in `warnings` | `llm2lerobot/utils.py`: `EE_BOUNDS_MIN/MAX`, `move_arm` (the `move_*` tools only) |
| Jump between two consecutive commands of one move | more than 10 cm raises an error; straight-line moves step about 1 cm, so it should not trigger | `llm2lerobot/utils.py`: `max_ee_step_m` in `move_arm` |
| Move size per call | -30 to 30 cm; larger is rejected | `llm2lerobot/main.py`: tool argument validation |
| Gripper opening | 0 to 100; other values rejected | `llm2lerobot/main.py` |
| Wrist rotation per call | -180 to 180 degrees; larger is rejected | `llm2lerobot/main.py` |
| Joint limits | pan ±110, shoulder lift ±100, elbow ±97, wrist flex ±95, wrist roll -157 to +163 degrees; targets are clipped | `simulation/lerobot_robot_so101_sim/so101_sim.py`: `send_action` |
| Speed of straight-line moves | commanded at most 1 cm per axis per frame at 30 fps | `llm2lerobot/utils.py`: `MOVEMENT_STEP`, `FPS` |

## Not enforced

- No gripper force cap is set by the server (only the simulation model's actuator torque limit, 3.35 Nm per joint).
- No forbidden regions and no collision checking. The workspace box covers only the point between the fingertips, not the rest of the arm.
