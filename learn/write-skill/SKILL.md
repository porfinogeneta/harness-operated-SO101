---
name: write-skill
description: Creates and updates skills in skills/ or learn/ following skills best practices. Use when a run has succeeded, a run has failed on a task a skill covers, or a skill is wrong or incomplete. Don't use for partial or aborted runs, or for a single helper script.
---

# write-skill — creating and updating skills

A skill is knowledge that makes the next task easier: a reusable sub-task ("pick up a small object"),
not a whole episode and not a single primitive. Follow every rule below. The rules are those of
[skills-best-practices](https://github.com/mgechev/skills-best-practices) plus this repository's own.

## When
| Run | A skill covers it | No skill covers it |
|---|---|---|
| Success | update the skill | create a skill |
| Failure | update the skill (error handling) | only log the run |

For a partial or aborted run, keep the run folder and change no skill. One success is enough; success
means the criteria the human gave before the run. Never make a second skill for something an existing
one covers. A skill is usable at once.

## Structure
```
<name>/
  SKILL.md      required: metadata and core instructions, under 500 lines
  scripts/      executable code designed as tiny CLIs
  constraints/  soft constraints and other supplementary context: schemas, cheatsheets, domain logic
  assets/       templates and static files used in output
  runs/         run recordings (run.md, steps.jsonl, frames/), so a human can verify the skill
```

- `SKILL.md` is for navigation and high-level procedures.
- Every skill in `skills/` has all four folders. `scripts/` and `assets/` may stay empty.
  `constraints/soft.md` holds the skill's soft constraints. A skill in `learn/` has only the
  folders it needs.
- Link constraint files directly from `SKILL.md`. Keep files exactly one level deep
  (`constraints/x.md`, not `constraints/a/b/x.md`); `runs/` is the exception.
- Never create `README.md`, `CHANGELOG.md`, `INSTALLATION_GUIDE.md` or other documentation files.
- Never bundle library code. Point to existing tools or add tiny single-purpose scripts.

## Frontmatter
`name` and `description` are all an agent sees before choosing a skill.

- `name`: 1-64 characters; only lowercase letters, numbers and hyphens; no consecutive, leading or
  trailing hyphens; exactly the folder name.
- `description`: one line, at most 1,024 characters, third person. State the capability, then positive
  triggers ("Use when ..."), then negative triggers ("Don't use for ...").
  - Bad: "React skills."
  - Good: "Creates and builds React components using Tailwind CSS. Use when the user wants to update
    component styles or UI logic. Don't use it for Vue, Svelte, or vanilla CSS projects."
- `human_approved` (skills in `skills/` only): write only `false`, and reset it on every change. Only
  the human sets `true`.

## Instructions
- Write for agents, not humans.
- Number the steps in strict chronological order. Map every decision ("If X, run Y. Otherwise skip to
  step 3.").
- Write in the third-person imperative ("Extract the text"), never "I will" or "You should".
- Use one term per concept, the most specific one native to the domain.
- Show the shape of an output as a template in `assets/` and say to copy it, instead of describing it.
- Say exactly when to read each file ("See `constraints/x.md` for ...").
- Use relative paths with forward slashes.
- Delete any instruction the agent already follows reliably without it.
- End with an "Error handling" section.

## Scripts
- Give a fragile or repetitive operation, where variation is a bug, a tested Python, Bash or Node script
  in `scripts/`, so no agent rewrites the logic on each run.
- Print descriptive, human-readable errors to stderr that say how to correct the problem without the
  human.

## Composing skills
A skill may include other skills conditionally or be made of subskills. In the step that needs one,
write "Run the skill in `../<name>/SKILL.md`"; do not copy its steps.

## Procedure
1. Read the run's `run.md` and `steps.jsonl`.
2. For a new skill, run `cp -R skills/_template skills/<name>`. Otherwise edit the existing one.
3. Write `SKILL.md` by the rules above. Cite a successful run under "Proven by"; put what a failed run
   taught under "Error handling" with its run ID. Delete what the run showed to be wrong.
4. Move the run into `skills/<name>/runs/` and cite it as `runs/<run-folder>/`. A run that used or
   created several skills stays in `runs/`; cite it as `../../runs/<run-folder>/`.
5. Write what the run showed about this task into `constraints/soft.md`, in the entry format of
   `../understand-environment/SKILL.md`.
6. Move scripts written for this skill from `scripts/learned/` into `scripts/`, and name each in the
   step that runs it. To write one, run the skill in `../write-script/SKILL.md`.
7. Copy success and failure frames worth reusing into `assets/`.
8. Run `python3 scripts/build_skill_index.py` and fix its warnings.
9. Spawn a subagent to review the skill critically, for every new or changed skill. Give it the brief
   in `constraints/reviewer.md` and the skill folder path, and none of the conversation, so it judges
   only what is written.
10. Fix each finding, or tell the human why it is wrong. Answer each edge-case question in the skill,
    under "Error handling". Move dense rules and large templates into `constraints/` or `assets/`.
11. After fixes, run the script again and repeat step 9 once with a new subagent.
12. Tell the human what changed and where the end result is, so they can verify it. After setting
    `human_approved: true`, the human reruns the script so the skill list shows it.
13. Commit the skill and the run.

## Error handling
- If the harness cannot spawn subagents, apply `constraints/reviewer.md` directly and tell the human
  that the review was not independent.
- If findings remain after the second review, list them to the human.
- If the script warns about a missing folder, create it with an empty `.gitkeep` so git keeps it.
- If a step cannot be written without guessing, leave the guess out and say what is unknown in
  `constraints/soft.md`.
