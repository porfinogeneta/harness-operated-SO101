---
task: <what the human asked for>
success_criteria:                 # whole task, approved by the human before the first move
  - <criterion checkable in the camera frames>
skills_used: []                   # skill names, including ones created in this run
outcome: null                     # success | partial | failure | aborted; null while running
end_result: []                    # frames/final-<camera> files, for the human to verify
human_feedback: null              # free text, verbatim, if given
failure_mode: null                # short label if not success
---

Approval: <the human's words, and any later change to the split or criteria they approved>

| # | Subtask (object, target) | Skill (existing or new) | Criteria | Outcome | Last step |
|---|---|---|---|---|---|
| 1 | <pick up the red cube nearest the base> | <skill name> | <checkable> | <success, failure or blank> | <step number in steps.jsonl> |

<3 to 10 lines: what was intended, what happened, what was surprising.>
