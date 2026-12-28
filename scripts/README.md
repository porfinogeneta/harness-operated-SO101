# scripts/

Human-written control and perception tooling. **Read-only for the harness.** Harness-written helpers go in `learned/` or in a skill's `scripts/` (see `learn/write-script.md`).

`build_skill_index.py` rebuilds the skill map in `skills/index/SKILL.md` from skill frontmatter; its tests are `python3 -B -m unittest discover -s scripts -p 'test_*.py'`. It was added at the human's request.

This file is the reference for the robot MCP server. If it disagrees with the server's live tool list, the live list wins.

## MCP server: `so101-sim`

A **simulated** SO-101 (MuJoCo). The server code lives outside this repo, in `~/Documents/robotics/llm2lerobot/main.py`, and uses the simulation package in `~/Documents/robotics/simulation/`.

Start it (conda env `lerobot`), then register it with the harness:

```
cd ~/Documents/robotics/llm2lerobot
python main.py                      # [--host 127.0.0.1] [--port 8765]

claude mcp add --transport http so101-sim http://127.0.0.1:8765/mcp     # Claude Code example
```

Live view for humans only: http://127.0.0.1:8765/view (the harness must not rely on it).

The scene is a white table, the arm and one red 4 cm cube that starts at a random spot in front of the arm. There are no socks or bins. The cube is re-placed only when the server is restarted.

## Coordinates

Robot base frame, origin at the centre of the base on the table. x = forward, y = left, z = up (table surface z = 0). Tool arguments are in **centimetres**; the returned pose is in **metres**.

## Tools

| Tool | Argument | What it does |
|---|---|---|
| `get_robot_state()` | none | Look only, never moves |
| `move_forward(x)` | cm, -30 to 30 | Relative; + is away from the base |
| `move_sideways(y)` | cm, -30 to 30 | Relative; + is left |
| `move_up(z)` | cm, -30 to 30 | Relative; + is up |
| `open_gripper(percentage)` | integer 0 to 100 | Absolute jaw opening; 0 = closed, 100 = open. This is also how you close the gripper |
| `rotate_gripper(degrees)` | -180 to 180 | Relative wrist roll; wrist range about -157 to +163 degrees |
| `move_position(position)` | `"HOME"` only | Moves to the start pose (about x 0.27, y 0, z 0.09) and sets the jaws to about 25 |

There is no tool to tilt the gripper, rotate the base directly, set grip force, move to an absolute position, or reset the scene. To reach a position, compute the relative move from the current pose.

## Replies

Every tool returns:
1. a JSON result (not for `get_robot_state`): `status` is `ok` or `completed_with_warnings`, plus `warnings` when there are any. `open_gripper` adds `gripper_opening`; `rotate_gripper` adds `wrist_roll_degrees` and `rotated_degrees`
2. the gripper pose as JSON: `ee.x`, `ee.y`, `ee.z` (m), `ee.wx`, `ee.wy`, `ee.wz` (axis-angle, rad), `ee.gripper_pos` (0 to 100). `ee` is the point between the fingertips
3. one labelled image per camera

An argument outside its range is an error and nothing moves. A target outside the workspace is **not** an error: it is clipped and reported in `warnings` (see `constraints/hard.md`).

## Cameras

| Name | View |
|---|---|
| `side_left` | Fixed, above the table on the robot's left (+y). Base right of centre, arm reaches toward image left |
| `side_right` | Fixed, above the table on the robot's right (-y). Base left of centre, arm reaches toward image right |
| `wrist` | On the gripper, looking along the fingers. Jaw tips at the bottom of the image |

All are 640x480.

## Behaviour to plan around

Seen in the simulator on 2026-12-27. Each is from one or a few trials, so re-check before relying on the numbers.

- A large move near the table can end far from the target. `move_forward(30)` from x 0.27 at z 0.01 ended at x 0.24, and y shifted by 4 cm. Move in small steps and read the returned pose.
- `move_sideways(10)` moved about 9 cm.
- At the table floor the arm can sit just under z = 0.01, and a horizontal move then warns that `ee.z` was clipped.
- `move_position("HOME")` dropped a held cube, because it also sets the jaws.
- A lifted cube was once reported with `ee.gripper_pos` 1.5 and `status: ok`. Do not treat the opening value or a warning as proof of a grasp or a miss: lift, then check the cameras.

## Not available yet

- **Grid overlay and cell-to-coordinate mapping.** Work from the raw images and the returned pose.
- **A tool that saves frames.** The robot server does not write images to disk. The harness keeps a file of each returned image in its tool-results folder; copy from there into the run's `frames/`.
