# scripts/

Human-written control and perception tooling. **Read-only for the harness.** Harness-written helpers go in `learned/` or in a skill's `scripts/` (see `learn/write-script/SKILL.md`).

`build_skill_index.py` rebuilds the learn and task skill lists in `AGENTS.md` from skill frontmatter and warns about format breaks; its tests are `python3 -B -m unittest discover -s scripts -p 'test_*.py'`. It was added at the human's request.

`pre-commit` is the Git hook that runs it on every commit; the install command is at the top of the file.

This file describes the robot MCP server (setup, coordinates, replies, cameras). If it disagrees with the server's live tool list, the live list wins.

## MCP server: `so101-sim`

A **simulated** SO-101 (MuJoCo). The server code lives outside this repo, in `~/Documents/robotics/llm2lerobot/main.py`, and uses the simulation package in `~/Documents/robotics/simulation/`.

Start it (conda env `lerobot`), then register it with the harness:

```
cd ~/Documents/robotics/llm2lerobot
python main.py                      # [--host 127.0.0.1] [--port 8765]

claude mcp add --transport http so101-sim http://127.0.0.1:8765/mcp     # Claude Code example
```

Live view for humans only: http://127.0.0.1:8765/view (the harness must not rely on it).

Look at the cameras to see the scene. Lasting observations are recorded in `constraints/soft.md`.

The server runs the code as it was when started. **Restart it after changing the server or simulator code.** (Checked against the code of 2026-12-28.)

## Coordinates

Robot base frame, origin at the centre of the base on the table. x = forward, y = left, z = up (table surface z = 0). Tool arguments are in **centimetres**; the returned pose is in **metres**.

## Tools

The primitives and their arguments are in the server's live tool list.

## Replies

Every tool returns:
1. a JSON result (not for `get_robot_state`): `status` is `ok` or `completed_with_warnings`, plus `warnings` when there are any. `open_gripper` adds `gripper_opening`; `rotate_gripper` adds `wrist_roll_degrees` and `rotated_degrees`; `move_position` returns `status` only
   - movement tools wait up to 2 s after the last command for the joints to arrive (within 1.5 deg, jaws 2), then report `completed_with_warnings`
2. the gripper pose as JSON: `ee.x`, `ee.y`, `ee.z` (m), `ee.wx`, `ee.wy`, `ee.wz` (axis-angle, rad), `ee.gripper_pos` (0 to 100). `ee` is the point between the fingertips
3. one labelled image per camera

An argument outside its range is an error and nothing moves. A target outside the workspace is **not** an error: it is clipped and reported in `warnings` (see `constraints/hard.md`).

## Cameras

| Name | View |
|---|---|
| `side_left` | Fixed, above the table on the robot's left (+y). Base right of centre, arm reaches toward image left |
| `side_right` | Fixed, above the table on the robot's right (-y). Base left of centre, arm reaches toward image right |
| `wrist` | On the gripper, looking along the fingers. Jaw tips at the bottom of the image |

All are 640x480. In the wrist view the moving jaw leaves the image when the gripper is wide open.

## Not available yet

- **Grid overlay and cell-to-coordinate mapping.** Work from the raw images and the returned pose.
- **A tool that saves frames.** The robot server does not write images to disk. The harness keeps a file of each returned image in its tool-results folder; copy from there into the run's `frames/`.
