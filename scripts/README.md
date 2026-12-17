# scripts/

Human-written control and perception tooling. **Read-only for the harness.** Harness-written helpers go in `learned/` (see `learn/write-script.md`).

## Robot primitives (MCP server) — PROVISIONAL

The MCP server's live tool list is the source of truth. Expected shape (will change):

```
get_pose()                  # reach, height, base_angle, pitch, roll, grip — same units as commands
rotate_base(degrees)        # absolute
move(forward=, up=)         # cm, signed, relative, preserves pitch
tilt_gripper(degrees)       # absolute, world-referenced
roll_gripper(degrees)       # absolute
open_gripper() / close_gripper(force=)
go_home()
```

## Perception (to be written by human)

Three cameras. Needed, with names/CLI to be documented here once they exist:
- capture frames from all cameras
- overlay the virtual grid, with labelled cells, the robot base marked, and each cell mapped to workspace coordinates (so a cell label can be turned into primitive arguments)
- per-camera calibration notes (what plane the grid assumes, how height is handled)

## TODO for human
- [ ] finalize primitive list, then update this file
- [ ] document the grid/capture script's interface
- [ ] fill in `constraints/hard.md` with real limits and where each is enforced
