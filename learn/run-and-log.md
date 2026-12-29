# learn/run-and-log — how to run an episode

1. Check the skill list in `AGENTS.md`. Open each skill that fits, approved or not. Read `constraints/soft.md`.
2. Ask the human for the success criteria. Do not move the arm before they answer.
3. Create `runs/<YYYYMMDD-HHMMSS>-<task-slug>/` and write the criteria into `run.md` (`runs/README.md`).
4. Call `get_robot_state` and note what the three cameras show.
5. Per action: call the tool → check the returned status, pose and images → append a line to `steps.jsonl`
   → compare to expectation. If the result differs, stop and reconsider before continuing.
6. Copy the images that matter from the harness's tool-results folder into `frames/`.
7. At the end, save the final frame of all three cameras, check each criterion against them and fill
   `run.md`. Failures are logged with the same care as successes.
8. Create or update a skill: `learn/create-skill.md`.
