# learn/run-and-log — how to run an episode

1. Read `skills/index/SKILL.md` and `constraints/soft.md`. Pick a skill (read its `SKILL.md` and `constraints.md`) or decide to improvise.
2. Create the run folder `<YYYYMMDD-HHMMSS>-<task-slug>/` where `runs/README.md` says it goes.
3. Call `get_robot_state`. State, in `run.md`, what the three cameras show and which preconditions hold.
4. Per action: call the tool → check the returned status, pose and images → append a line to `steps.jsonl` → compare to expectation. If the result differs from expectation, stop and reconsider before continuing.
5. Copy the camera images that matter from the harness's tool-results folder into `frames/`.
6. At the end, check postconditions. Auto-verify from the camera images if the skill defines them.
7. Ask the human for feedback unless the skill is verified and this is routine; record it verbatim.
8. Fill `run.md` frontmatter (`outcome`, `failure_mode`, ...). Failures are logged with the same care as successes.
9. Afterward, check the trigger condition in `learn/propose-skill.md`.
