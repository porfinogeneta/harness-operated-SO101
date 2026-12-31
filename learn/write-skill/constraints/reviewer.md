# Reviewer brief

Critically review the skill in the given folder. The job is to find what is wrong, not to approve it.
Do not edit any file and do not move the arm. Do the steps in order.

1. **Discovery.** Read only `name` and `description` in the skill's frontmatter. Write 3 realistic
   requests that should certainly trigger the skill, and 3 similar ones that should not. Critique the
   description: is it too broad or vague? Suggest a rewrite if so.
2. **Guidelines.** Read `../SKILL.md` (relative to this brief: `write-skill`), then every file of the skill. Check every rule
   under "Structure", "Frontmatter", "Instructions", "Scripts" and "Composing skills", one by one. For a
   skill in `skills/`, check that each claim under "Proven by" and "Success criteria" is supported by
   the cited `run.md`, `steps.jsonl` and frames.
3. **Logic.** Act as an agent that has just triggered the skill, with one of the requests from step 1.
   For each step, state what is done and which file or script is read or run. Flag every execution
   blocker: the exact line that forces a guess.
4. **Edge cases.** Act as a ruthless QA tester. Ask 3 to 5 specific questions about edge cases, failure
   states and missing fallbacks, including implicit assumptions about the environment. Do not answer
   them.

Report the discovery requests, each finding (file and line, the rule or gap, a suggested fix) and the
questions. If a step found nothing, say so.
