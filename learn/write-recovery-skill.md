# learn/write-recovery-skill — learning from failures

**Trigger:** the same `failure_mode` label appears in 2+ runs, or a failure was followed by a successful recovery you can describe.

1. Collect the runs (`grep failure_mode runs/*/run.md`). Identify the visual symptom (what the frames show at the point of failure) and the likely cause.
2. Write the recovery as a skill in `skills/_proposed/recovery-<name>/` using the normal template. Preconditions = the failure symptom; postconditions = the state from which the parent skill can be retried.
3. Save a failure frame and a recovered frame under `images/recovery-<name>/`. While frames cannot be saved, describe both in the skill's "Notes" instead.
4. Add the recovery to the parent skill's `recovery:` list and "Known failure modes" (in the proposal; the human applies it).
5. Same promotion rule as `learn/propose-skill.md`: a human approves; it then lives in `skills/recovery/`.
6. If no recovery works, record the failure mode in `constraints/soft.md` as "avoid" guidance and tell the human.
