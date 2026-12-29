# learn/create-skill — creating and updating skills

A skill is knowledge that makes the next task easier: a reusable sub-task ("pick up a small object"),
not a whole episode and not a single primitive.

## When
| Run | A skill covers it | No skill covers it |
|---|---|---|
| Success | update the skill | create a skill |
| Failure | update the skill (error handling) | only log the run |

Partial and aborted runs are discarded: delete the run folder and change no skill.

One success is enough; success means the criteria the human gave before the run. Never make a second
skill for something an existing one covers. A skill is usable at once.

`human_approved` says whether a human has verified the end result. Write only `false`, and reset it to
`false` on every change to the skill. Only the human sets `true`.

## Using other skills
A skill may run one or several other skills. Name each in the step that needs it, as
"Run the skill in `../<name>/SKILL.md`", and do not copy its steps.

## Format
Follow [skills-best-practices](https://github.com/mgechev/skills-best-practices). Start from
`skills/_template/SKILL.md`.

```
skills/<name>/
  SKILL.md        under 500 lines
  scripts/        small single-purpose CLIs with clear error messages
  references/     facts and constraints, read on demand
  assets/         success and failure images
  runs/           the evidence, so a human can verify it
```

- Frontmatter: `name`, `description`, `human_approved`.
- `name`: 1-64 characters; lowercase letters, numbers and single hyphens, none at the start or end;
  matches the folder.
- `description`: one line, at most 1,024 characters, third person (no I, me, my, we, our, you, your).
  State the capability, then "Use when ...", then "Don't use for ...".
  - Bad: "React skills."
  - Good: "Creates and builds React components using Tailwind CSS. Use when the user wants to update
    component styles or UI logic. Don't use it for Vue, Svelte, or vanilla CSS projects."
- Body: numbered steps in the third-person imperative, explicit branches, one term per concept, then
  "Error handling". Link a file at the step that needs it ("See `references/x.md` for ...").
- Paths are relative, with forward slashes, one level deep (`runs/` and other skills are the exceptions).

## Procedure
1. Read the run's `run.md` and `steps.jsonl`.
2. Write or edit `skills/<name>/SKILL.md`. Cite a successful run under "Proven by"; put what a failed
   run taught under "Error handling" with its run ID. Delete what the run showed to be wrong; the
   commit in step 8 keeps the history.
3. Move the run into `skills/<name>/runs/` and cite it as `runs/<run-folder>/`. A run that used or
   created several skills stays in `runs/`; cite it as `../../runs/<run-folder>/`.
   Move scripts written for this skill from `scripts/learned/` into its `scripts/`, and name each in
   the step that runs it.
4. Copy success and failure frames worth reusing into `assets/`.
5. Put observations that only matter to this skill in `references/`.
6. Run `python3 scripts/build_skill_index.py` and fix its warnings.
7. Tell the human what changed and where the end result is, so they can verify it. After setting
   `human_approved: true`, the human reruns the script so the skill list shows it.
8. Commit the skill and the run.
