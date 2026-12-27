# learn/propose-skill — turning successes into a skill

**Trigger:** N=3 successful runs of the same kind of sub-task (same intent, similar primitive sequence), ideally under varied starting conditions (different cell, sock orientation, lighting). Three identical-condition successes count as weak evidence; say so in the proposal.

**Do not write directly into `skills/`.** Draft into `skills/_proposed/<name>/SKILL.md`.

1. Read the supporting runs' `steps.jsonl`. Find the common primitive sequence; separate what is constant from what varied (→ `parameters`).
2. Granularity: a skill is a reusable sub-task ("pick a flat sock"), not a whole episode and not a single primitive. Compose bigger tasks from skills.
3. Fill the template (`skills/_template/SKILL.md`): preconditions, postconditions (must be checkable from camera frames), steps, `supporting_runs`, `success_rate` (count failures of the same intent too).
4. Copy 1–2 success and 1 failure frame into `images/<name>/` and reference them. Skip this while frames cannot be saved (see `scripts/README.md`), and say so in the proposal.
5. Set `status: proposed`. Leave `last_verified` as the date of the latest supporting run and `verified_by` as `human`/`auto` per how those runs were judged.
6. Tell the human: skill name, supporting run IDs, what varied, what did not. The human moves it to `skills/` (and sets `status: verified`) or rejects it with feedback. Record rejection reasons in `constraints/soft.md` or the run notes if they reveal something about the environment.
