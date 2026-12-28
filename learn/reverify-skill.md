# learn/reverify-skill — keeping skills honest

Skills go stale (lighting, camera bumps, gripper wear). `last_verified` is mandatory in every skill.

**Trigger:** the human asks, or a skill's `last_verified` is older than the staleness window in `constraints/soft.md` (default: 14 days), or the environment changed.

1. Pick the skill. Set up a safe, representative scenario (ask the human to place the objects).
2. Run it following `learn/run-and-log.md`, 1–3 times.
3. Ask the human for feedback after each run. Record verbatim.
4. Update the skill:
   - All runs OK → set `last_verified` to today, `verified_by: human`, append runs to `supporting_runs`, update `success_rate`. The runs go in the skill's `runs/`.
   - Mixed or failed → set `status: stale`, write the human's feedback into the skill's "Notes" and "Known failure modes", and propose the fix. Do not bump `last_verified`.
   - Human says it no longer applies → `status: deprecated`.
5. If the cause was an environment change (e.g. new lighting, moved bin), record it in `constraints/soft.md` and note which other skills it may affect.
6. Run `python3 scripts/build_skill_index.py`.

Harness rule: do not rely on a skill with `status: stale` or an expired `last_verified` without re-verifying first or telling the human.
