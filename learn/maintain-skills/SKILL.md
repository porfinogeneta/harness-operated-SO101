---
name: maintain-skills
description: Tidies all task skills by moving general constraints to the global file, removing bloat and merging duplicate scripts, then lists skills awaiting approval. Use when the human asks to tidy, audit or clean up skills. Don't use for creating or updating a skill from a run, or for writing a single helper script.
---

# maintain-skills — tidying the task skills

Paths starting with `../` are relative to this folder; run commands from it. A **task skill** is a folder in
`../../skills/` other than `_template`. A **note** is an entry in a task skill's `constraints/soft.md`. The
pass does not move the arm and does not edit run records.

## Steps
1. If any `../../runs/*/run.md` or `../../skills/*/runs/*/run.md` has `outcome: null`, tell the human which
   run is unfinished, change nothing and stop.
2. Run `git status` and keep the output. If there is no task skill, report that there is nothing to check
   and stop. Steps 3 to 6 do not delete, move or remove text from a file that is untracked or has
   uncommitted changes; keep it for step 8.
3. Compare the scripts in all `../../skills/*/scripts/` and `../../scripts/learned/`. For scripts that do
   the same thing: if each has a recorded test (a `Tested:` line) and they behave the same, merge them into
   one script in `../../scripts/learned/`. Copy every `Tested:` line into it, adapted to its arguments, and
   run them all. Delete the originals and update every call to them, path and arguments, outside run
   records. Otherwise keep them and note why for step 8.
4. Compare every note with the entries in `../../constraints/soft.md` and the notes of other skills. Leave
   contradicting entries where they are and keep them for step 8. Then move each remaining note that could
   matter to more than one skill into `../../constraints/soft.md`, keeping its source, date and confidence;
   equal notes become one entry naming every source. Never move a note that corrects a step of its own
   `SKILL.md`: it stops overriding that step once it leaves the skill. Report it in step 8 instead.
5. Check each task skill against the rules in `../write-skill/SKILL.md` and fix what breaks them. Delete
   redundant text outside notes. Do not change what a script computes, and do not add a `Tested:` line. Move needed detail that bloats `SKILL.md` into the skill's `constraints/`
   or `assets/`, and say in the `SKILL.md` step when to read it.
6. If no task skill changed, skip to step 7. Otherwise set `human_approved: false` in every changed task
   skill, then run steps 8 to 11 of `../write-skill/SKILL.md`. In step 10, fix only what this pass changed
   or what breaks a rule, and answer an edge-case question only from existing text or a run. Keep the rest
   for step 8.
7. If this pass changed no file, skip to step 8: `git commit` without paths takes everything staged. If
   `AGENTS.md` had uncommitted changes in step 2 and the human does not agree to commit it, commit nothing,
   because the pre-commit hook rejects every commit. Otherwise commit what this pass changed, naming each
   path (`git add <paths>`, then `git commit -- <paths>`). If one of those files already had uncommitted
   changes in step 2, ask the human first. If the answer is no,
   leave that file uncommitted. Report every path left uncommitted.
8. Report to the human:
   - every task skill with `human_approved: false`, marking those this pass un-approved and why;
   - contradicting entries, quoted, with their files;
   - similar scripts left unmerged, and why;
   - notes that may be general but correct a step, and files or findings left alone;
   - suggested changes to `learn/`, `../../constraints/hard.md` or human-written files in
     `../../scripts/`, which the pass does not edit.

## Error handling
- If the merged script fails any original test, restore the originals and their references, delete the
  merged script and report it.
- If a finding cannot be fixed without guessing, leave it unchanged and report it.
