---
name: write-script
description: Writes and tests a small helper script for perception or computation. Use when the same multi-step computation is needed repeatedly. Don't use for sending motion commands or for one-off arithmetic.
---

# write-script — when and how to write a helper script

Write a script **only if** the same multi-step computation or data handling is needed repeatedly and cannot be done with primitives plus reasoning (e.g. computing the relative moves to a target position, summarising poses across logged runs).

1. Check the skills, `scripts/` and `scripts/learned/` first; reuse if something fits. Call another skill's script by its path; do not copy it.
2. Put it in the skill's `scripts/<name>.py`, or in `scripts/learned/<name>.py` if it serves several skills or no skill yet: a single-purpose command-line tool with a docstring (purpose, inputs, outputs, an example call). On bad input it prints to stderr what is wrong and what to do.
3. A learned script must **not** send motion commands directly. It may read frames/logs and compute; motion goes through the MCP primitives so hard limits always apply.
4. Test it on at least one logged run's frames/data before using it live. Record the test in the docstring.
5. In a skill folder, name the script in the `SKILL.md` step that runs it.
6. Mention new scripts in the run's `run.md` and tell the human. The human decides whether to keep or promote them.
7. Never modify human-written files in `scripts/` (outside `learned/`).
