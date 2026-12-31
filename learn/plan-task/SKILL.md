---
name: plan-task
description: Splits a compound robot task into subtasks, gets the human's approval, then reuses or learns a skill for each and runs them as one recorded run. Use when the human asks for a result that needs several skills or one skill repeated over several objects, such as sorting by colour, tidying objects into places or building a stack from several objects. Don't use for one action on one object, such as a single pick or push, for looking only, for direct one-off commands, or for exploring the setup.
---

# plan-task — running a compound task

This skill replaces `run-and-log` for a compound task; do not also run `run-and-log` from its start. Paths starting with `../` or `assets/` are relative to this folder. A **subtask** is one use of one skill on one object. **Notes** are the entries in a skill's `constraints/soft.md`.

## Always
- Do not move the arm before the human approves the split. Only `explore-environment` (step 1), with its own permission, comes earlier.
- Do not edit an existing `SKILL.md`. Change it only if the human asks for that change. A skill created in this run may be edited until it is committed in step 14.
- Where a note contradicts a step of its `SKILL.md`, follow the note.

## Plan
1. If a `../../runs/*/run.md` of this task has a subtask table and `outcome: null`, ask the human whether to continue it. If so, look at the scene, confirm the remaining split and resume at the first row that is blank or `failure`, in step 7. Otherwise do steps 1 and 2 of `../run-and-log/SKILL.md`. If `../../constraints/soft.md` has no reach measurements, run the skill in `../explore-environment/SKILL.md` first, then ask the human to restore the scene.
2. Call `get_robot_state`. List the objects and target places the request involves, and check which existing skills were meant for objects of that shape. If the request names something no camera shows (such as a box), say so in step 4 and ask what to use instead.
3. Read the `SKILL.md` and notes of every skill under "Skills" in `../../AGENTS.md` that fits the request or a part of it. If a sequence skill already lists the sequence for this request, start the split from it. If a fitting skill has success criteria that differ from the request, say so in step 4.
4. Propose to the human, and ask for approval:
   - the subtasks in order, each with its skill (existing, or new with a proposed name) and success criteria checkable in the camera frames; identical subtasks may share one line naming every object;
   - the success criteria of the whole task.
5. Wait. If the human changes anything, show the changed split and ask again. A change approved during the run stays in the same run, unlike in `run-and-log`: add it to `run.md` before the affected subtask starts.

## Run
6. Create `../../runs/<YYYYMMDD-HHMMSS>-<task-slug>/`. Copy `assets/run.md` into it as `run.md`, with one row per subtask and object.
7. Call `get_robot_state` and record it as in step 9 of `../run-and-log/SKILL.md`. The script is `../run-and-log/scripts/record.py` and the keys are in `../run-and-log/assets/steps.jsonl`.
8. Take the next subtask. Carry it out with its skill, or improvise if the skill is new. For every tool call, follow steps 7 to 10 of `../run-and-log/SKILL.md`.
9. Checkpoint: check the subtask's criteria in the latest camera images and fill its row. Check that earlier subtasks still hold; if one was undone, mark its row `failure`, propose a subtask that redoes it and wait for approval. Then follow the first case that applies:

| Case | Do |
|---|---|
| A server failure or hard limit prevented the result | Change no skill. Go to step 11 with `outcome: aborted`. |
| A safety problem or human interruption prevented the result | Change no skill. Pause. |
| The existing skill was never meant for this object (a cube grasp on a sphere) and the criteria are not met | Add the attempt to that skill's notes. Propose a new skill for the subtask and wait for approval. |
| New skill, criteria met | Run `../write-skill/SKILL.md` as a checkpoint: create the skill now, so later subtasks use it. |
| New skill, criteria not met | Create nothing. Pause. |
| Existing skill worked as written | Change nothing, unless the subtask showed something new: then add a note. |
| Existing skill broke, and a changed approach met the criteria | Add a note: what broke, the fix and when it applies. Use the fix for later subtasks. |
| Existing skill broke, and no fix worked | Add a note: what was tried and what happened. Pause. |

To **pause**: stop moving, leave `outcome: null`, tell the human what happened and what the gripper holds, and ask whether to retry, change the split or end. A retry or changed split continues in the same run after approval. If the human ends the run or cannot be reached, go to step 11 with `outcome: aborted`.

A skill **broke** when following it did not give the result a step or its criteria expect. A server failure, hard limit or human interruption is not a break.

A note goes in `<skill folder>/constraints/soft.md`, in the entry format at the top of `../../constraints/soft.md`, with the run folder and subtask number as source. A note alone leaves `human_approved` unchanged.

10. If subtasks remain, return to step 8.

## Finish
11. If a sequence skill was used and it broke, or the run showed something new about it, add a note to it.
12. Do steps 12 to 15 of `../run-and-log/SKILL.md`, judging the whole-task criteria against the final frames. A subtask that was undone and not redone counts as not met. If the server does not answer, skip the `final` capture, judge from the frames of the last step and leave `end_result: []`.
13. If `outcome` is `success` and no skill lists this sequence yet, run `../write-skill/SKILL.md` to create a sequence skill.
14. Finish steps 9 to 13 of `../write-skill/SKILL.md` for every skill created at a checkpoint. Then commit the run folder, every annotated skill and `../../constraints/soft.md` if it changed, also when nothing was created.
15. Report which skills were reused, created and annotated, where each note is and which subtasks are left.

## Error handling
- If an object moved, was knocked over or is missing, look again. If the split still fits, continue with the new positions. Otherwise propose a new one and wait for approval before moving.
- If a requested object is out of view or out of reach, ask the human to place it, or propose a split without it.
- If the run stops early (server failure, hard limit, or the human ends it), do steps 11, 12, 14 and 15 with `outcome: aborted`. A safety problem or interruption pauses first. Keep the skills and notes from completed subtasks.
- If the proposed name of a new skill is taken, pick another and tell the human.
- If the human rejects the split, change it or stop. Create no run folder.
- For server, hard limit, safety and camera problems, follow "Error handling" in `../run-and-log/SKILL.md`.
