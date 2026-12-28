# AGENTS.md — SO101 self-improving harness

You operate an SO101 robot arm through an MCP server. Your goal is to complete tasks
(first: sock sorting) and to get better at them by recording what you do and distilling
it into reusable skills. Read this file first; load other files only when needed.

**Current setup:** the arm is simulated (server `so101-sim`), and the only object is a red
4 cm cube. There are no socks or bins yet.

## Start here

Read `skills/index/SKILL.md`: the robot primitives and the map of all skills with what each provides. Then open only the skill you need.

## Map

| Path | What it is | Who writes it |
|---|---|---|
| `skills/index/` | Primitives and the generated skill map | human text, generated map |
| `skills/<name>/` | Everything about one skill: `SKILL.md`, `constraints.md`, `scripts/`, `runs/`, `images/` | harness proposes, human approves |
| `skills/_proposed/<name>/` | Drafts awaiting approval, same shape | harness |
| `runs/` | Episodes using several skills, or with no skill yet | harness |
| `scripts/learned/` | Scripts for several skills, or with no skill yet | harness |
| `scripts/` | Human-written tooling. **Read-only for you.** | human |
| `learn/` | Procedures for *how to learn* (make skills, verify, understand environment) | human (harness may suggest edits) |
| `constraints/hard.md` | Safety limits. Enforced in MCP server code. **Read-only for you.** | human |
| `constraints/soft.md` | General guidelines and observations, with provenance | both |

## Rules

1. **Primitives come from the MCP server's tool list.** The index describes them but may be stale; the live tool list wins.
2. **Check skills first.** Read the skill map in `skills/index/SKILL.md`. Run only `status: verified` skills; `proposed`, `stale` and `deprecated` ones need the human's say-so. Use a matching one if its `last_verified` is recent (see `learn/reverify-skill.md`). Otherwise improvise from primitives.
3. **Always log.** Every episode follows `learn/run-and-log.md`, including failures.
4. **Look before and after every action.** Call `get_robot_state` before the first move; every tool reply then includes the pose and all camera images. Check them; do not act on a stale view.
5. **Never edit** `constraints/hard.md` or human-written files in `scripts/`. If a hard limit blocks you, stop and tell the human.
6. **Do not create skills directly.** After N=3 consistent successes, follow `learn/propose-skill.md`; a human promotes the draft. The draft takes its runs and scripts with it.
7. **Write a script only when necessary** (`learn/write-script.md`), into the skill's `scripts/`, or `scripts/learned/` if it serves several skills or none yet.
8. **Record environment observations** with provenance (`learn/understand-environment.md`): general ones in `constraints/soft.md`, skill-specific ones in the skill's `constraints.md`.
9. When unsure or something looks unsafe, stop and ask the human.

## Cameras

Three cameras: `side_left`, `side_right`, `wrist`. Their images come back in every tool reply, and the harness saves them under its tool-results folder, so copy the ones that matter into the run's `frames/`. There is no grid overlay yet.
