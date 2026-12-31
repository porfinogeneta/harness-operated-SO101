---
name: write-skill
description: Creates and updates skills in skills/ or learn/ following skills best practices. Use when a run has succeeded, a run has failed on a task a skill covers, a plan-task checkpoint calls for it, or a skill is wrong or incomplete. Don't use for other partial or aborted runs, or for a single helper script.
---

# write-skill — creating and updating skills

A skill is knowledge that makes the next task easier: a reusable sub-task ("pick up a small object"),
not a whole episode and not a single primitive. Follow every rule below. The rules are those of
[skills-best-practices](https://github.com/mgechev/skills-best-practices) plus this repository's own.

Run commands from this folder. Paths in commands, paths starting with `../` and
`constraints/reviewer.md` are relative to it. `<skill>/` is the folder of the skill being written: `../../skills/<name>/`, or
`../<name>/` for a skill in `learn/`.

## When
| Run | A skill covers it | No skill covers it |
|---|---|---|
| Success | add a note, if the run showed something new | create a skill |
| Failure | add a note | only log the run |

An existing `SKILL.md` is not edited: what broke, what fixed it and what was new go in that skill's
`constraints/soft.md` (a **note**). Edit an existing `SKILL.md` only when the human asks for that change.
A skill created in the current run is not yet existing: it may be edited until step 13 commits it.

For a partial or aborted run, keep the run folder and change no skill, except at a checkpoint. A
**checkpoint** is a finished subtask inside a `../plan-task/SKILL.md` run: create or annotate the skill
at once (or note a sequence skill when the run ends early), even though the run is unfinished, and keep what it taught however the run ends. At a
checkpoint, do steps 1 to 8 and leave steps 9 to 13 until the run has ended.

One success is enough; success
means the criteria the human gave before the run, or approved before the subtask started. Never make a second skill for something an existing
one covers. A skill is usable at once.

## Sequence skills
A sequence skill records which skills a compound task used and in what order. It is a skill in `skills/`
whose steps only say "Run the skill in `../<name>/SKILL.md`" with the object and target, under
whole-task success criteria. It copies no step of those skills and records no single episode's moves.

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
  the human sets `true`. Adding a note leaves it unchanged.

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
write "Run the skill in `<relative path>/SKILL.md`", relative to the including skill's folder
(`../<name>/` from a sibling, `../../learn/<name>/` from `skills/`); do not copy its steps.

## Procedure
If no run led to the change (the human asked for it, or a skill was found to be wrong), skip steps 1, 4,
5 and 7, and change only what the human asked for or an observation showed.

1. Read the run's `run.md` and `steps.jsonl`.
2. For a new skill, run `cp -R ../../skills/_template ../../skills/<name>`. For an existing skill, skip
   step 3 and cite nothing new in its `SKILL.md`. If the human asked for a change to it, do step 3 for
   that change only.
3. Write `<skill>/SKILL.md` by the rules above. Cite the successful run under "Proven by"; at a
   checkpoint, cite the run folder, subtask number and step range that met the criteria.
4. Move the run from `../../runs/` into `<skill>/runs/` and cite it as `runs/<run-folder>/`. A run that
   used or created several skills, or is a `plan-task` run, stays in `../../runs/`; cite it as
   `../../runs/<run-folder>/`.
5. Write what the run showed about this task into `<skill>/constraints/soft.md`, in the entry format at the top of
   `../../constraints/soft.md`, with the run folder as source.
6. Move scripts written for this skill from `../../scripts/learned/` into `<skill>/scripts/`, and name each in the
   step that runs it (for an existing skill, name it in a note instead). To write one, run the skill in `../write-script/SKILL.md`.
7. Copy success and failure frames worth reusing into `<skill>/assets/`.
8. Run `python3 ../../scripts/build_skill_index.py` and fix its warnings.
9. If only notes were added to an existing skill, skip to step 12. Otherwise spawn a subagent to review
   the skill critically. Give it the brief in
   `constraints/reviewer.md` and the folder of `<skill>/`, both as absolute paths, and none of the
   conversation, so it judges only what is written.
10. Fix each finding, or tell the human why it is wrong. Answer each edge-case question in the skill,
    under "Error handling". Move dense rules and large templates into `constraints/` or `assets/`.
11. After fixes, run the script again and repeat step 9 once with a new subagent.
12. Tell the human what changed and where the end result is, so they can verify it. After setting
    `human_approved: true`, the human reruns the script so the skill list shows it.
13. Commit the skill, the run, `AGENTS.md` and any other file this procedure changed. Name each path
    (`git add <paths>`, then `git commit -- <paths>`), so unrelated changes stay out.

## Error handling
- If the harness cannot spawn subagents, apply `constraints/reviewer.md` directly and tell the human
  that the review was not independent.
- If findings remain after the second review, list them to the human.
- If the script warns about a missing folder, create it with an empty `.gitkeep` so git keeps it.
- If a step cannot be written without guessing, leave the guess out and say what is unknown in
  `<skill>/constraints/soft.md`.
