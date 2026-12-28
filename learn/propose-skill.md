# learn/propose-skill — turning successes into a skill

**Trigger:** N=3 successful runs of the same kind of sub-task (same intent, similar primitive sequence), found in the top-level `runs/`, ideally under varied starting conditions (different cell, sock orientation, lighting). Three identical-condition successes count as weak evidence; say so in the proposal.

**Do not write directly into `skills/<name>/`.** Draft into `skills/_proposed/<name>/`. This covers every skill, including one that recovers from a failure.

1. Read the supporting runs' `steps.jsonl`. Find the common primitive sequence; separate what is constant from what varied (→ `parameters`).
2. Granularity: a skill is a reusable sub-task ("pick a flat sock"), not a whole episode and not a single primitive. Compose bigger tasks from skills.
3. Fill the template (`skills/_template/SKILL.md`): preconditions, postconditions (must be checkable from camera frames), steps, `supporting_runs`, `success_rate` (count failures of the same intent too).
4. Move that skill's runs from `runs/` to `skills/_proposed/<name>/runs/`, and its scripts from `scripts/learned/` to `skills/_proposed/<name>/scripts/`. Runs and scripts that serve several skills stay at the top level.
5. Move constraints that matter only to this skill from `constraints/soft.md` to the draft's `constraints.md`.
6. Copy 1–2 success and 1 failure frame into the draft's `images/` and reference them.
7. List what the skill offers others under `provides`, and the skills it calls under `uses`.
8. Set `status: proposed`. Leave `last_verified` as the date of the latest supporting run and `verified_by` as `human`/`auto` per how those runs were judged.
9. Run `python3 scripts/build_skill_index.py`.
10. Tell the human: skill name, supporting run IDs, what varied, what did not.

**Human approves:** they move the folder to `skills/<name>/` and set `status: verified`. **Human rejects:** move the draft's runs and scripts back to the top level and every entry in its `constraints.md` back to `constraints/soft.md` (provenance intact), then delete the draft, and record the reason in `constraints/soft.md` or the run notes if it says something about the environment. Rebuild the index either way.
