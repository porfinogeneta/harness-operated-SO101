# Skills as knowledge

## Intent
Skills make the agent's life easier: it finds them, reuses them and fixes them. Today it rarely opens them,
their names and descriptions don't help, and the statuses and thresholds mean nothing is ever usable.

## Goals and non-goals
- Goals: one success creates a skill; later runs improve it; a human can verify the result afterwards;
  skills follow mgechev/skills-best-practices.
- Non-goals: forcing the agent (no hooks, no server changes); testing a draft with a fresh agent;
  changing `constraints/hard.md` or the robot server.

## Approaches
1. **Knowledge and clear rules (chosen).** Simple, works with any agent. The agent can ignore them.
2. Enforcement in the robot server. Reliable, but changes `llm2lerobot`. Rejected by the human.
3. Claude Code hooks. Claude Code only. Rejected.

## Behaviour
1. Before the first move the agent asks the human for success criteria and writes them into `run.md`.
2. At the end it checks the criteria and records the end result (final frames of all cameras) in the run.
3. Success, and no skill covers it: create a skill with `human_approved: false`. It is usable at once.
4. A skill covers it: update that skill, on success or failure. No duplicates.
5. Any change to a skill resets `human_approved` to `false`. Only the human sets `true`.
6. Failure with no skill: the run is only logged.
7. Partial and aborted runs are discarded.
8. A matching skill whose criteria differ from the human's: ask the human how to proceed.
9. A skill may run several other skills.

Removed: `status`, `success_rate`, `last_verified`, `verified_by`, N=3, `skills/_proposed/`,
`learn/reverify-skill.md`, `learn/propose-skill.md`.

## Skill format
```
skills/<name>/
  SKILL.md        under 500 lines
  scripts/        small single-purpose CLIs with clear error messages
  references/     facts and constraints, read on demand
  assets/         success and failure images
  runs/           exception to the guide: the evidence stays with the skill
```
- Frontmatter: `name`, `description`, `human_approved`.
- Names and descriptions follow mgechev/skills-best-practices as written, with no rules of our own:
  - `name`: 1-64 characters; lowercase letters, numbers and single hyphens, none at the start or end;
    matches the folder.
  - `description`: at most 1,024 characters; third person (no I, me, my, we, our, you, your); states the
    capability, then positive triggers ("Use when ...") and negative triggers ("Don't use for ...").
    Example: "Creates and builds React components using Tailwind CSS. Use when the user wants to update
    component styles or UI logic. Don't use it for Vue, Svelte, or vanilla CSS projects."
- Body: numbered steps with explicit branches, then "Error handling". The end result and criteria it
  was proven on are linked by run ID.
- Rules live in `learn/create-skill.md`; `skills/_template/` shows the shape.

## Discovery (my call)
The generated skill map (name, description, approved, path) moves into `AGENTS.md`, which agents load on
their own, so no skill has to be looked for. `skills/index/` is removed; the primitives are the MCP tool list.

`scripts/build_skill_index.py` writes that map and warns about a skill that breaks the format rules. It
warns only and blocks nothing.

## Runs
A run starts in `runs/` and moves into the skill it creates or updates. A run using several skills stays
in `runs/`.

## Cleanup, on `main`
- Delete: `skills/pick-cube/`, `skills/_proposed/` (the sort draft is untracked, so this is permanent;
  the human confirmed), all runs, `scripts/learned/topdown.py` and `triangulate.py`.
- Empty the entries in `constraints/soft.md`, including its "Settings" block. Keep `constraints/hard.md`.
- Update `AGENTS.md`, `README.md`, `learn/`, `runs/README.md`, `scripts/README.md`, the template, tests.

## Checks
- Index script tests pass; running it twice gives the same result.
- No remaining mention of removed fields, folders or files outside `docs/`.
