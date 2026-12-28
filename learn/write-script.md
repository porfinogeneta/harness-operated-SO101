# learn/write-script — when and how to write a helper script

Write a script **only if** the same multi-step computation or data handling is needed repeatedly and cannot be done with primitives plus reasoning (e.g. computing the relative moves to a target position, summarising poses across logged runs).

1. Check the skill map (what each skill `provides`), `scripts/` and `scripts/learned/` first; reuse if something fits. Call another skill's script by its path; do not copy it.
2. Put it in the skill's `scripts/<name>.py`, or in `scripts/learned/<name>.py` if it serves several skills or no skill yet, with a docstring: purpose, inputs, outputs, an example call.
3. A learned script must **not** send motion commands directly. It may read frames/logs and compute; motion goes through the MCP primitives so hard limits always apply.
4. Test it on at least one logged run's frames/data before using it live. Record the test in the docstring.
5. In a skill folder, add a `provides` line (`scripts/<name>.py — what it gives`) and run `python3 scripts/build_skill_index.py`.
6. Mention new scripts in the run's `run.md` and tell the human. The human decides whether to keep or promote them.
7. Never modify human-written files in `scripts/` (outside `learned/`).
