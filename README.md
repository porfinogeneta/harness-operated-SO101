# Harness-operated SO101

A task-agnostic scaffold that lets **any agent harness** operate an SO101 robot arm, complete a task, and get better at it over time. The first task is sock sorting, but the pipeline is built to be task-independent.

The scaffold is plain files (markdown, scripts, logs) plus an MCP server for robot control. Any harness that can read files, run commands and call MCP tools can use it. No harness-specific API is needed.

## Idea

1. The harness reads `AGENTS.md`, a short map of the repo and the rules.
2. It checks `skills/` for a verified skill that fits the task. If none fits, it improvises from the robot primitives.
3. Every episode is logged to `runs/`, failures included.
4. After enough consistent successes the harness **proposes** a skill. A human approves it.
5. Skills are re-verified periodically with human feedback, so they don't rot.
6. The harness records what it learns about the environment as soft constraints.

Inspiration: Voyager-style skill libraries and Claude-style skills (frontmatter plus progressive disclosure), adapted to a physical robot.

## Repository layout

| Path | Purpose | Written by |
|---|---|---|
| `AGENTS.md` | Index and global rules for the harness | human |
| `skills/<name>/SKILL.md` | Verified, reusable procedures built from primitives | harness proposes, human approves |
| `skills/_template/` | Skill file format | human |
| `skills/_proposed/` | Draft skills awaiting approval | harness |
| `skills/recovery/` | Skills for recovering from known failure modes | harness proposes, human approves |
| `learn/` | Procedures for *how to learn* | human |
| `constraints/hard.md` | Safety limits, enforced in MCP server code. Read-only for the harness | human |
| `constraints/soft.md` | Environment guidelines and observations, with provenance | both |
| `scripts/` | Human-written control and perception tooling. Read-only for the harness | human |
| `scripts/learned/` | Helper scripts the harness wrote because a task needed them | harness |
| `runs/` | One folder per episode: actions, poses, frames, outcome, feedback | harness |
| `images/<skill-name>/` | Reference frames for skills, loaded on demand | harness |

## Design decisions

### Skills
- A skill is a reusable sub-task ("pick a flat sock"), not a whole episode and not a single primitive. The hierarchy is primitives (code) → skills → tasks.
- A skill is **proposed, not written directly**. After **N = 3** consistent successes of the same kind of sub-task, the harness drafts it into `skills/_proposed/` and cites the supporting run IDs. A human promotes it into `skills/`.
- Three identical-condition successes are weak evidence. Prefer varied starting conditions (different cell, sock orientation, lighting), and say so in the proposal if they were not varied.
- Frontmatter holds `status`, `success_rate`, `supporting_runs`, `primitives`, preconditions, postconditions, parameters and recovery links.
- **`last_verified` is mandatory.** It is set when a skill is proposed; after that only `learn/reverify-skill.md` updates it.
- Postconditions must be checkable from camera frames. That enables automatic verification, so humans are needed for bootstrapping and re-verification instead of for every run.

### Failures and recovery
- Failures are logged with the same care as successes and never deleted.
- Each failed run gets a short `failure_mode` label. When the same label appears in 2+ runs, or a failure was followed by a recovery that worked, the harness proposes a **recovery skill** (`learn/write-recovery-skill.md`). Parent skills link to their recovery skills.

### Run logs
- `runs/<timestamp>-<task>/` holds `run.md` (task, skill used, outcome, verification, human feedback, failure mode), `steps.jsonl` (one line per primitive call, with poses before and after) and `frames/`.
- Skills are distilled from runs. Runs stay as the raw record, so a bad skill can be debugged and re-distilled.

### Images and perception
- Robot state is more than joint positions. It is also what is happening in the scene.
- There are **three cameras** (`side_left`, `side_right`, `wrist`). Every tool reply includes all three images.
- Saving frames to disk is not possible yet, so the `frames/` and `images/` parts of this design wait for that.
- Planned, not built: a **virtual grid** overlay with labelled cells and the robot base marked, to help the harness see where things are and where the robot is.
- For the grid to work as grounding, cell labels should map to workspace coordinates the primitives can use. With cameras that assume a table plane, height is not observed. How height is handled should be documented per camera.
- Skills reference images by path under `images/<skill-name>/` and load them on demand. Images are expensive in context and are used as success/failure examples, not as the control signal.

### Constraints
- **Hard constraints** (joint limits, workspace bounds, speed, gripper force, forbidden regions) belong in the MCP server code. `constraints/hard.md` documents which are enforced today and which are not. The harness cannot edit them. If the server rejects or clips a command and that blocks the task, the harness stops and tells the human.
- **Soft constraints** are guidelines and observations the harness learns (`learn/understand-environment.md`). Each entry has provenance: source (run ID or human), date and confidence. Human entries override harness entries. Contradicted entries are marked superseded, not silently deleted.

### Scripts
- Human-written scripts in `scripts/` (robot control, capture, grid) are read-only for the harness.
- The harness may write helper scripts into `scripts/learned/`, but only when necessary (`learn/write-script.md`). They must not send motion commands directly, since motion goes through the MCP primitives so hard limits always apply. They are tested against logged data before live use, and a human decides whether to keep them.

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
- Media under `runs/` and `images/` (`jpg`, `jpeg`, `png`, `webp`, `mp4`) is stored with Git LFS, configured in `.gitattributes`.
- Text files (`run.md`, `steps.jsonl`, `SKILL.md`) stay in regular git so they diff and review normally.
- After cloning, run `git lfs install` once so frames are fetched and tracked correctly.

## Known risks

- A single success can be luck, especially on a low-cost arm with backlash and no force sensing. That is the reason for N = 3 and varied conditions.
- Models are imprecise at pixel-level spatial reasoning. Without a calibrated mapping from grid cells to workspace coordinates, skills are blind joint trajectories.
- Safety in prose can be ignored, which is why hard limits are enforced in code.
- Self-modifying files need to be revertable, so everything is in git.
- Building the meta-learning layer before concrete primitives and one hand-made skill risks guessing the wrong abstractions.

## Suggested order of work

1. Frame saving, grid overlay and calibration (human). Control tools and camera images exist in simulation.
2. Review `constraints/hard.md` and add the missing limits before using real hardware.
3. Run logging.
4. Hand-run one skill (pick a sock) to learn what a skill needs to contain, then adjust `skills/_template/`.
5. Let the harness propose skills and recovery skills from runs.
6. Evaluate: run the same task with two or three different harnesses and compare success rates. This tests whether the scaffold carries the intelligence or the harness does.

## Status

Scaffold plus a simulated robot server. No episodes logged, no skills, nothing run on hardware. Open items:

- [x] MCP tool list documented in `scripts/README.md`
- [x] Simulation limits documented in `constraints/hard.md`
- [ ] Save camera frames from the server so runs and skills can keep images
- [ ] Grid overlay and calibration
- [ ] Add socks and bins to the simulation
- [ ] Hand-run a first skill and revise the skill template
