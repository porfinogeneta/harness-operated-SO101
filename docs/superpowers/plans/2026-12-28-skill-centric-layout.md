# Skill-centric Layout Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Each skill's folder holds everything about it, and a generated index leads the harness to it.

**Architecture:** A stdlib script reads `SKILL.md` frontmatter and rewrites a marked block in `skills/index/SKILL.md`. Existing `pick-cube` data moves into its folder, then the docs are rewritten to match.

**Tech Stack:** Markdown, Python 3 standard library, `unittest`, Git LFS.

**Spec:** `docs/superpowers/specs/2026-12-28-skill-centric-layout-design.md`

## Global Constraints

- `build_skill_index.py` uses only the Python standard library.
- `constraints/hard.md` is not changed. The robot server is not changed.
- Past run records (`run.md`, `steps.jsonl`, frames) are moved, not rewritten.
- No new skills.
- Commit after each task on `claude-mcp-sim-harness`, only if the user has agreed to commits. Include the spec and this plan in the first one.

## Review Focus

- Description containing `#` or `:`: shown in full, not cut as a comment (Task 1 test).
- Description containing `|`: does not break the map table (Task 1 test).
- Skill folder with missing or broken frontmatter: script exits non-zero naming the file, index left unchanged (Task 1 test).
- Index file without both markers: script exits non-zero, nothing overwritten (Task 1 test).
- `provides` path that does not exist: script exits non-zero naming it, so a moved script cannot stay listed (Task 1 test).

---

### Task 1: Index generator

**Files:**
- Create: `scripts/build_skill_index.py`, `scripts/test_build_skill_index.py`, `skills/index/SKILL.md`

**Interfaces (produces):**
- `parse_frontmatter(text: str) -> dict[str, str | list[str]]`: scalars and `- item` lists; a comment is whitespace, `#`, whitespace. Raises `ValueError` without a `---` block.
- `build(root: Path) -> str`: the new index text. Raises `ValueError`.
- CLI `python3 scripts/build_skill_index.py`: writes the index; exit 1 with the message on `ValueError`.
- Markers: `<!-- BEGIN GENERATED SKILL MAP -->` and `<!-- END GENERATED SKILL MAP -->`.
- Sources: `skills/*/SKILL.md` and `skills/_proposed/*/SKILL.md`, excluding `index` and `_template`. Sorted by name.
- `provides` items: `<path relative to the skill folder> — <one line>`, or plain text with no path (a procedure).
- Output per skill: a table row `name | status | description | success_rate | last_verified | path`, then a list of its `provides`, with paths written from the repo root.

- [ ] **Step 1: Write the failing tests** in a temporary directory fixture: `test_keeps_hash_and_colon_in_description` (`"Pick: cube #1"` appears whole), `test_escapes_pipe` (`a|b` renders as `a\|b`), `test_lists_drafts_as_proposed`, `test_is_idempotent` (second `build` equals first), `test_keeps_hand_written_text` (text outside markers unchanged), `test_bad_frontmatter_raises_with_path`, `test_missing_marker_raises`, `test_missing_provides_path_raises`.
- [ ] **Step 2:** Run `python3 -m unittest discover -s scripts -p 'test_*.py'`. Expected: FAIL, module not found.
- [ ] **Step 3:** Implement the interfaces above.
- [ ] **Step 4:** Write `skills/index/SKILL.md`: frontmatter `name: index`; how to use it (read the map, open only the chosen skill's folder); the seven primitives with arguments, taken from `scripts/README.md`, with its "Behaviour to plan around" quirks and the rule that the live tool list wins; then the two markers.
- [ ] **Step 5:** Run the tests (expected: 8 pass), then the script (expected: exit 0, `pick-cube` listed).
- [ ] **Step 6:** Commit: `Add generated skill index`.

### Task 2: Move pick-cube data into its skill

**Files:**
- Modify: `.gitattributes`, `skills/pick-cube/SKILL.md`, `constraints/soft.md`, `scripts/learned/locate_cube.py` (moved)
- Create: `skills/pick-cube/constraints.md`

- [ ] **Step 1:** In `.gitattributes`, replace the `images/**` patterns with `skills/**` patterns for the same five extensions. Keep `runs/**`.
- [ ] **Step 2:** `git mv` all of `runs/2026*` to `skills/pick-cube/runs/`, `images/pick-cube` to `skills/pick-cube/images`, and `locate_cube.py` to `skills/pick-cube/scripts/`. Remove `images/`. Keep `runs/.gitkeep` and `runs/README.md`.
- [ ] **Step 3:** Move three `soft.md` entries verbatim, with provenance, to `skills/pick-cube/constraints.md`: "Square the jaws", "Keep the jaw axis level", "move 0.8 cm beyond".
- [ ] **Step 4:** In `pick-cube/SKILL.md`: add `provides` (the script, and the top-grasp procedure), remove `recovery`, make paths relative to the skill folder, point to `constraints.md`, and change "stopped near 13" to "stopped between about 10 and 13.5" in the postcondition and step 8. Leave `success_rate`, `supporting_runs` and `last_verified` as they are.
- [ ] **Step 5:** In `locate_cube.py`, change only the example path in the docstring.
- [ ] **Step 6:** Verify.
  - `git lfs ls-files | wc -l` prints `93`.
  - `git diff --cached -M --stat` shows the run records as renames with no content change.
  - Run the moved script on `runs/20261227-193758-pick-red-cube/frames/step-001-*.jpg` with step 1's `pose_after`. Expected: exit 0 and a cube position within 1.5 cm of (0.253, 0.201).
  - Rebuild the index: exit 0, script listed under its new path.
- [ ] **Step 7:** Commit: `Move pick-cube data into its skill folder`.

### Task 3: Update the rules and docs

**Files:**
- Modify: `AGENTS.md`, `README.md`, `learn/run-and-log.md`, `learn/propose-skill.md`, `learn/reverify-skill.md`, `learn/write-script.md`, `learn/understand-environment.md`, `runs/README.md`, `scripts/README.md`, `skills/_template/SKILL.md`
- Delete: `learn/write-recovery-skill.md`, `skills/recovery/`

- [ ] **Step 1:** Write the spec's "Layout" and "Behaviour" sections into the files that own them: `AGENTS.md` (short map, "start at `skills/index/SKILL.md`", rules), `runs/README.md` (where a run goes), `learn/propose-skill.md` (draft takes its runs and scripts with it; rejection sends them back; rebuild the index), `learn/write-script.md` (skill folder or `scripts/learned/`; add a `provides` line; rebuild), `learn/understand-environment.md` (general or skill constraint).
- [ ] **Step 2:** Remove recovery: the file, the directory, the `recovery:` field, step 8 of `run-and-log.md`. Every learn procedure that changes skill frontmatter or folders ends with "rebuild the index".
- [ ] **Step 3:** Template: add `provides` and `uses`, show the folder shape.
- [ ] **Step 4:** Fix outdated statements. Frames can be saved: the harness copies the image files from its tool-results folder into the run's `frames/`. `README.md` status: one verified skill, five runs logged. `scripts/README.md` points to the index for primitives and documents `build_skill_index.py` as the one human-requested script there.
- [ ] **Step 5:** Verify.
  - `grep -rnE 'recovery/|write-recovery-skill|recovery:|images/pick-cube|cannot be saved|No episodes' --include='*.md' --include='*.py' . | grep -vE '^\./(docs|skills/pick-cube/runs)/'` prints nothing.
  - Every backticked repo path in the edited files exists, apart from `<placeholders>`.
  - Tests pass and rebuilding the index leaves no diff.
- [ ] **Step 6:** Commit: `Update docs for skill-centric layout`.
