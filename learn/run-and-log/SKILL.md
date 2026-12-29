---
name: run-and-log
description: Records a robot episode from success criteria to final camera frames. Use when a task asks the arm to move. Don't use for reading or editing files without moving the arm.
---

# run-and-log — how to run an episode

1. Check the skill list in `AGENTS.md`. Open each skill that fits, approved or not. Read `constraints/soft.md`.
2. Ask the human for the success criteria. Do not move the arm before they answer. If a skill fits the
   task but its criteria differ from the answer, say how they differ and ask the human how to proceed.
   The skill's description may not be specific enough to tell the two tasks apart.
3. Create `runs/<YYYYMMDD-HHMMSS>-<task-slug>/` and write the criteria into `run.md` (`runs/README.md`).
4. Call `get_robot_state` and note what the three cameras show.
5. Per action: call the tool → check the returned status, pose and images → append a line to `steps.jsonl`
   → compare to expectation. If the result differs, stop and reconsider before continuing.
6. Copy the images that matter from the harness's tool-results folder into `frames/`.
7. At the end, save the final frame of all three cameras, check each criterion against them and fill
   `run.md`. Failures are logged with the same care as successes. If the outcome is partial or aborted,
   delete the run folder and stop here.
8. Create or update a skill: `../write-skill/SKILL.md`.
