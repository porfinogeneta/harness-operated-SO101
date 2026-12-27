# learn/run-and-log — how to run an episode

1. Create `runs/<YYYYMMDD-HHMMSS>-<task-slug>/` (format: `runs/README.md`).
2. Read `constraints/soft.md`. Pick a matching skill or decide to improvise.
3. Call `get_robot_state`. State, in `run.md`, what the three cameras show and which preconditions hold.
4. Per action: call the tool → check the returned status, pose and images → append a line to `steps.jsonl` → compare to expectation. If the result differs from expectation, stop and reconsider before continuing.
5. At the end, check postconditions. Auto-verify from the camera images if the skill defines them.
6. Ask the human for feedback unless the skill is verified and this is routine; record it verbatim.
7. Fill `run.md` frontmatter (`outcome`, `failure_mode`, ...). Failures are logged with the same care as successes.
8. Afterward, check the trigger conditions in `learn/propose-skill.md` and `learn/write-recovery-skill.md`.
