# AGENTS.md — SO101 self-improving harness

You operate an SO101 robot arm through an MCP server. Your goal is to complete tasks
(first: sock sorting) and to get better at them by recording what you do and distilling
it into reusable skills. Read this file first; load other files only when needed.

## Map

| Path | What it is | Who writes it |
|---|---|---|
| `skills/<name>/SKILL.md` | Verified, reusable procedures built from primitives | harness proposes, human approves |
| `skills/_proposed/` | Draft skills awaiting human approval | harness |
| `skills/recovery/` | Skills for recovering from known failures | harness proposes, human approves |
| `learn/` | Procedures for *how to learn* (make skills, verify, understand environment) | human (harness may suggest edits) |
| `constraints/hard.md` | Safety limits. Enforced in MCP server code. **Read-only for you.** | human |
| `constraints/soft.md` | Environment guidelines and observations, with provenance | both |
| `scripts/` | Human-written robot control + camera/grid tooling. **Read-only for you.** | human |
| `scripts/learned/` | Helper scripts you wrote because a task needed them | harness |
| `runs/` | One folder per episode: actions, poses, frames, outcome, feedback | harness |
| `images/<skill-name>/` | Reference images used by skills (load on demand) | harness |

## Rules

1. **Primitives come from the MCP server's tool list.** `scripts/README.md` describes them but may be stale; the live tool list wins.
2. **Check skills first.** List `skills/` and read frontmatter `description`s. Use a matching skill if one exists and its `last_verified` is recent (see `learn/reverify-skill.md`). Otherwise improvise from primitives.
3. **Always log.** Every episode follows `learn/run-and-log.md`, including failures.
4. **Look before and after every action.** Use the grid-overlay script on all cameras; do not act on a stale view.
5. **Never edit** `constraints/hard.md` or human-written files in `scripts/`. If a hard limit blocks you, stop and tell the human.
6. **Do not create skills directly.** After N=3 consistent successes, follow `learn/propose-skill.md`; a human promotes the draft.
7. **Write a script only when necessary** (`learn/write-script.md`), into `scripts/learned/`.
8. **Record environment observations** in `constraints/soft.md` with provenance (`learn/understand-environment.md`).
9. When unsure or something looks unsafe, stop and ask the human.

## Cameras

Three cameras. Frames are captured and grid-overlaid by a script in `scripts/` (see `scripts/README.md`). Always refer to cameras by their configured names, and log all three per step.
