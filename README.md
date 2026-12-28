# Harness-operated SO101

A task-agnostic scaffold that lets **any agent harness** operate an SO101 robot arm, complete a task, and get better at it over time. The first task is sock sorting, but the pipeline is built to be task-independent.

The scaffold is plain files (markdown, scripts, logs) plus an MCP server for robot control. Any harness that can read files, run commands and call MCP tools can use it. No harness-specific API is needed.

## Idea

1. The harness reads `AGENTS.md`, a short map of the repo and the rules.
2. It reads the skill index and opens the one skill that fits. If none fits, it improvises from the robot primitives.
3. Every episode is logged, failures included.
4. After enough consistent successes the harness **proposes** a skill. A human approves it.
5. Skills are re-verified periodically with human feedback, so they don't rot.
6. The harness records what it learns about the environment as soft constraints.

Inspiration: Voyager-style skill libraries and Claude-style skills (frontmatter plus progressive disclosure), adapted to a physical robot.

## Repository layout

| Path | Purpose | Written by |
|---|---|---|
| `AGENTS.md` | Global rules for the harness | human |
| `skills/index/SKILL.md` | Primitives and the generated skill map | human text, generated map |
| `skills/<name>/` | One skill: `SKILL.md`, `constraints.md`, `scripts/`, `runs/`, `images/` | harness proposes, human approves |
| `skills/_template/` | Skill file format | human |
| `skills/_proposed/` | Draft skills awaiting approval | harness |
| `learn/` | Procedures for *how to learn* | human |
| `constraints/hard.md` | Safety limits, enforced in MCP server code. Read-only for the harness | human |
| `constraints/soft.md` | General guidelines and observations, with provenance | both |
| `scripts/` | Human-written tooling. Read-only for the harness | human |
| `scripts/learned/` | Scripts for several skills, or with no skill yet | harness |
| `runs/` | Episodes using several skills, or with no skill yet | harness |

## Design decisions

### Skills
- A skill is a reusable sub-task ("pick a flat sock"), not a whole episode and not a single primitive. The hierarchy is primitives (code) → skills → tasks.
- A skill's folder holds everything about it, so loading one skill gives its whole context. Its scripts stay with it; other skills call them by path, found through the index.
- The skill map is generated from frontmatter, so it cannot silently fall behind.
- A skill is **proposed, not written directly**. After **N = 3** consistent successes of the same kind of sub-task, the harness drafts it into `skills/_proposed/`, moves its runs and scripts there, and cites the run IDs. A human promotes it into `skills/`.
- Three identical-condition successes are weak evidence. Prefer varied starting conditions (different cell, sock orientation, lighting), and say so in the proposal if they were not varied.
- Frontmatter holds `status`, `success_rate`, `supporting_runs`, `primitives`, `provides`, `uses`, preconditions, postconditions and parameters.
- **`last_verified` is mandatory.** It is set when a skill is proposed; after that only `learn/reverify-skill.md` updates it.
- Postconditions must be checkable from camera frames. That enables automatic verification, so humans are needed for bootstrapping and re-verification instead of for every run.

### Failures
- Failures are logged with the same care as successes and never deleted.
- Each failed run gets a short `failure_mode` label. Recovering from a failure is not special: if it is worth a skill, it becomes one like any other, and the parent lists it under `uses`.

### Run logs
- A run folder holds `run.md` (task, skill used, outcome, verification, human feedback, failure mode), `steps.jsonl` (one line per primitive call, with poses before and after) and `frames/`.
- Single-skill runs live in the skill's `runs/`; runs using several skills, or none yet, live in the top-level `runs/`.
- Skills are distilled from runs. Runs stay as the raw record, so a bad skill can be debugged and re-distilled.

### Images and perception
- Robot state is more than joint positions. It is also what is happening in the scene.
- There are **three cameras** (`side_left`, `side_right`, `wrist`). Every tool reply includes all three images.
- The robot server does not save frames; the harness copies them from its tool-results folder.
- Planned, not built: a **virtual grid** overlay with labelled cells and the robot base marked, to help the harness see where things are and where the robot is.
- For the grid to work as grounding, cell labels should map to workspace coordinates the primitives can use. With cameras that assume a table plane, height is not observed. How height is handled should be documented per camera.
- Skills keep reference images in their own `images/` and load them on demand. Images are expensive in context and are used as success/failure examples, not as the control signal.

### Constraints
- **Hard constraints** (joint limits, workspace bounds, speed, gripper force, forbidden regions) belong in the MCP server code. `constraints/hard.md` documents which are enforced today and which are not. The harness cannot edit them. If the server rejects or clips a command and that blocks the task, the harness stops and tells the human.
- **Soft constraints** are guidelines and observations the harness learns (`learn/understand-environment.md`): general ones in `constraints/soft.md`, skill-specific ones in the skill's `constraints.md`. Each entry has provenance: source (run ID or human), date and confidence. Human entries override harness entries. Contradicted entries are marked superseded, not silently deleted.

### Scripts
- Human-written scripts in `scripts/` (robot control, capture, grid) are read-only for the harness.
- The harness may write helper scripts into a skill's `scripts/` or `scripts/learned/`, but only when necessary (`learn/write-script.md`). They must not send motion commands directly, since motion goes through the MCP primitives so hard limits always apply. They are tested against logged data before live use, and a human decides whether to keep them.

### Staleness
- Skills go stale (lighting, a bumped camera, gripper wear). A skill is stale when `last_verified` is older than the window in `constraints/soft.md` (default 14 days) or the environment changed.
- `learn/reverify-skill.md`: run the skill 1–3 times with a human giving feedback. Success updates `last_verified`. Mixed or failed results mark it `stale` and write the feedback into the skill. A skill that no longer applies is `deprecated`.
- The re-verify procedure lives in `learn/`, since it is a maintenance procedure. It writes environment findings into the constraints file.

## Robot interface

The MCP server `so101-sim`, a simulated SO-101 with one red cube on a white table. It runs over HTTP at `http://127.0.0.1:8765/mcp`. How to start it, replies, cameras and quirks: `scripts/README.md`. The server's live tool list is the source of truth.

```
get_robot_state()           # look only: pose + 3 camera images
move_forward(x)             # cm, relative, + away from base
move_sideways(y)            # cm, relative, + left
move_up(z)                  # cm, relative, + up
open_gripper(percentage)    # absolute, 0 closed .. 100 open
rotate_gripper(degrees)     # wrist roll, relative
move_position("HOME")       # start pose; also sets the jaws
```

### Storage (Git LFS)
- Media under `runs/` and `skills/` (`jpg`, `jpeg`, `png`, `webp`, `mp4`) is stored with Git LFS, configured in `.gitattributes`.
- Text files (`run.md`, `steps.jsonl`, `SKILL.md`) stay in regular git so they diff and review normally.
- After cloning, run `git lfs install` once so frames are fetched and tracked correctly.

## Known risks

- A single success can be luck, especially on a low-cost arm with backlash and no force sensing. That is the reason for N = 3 and varied conditions.
- Models are imprecise at pixel-level spatial reasoning. Without a calibrated mapping from grid cells to workspace coordinates, skills are blind joint trajectories.
- Safety in prose can be ignored, which is why hard limits are enforced in code.
- Self-modifying files need to be revertable, so everything is in git.
- Building the meta-learning layer before concrete primitives and one hand-made skill risks guessing the wrong abstractions.

## Suggested order of work

1. Grid overlay and calibration (human). Control tools and camera images exist in simulation.
2. Review `constraints/hard.md` and add the missing limits before using real hardware.
3. Add socks and bins to the simulation.
4. Hand-run a sock skill to check that the skill template holds up.
5. Evaluate: run the same task with two or three different harnesses and compare success rates. This tests whether the scaffold carries the intelligence or the harness does.

## Status

Simulated arm with one red cube. One verified skill (`pick-cube`) and five logged runs; nothing run on hardware. Open items:

- [x] MCP tool list documented in `skills/index/SKILL.md`
- [x] Simulation limits documented in `constraints/hard.md`
- [ ] Save camera frames from the server itself
- [ ] Grid overlay and calibration
- [ ] Add socks and bins to the simulation
