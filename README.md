# Harness-operated SO101

A task-agnostic scaffold that lets **any agent harness** operate an SO101 robot arm, complete a task, and get better at it over time. The pipeline is task-independent.

The scaffold is plain files (markdown, scripts, logs) plus an MCP server for robot control. Any harness that can read files, run commands and call MCP tools can use it. No harness-specific API is needed.

## Idea

1. The harness reads `AGENTS.md`: the rules and the frontmatter of every skill, `learn/` ones first.
2. It opens the skills that fit. If none fits, it improvises from the robot primitives.
3. Before moving, it asks the human for success criteria.
4. Every episode is logged, failures included; partial and aborted runs are discarded.
5. One success creates a skill. Later runs update and fix it.
6. A human verifies the recorded end result and marks the skill `human_approved`.

Skills are knowledge that makes the agent's work easier. Nothing forces the agent to follow them.

Inspiration: Voyager-style skill libraries and Claude-style skills (frontmatter plus progressive disclosure), adapted to a physical robot.

## Repository layout

| Path | Purpose | Written by |
|---|---|---|
| `AGENTS.md` | Rules and the generated skill lists | human text, generated lists |
| `skills/<name>/` | One skill: `SKILL.md`, `scripts/`, `references/`, `assets/`, `runs/` | harness; human approves |
| `skills/_template/` | Skill file format | human |
| `learn/<name>/` | Skills for *how to learn*; `write-skill` is the one for writing skills | human |
| `constraints/hard.md` | Safety limits, enforced in MCP server code. Read-only for the harness | human |
| `constraints/soft.md` | General guidelines and observations, with provenance | both |
| `scripts/` | Human-written tooling. Read-only for the harness | human |
| `scripts/learned/` | Scripts for several skills, or with no skill yet | harness |
| `runs/` | New runs, and runs using several skills | harness |

## Design decisions

### Skills
- A skill is a reusable sub-task and may run other skills. Its format follows [skills-best-practices](https://github.com/mgechev/skills-best-practices); the rules are written out in `learn/write-skill/SKILL.md`, with this repository's own.
- Every skill in `skills/` has `scripts/` (may be empty), `references/`, `assets/` and `runs/`. `references/constraints.md` holds its soft constraints.
- Frontmatter is `name`, `description` and `human_approved`. There are no statuses or success counts.
- Both skill lists are generated into `AGENTS.md`, so the agent sees every skill without looking for it. Only frontmatter is copied; rerun the script after changing one. `python3 scripts/build_skill_index.py` also warns about format breaks and blocks nothing.
- `human_approved` is `false` on creation and after every change. Only a human sets `true`.

### Runs and success
- The human states the success criteria before execution, so the agent cannot redefine success afterwards.
- A run records the criteria, each primitive call and the final camera frames, so a human can verify it.
- A skill keeps its runs, as the evidence behind it.

### Images and perception
- There are **three cameras** (`side_left`, `side_right`, `wrist`). Every tool reply includes all three images.
- The robot server does not save frames; the harness copies them from its tool-results folder.
- Planned, not built: a **virtual grid** overlay with labelled cells.

### Constraints
- **Hard constraints** belong in the MCP server code. `constraints/hard.md` documents which are enforced. If the server rejects or clips a command and that blocks the task, the harness stops and tells the human.
- **Soft constraints** are what the harness learns: general ones in `constraints/soft.md`, skill-specific ones in the skill's `references/`.

### Scripts
- Human-written scripts in `scripts/` are read-only for the harness.
- Harness-written scripts must not send motion commands; motion goes through the MCP primitives so hard limits always apply.

## Robot interface

The MCP server `so101-sim`, a simulated SO-101 on a white table. It runs over HTTP at `http://127.0.0.1:8765/mcp`. How to start it, replies, cameras and quirks: `scripts/README.md`. The server's live tool list is the source of truth.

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
- Also run `ln -s ../../scripts/pre-commit .git/hooks/pre-commit` once, so each commit rebuilds the skill
  lists in `AGENTS.md`. Do not set `core.hooksPath`: it would disable the Git LFS hooks.

## Known risks

- A single success can be luck, especially on a low-cost arm with backlash and no force sensing. Later runs and human approval are the check.
- Nothing forces the agent to follow the skill rules.
- Safety in prose can be ignored, which is why hard limits are enforced in code.
- Self-modifying files need to be revertable, so commit skills and runs.

## Status

Simulated arm; nothing run on hardware. Skills: the list in `AGENTS.md`. Open items:

- [x] Simulation limits documented in `constraints/hard.md`
- [ ] Save camera frames from the server itself
- [ ] Grid overlay and calibration
