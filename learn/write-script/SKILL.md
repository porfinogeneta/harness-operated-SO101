---
name: write-script
description: Writes and tests a small command-line helper script that reads camera frames or run logs and computes results. Use when the human asks for a helper script, or a run or skill needs a fragile or repeated multi-step computation. Don't use for scripts that move the arm, for one-off arithmetic, or for creating or updating a skill.
---

# write-script — writing a helper script

Paths starting with `../` or `assets/` are relative to this folder. A script computes only: it does not move
the arm, connect to the robot server or import robot or simulator code.

## Steps
1. If the human did not ask for a script and the computation is neither fragile nor repeated, do it directly
   and stop.
2. Look for a script that fits in `../../scripts/`, `../../scripts/learned/`, `../../skills/*/scripts/`
   and `../*/scripts/`. If one fits, run it by its path and stop. If one in `../../scripts/learned/` or
   `../../skills/*/scripts/` nearly fits, edit that file: skip steps 3 and 4. Leave any other near fit
   unchanged and continue.
3. If exactly one existing skill in `../../skills/` will use the script, create it in that skill's `scripts/`. Otherwise (none
   or several) create it in `../../scripts/learned/`.
4. Copy `assets/script.py` to `<snake_case_name>.py` there and fill it in. Write Bash or Node only to call
   a tool that needs it, with the same header and error behaviour.
5. Before running the script, work out the expected output for one input by hand, and the tolerance if the
   output is not exact. Use data from `../../runs/` or `../../skills/*/runs/`; if none fits, make up an
   input with a known answer. Run it with `python3 <script path> <arguments>`; the test passes only if the output matches. Record the input (or its run
   path), the expected output, the tolerance and the date in the docstring. After editing a script, repeat
   its recorded tests too. Once it passes, run it on the real input the task needs and use that output.
6. If the script is in a skill's `scripts/`, name it in the step of that skill's `SKILL.md` that runs it.
   If that skill is in `../../skills/`, also set `human_approved: false` and run
   `python3 ../../scripts/build_skill_index.py`. Continue with step 7.
7. Tell the human what the script does and where it is. If it was written during a run, mention it in
   that run's `run.md`.
8. If `write-skill` called this skill, return to it; its procedure commits. Otherwise commit the script and
   any `SKILL.md` or `AGENTS.md` changed for it, naming each path (`git add <paths>`, then
   `git commit -- <paths>`). If one of these files had other uncommitted changes, ask the human first.

## Error handling
- If the test fails, fix the script and repeat step 5. Do not use it until it passes.
- If the task seems to need motion from the script, make it print each move as a tool name and a value in
  cm, and send the moves through the MCP tools. See `../../scripts/README.md` for units.
- If a human-written script in `../../scripts/` is wrong, leave it unchanged and tell the human.
