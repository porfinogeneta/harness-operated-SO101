# Skills as Knowledge Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** One success creates a skill, the agent sees every skill from `AGENTS.md`, and a human verifies afterwards.

**Architecture:** `scripts/build_skill_index.py` reads each skill's frontmatter, writes the map into `AGENTS.md` and warns about format breaks. Everything else is markdown rules.

**Tech Stack:** Markdown, Python 3 standard library, `unittest`, Git LFS.

**Spec:** `docs/superpowers/specs/2026-12-29-knowledge-skills-design.md`

## Global Constraints

- Work on `main`. It has the same tree as `claude-mcp-sim-harness`.
- Frontmatter is exactly `name`, `description`, `human_approved`. The agent writes only `false`; any change to a skill resets it to `false`.
- `name`: 1-64 characters, `^[a-z0-9]+(-[a-z0-9]+)*$`, equal to the folder name.
- `description`: at most 1,024 characters; no I, me, my, we, our, you, your; capability, then "Use when ...", then "Don't use for ...".
- `SKILL.md` under 500 lines.
- The format check warns and blocks nothing.
- `constraints/hard.md` and the robot server are not changed.
- Commit steps run only if the human has agreed to commits. `docs/` is ignored, so add it with `git add -f`.

## Review Focus

- Skill with missing or unreadable frontmatter: warned by path and left out of the map; the other skills are still listed.
- `AGENTS.md` without both markers: exit 1 with a message, file unchanged.
- No skills at all (the state right after cleanup): the map says `No skills yet.`, exit 0.
- Quoted `description: "..."`: quotes are not counted or shown.
- Block description (`description: >`): warned, not listed as `>`.

---

### Task 1: Clean up `main`

**Files:**
- Delete: `skills/pick-cube/`, `skills/_proposed/`, `scripts/learned/topdown.py`, `scripts/learned/triangulate.py`, anything under `runs/` except `README.md` and `.gitkeep`
- Modify: `constraints/soft.md`, `.gitignore`

- [ ] **Step 1:** `git switch main`. Expected: the two modified files carry over.
- [ ] **Step 2:** Delete the paths above, tracked and untracked. The sort draft is untracked and cannot be recovered; the human confirmed this.
- [ ] **Step 3:** Replace `constraints/soft.md` with its title, one line pointing to `learn/understand-environment.md` ("Human entries override harness entries."), and an empty `## Entries`.
- [ ] **Step 4:** Add `__pycache__/` to `.gitignore`.
- [ ] **Step 5:** Verify: `ls skills runs scripts/learned` shows `_template index`, `README.md`, and nothing but `.gitkeep`; `git ls-files --others --exclude-standard` prints nothing.
- [ ] **Step 6:** Commit: `Remove old skills, runs and soft constraints`.

### Task 2: Skill map in `AGENTS.md`

**Files:**
- Modify: `scripts/build_skill_index.py`, `scripts/test_build_skill_index.py`, `AGENTS.md`
- Delete: `skills/index/`

**Interfaces (produces):**
- `build(root: Path) -> tuple[str, list[str]]`: new `AGENTS.md` text and warnings, each starting with the skill's path.
- CLI: writes `AGENTS.md`, prints warnings to stderr, exit 0; exit 1 only if `AGENTS.md` cannot be read or lacks a marker.
- Markers unchanged: `<!-- BEGIN GENERATED SKILL MAP -->`, `<!-- END GENERATED SKILL MAP -->`.
- Source: `skills/*/SKILL.md` except `_template`, sorted by name.
- Map: one item per skill, `- **<name>** (human approved: yes|no) — <description> \`skills/<folder>/\``; `yes` only for `human_approved: true`. Empty: `No skills yet.`

- [ ] **Step 1:** Rewrite the tests against a temporary root with an `AGENTS.md` holding the markers. A helper `skill(folder, name=None, description=GOOD, approved="false", body="body\n")` writes the file.

```python
GOOD = "Picks up a cube. Use when a cube must be lifted. Don't use for socks."

def test_lists_skill_with_approval(self):
    self.skill("pick", approved="true")
    text, warnings = build(self.root)
    self.assertIn(f"- **pick** (human approved: yes) — {GOOD} `skills/pick/`", text)
    self.assertEqual(warnings, [])

def test_no_skills(self):
    self.assertIn("No skills yet.", build(self.root)[0])

def test_warns_about_format(self):
    cases = {"name": {"name": "Other"}, "Use when": {"description": "Picks. Don't use for socks."},
             "Don't use": {"description": "Picks. Use when asked."},
             "third person": {"description": GOOD + " You run it."},
             "1,024": {"description": GOOD + "x" * 1024},
             "500 lines": {"body": "x\n" * 500},
             "human_approved": {"approved": "maybe"}}
    for expected, kwargs in cases.items():
        with self.subTest(expected):
            self.skill("pick", **kwargs)
            text, warnings = build(self.root)
            self.assertIn(expected, "\n".join(warnings))
            self.assertIn("skills/pick/SKILL.md", warnings[0])
```

  Also: `test_skips_unreadable_skill` (a skill with no frontmatter and one good one: warning names the bad path, good one listed); `test_block_description_warns` (`description: >` gives a warning and the skill is left out); `test_strips_quotes` (`description: "<GOOD>"` appears unquoted, no warnings); `test_is_idempotent`; `test_keeps_hand_written_text`; `test_missing_marker_raises` (`ValueError` matching `marker`).
- [ ] **Step 2:** Run `python3 -B -m unittest discover -s scripts -p 'test_*.py'`. Expected: FAIL.
- [ ] **Step 3:** Implement. Keep `parse_frontmatter`; drop `provides`, the table and `_proposed`. A name that differs from the folder or breaks the regex or length is one warning containing `name`. "Do not use" also satisfies "Don't use"; both checks ignore case.
- [ ] **Step 4:** Add a `## Skills` section with the markers to `AGENTS.md`; `git rm -r skills/index`.
- [ ] **Step 5:** Run the tests (expected: PASS), then the script twice (expected: exit 0, `No skills yet.`, no second diff).
- [ ] **Step 6:** Commit: `Generate the skill map into AGENTS.md`.

### Task 3: Rules and docs

**Files:**
- Create: `learn/create-skill.md`
- Delete: `learn/propose-skill.md`, `learn/reverify-skill.md`
- Modify: `AGENTS.md`, `README.md`, `learn/run-and-log.md`, `learn/write-script.md`, `learn/understand-environment.md`, `runs/README.md`, `scripts/README.md`, `skills/_template/SKILL.md`

- [ ] **Step 1:** `learn/create-skill.md`: when to create or update (spec "Behaviour" 3-6, no duplicates); the format (spec "Skill format", with the guide's React example and a link to `https://github.com/mgechev/skills-best-practices`); move the run into the skill's `runs/`; copy success and failure frames to `assets/`; skill-only observations go in `references/`; end by running the index script and fixing its warnings.
- [ ] **Step 2:** Template: the three frontmatter fields; body sections `Success criteria`, `Steps`, `Error handling`, `Proven by` (run IDs).
- [ ] **Step 3:** `learn/run-and-log.md`: ask the human for success criteria before the first move and write them into `run.md`; log each call; save final frames of all three cameras; check the criteria; follow `create-skill.md`. In `runs/README.md`, replace `verification`, `auto_check` and `human_feedback` with `success_criteria`, `end_result` (frame paths) and `human_feedback` (optional), and give the new run-location rule.
- [ ] **Step 4:** `AGENTS.md`: open a matching skill before improvising, approved or not; remove status, N=3 and `_proposed` rules; point scene knowledge to the cameras and `soft.md`; update the map table. Keep rules 1, 4, 5 and 9.
- [ ] **Step 5:** `write-script.md` (scripts go in the skill's `scripts/`: single-purpose CLIs, errors to stderr saying what to do; no `provides`), `understand-environment.md` (`references/` instead of `constraints.md`), `scripts/README.md` (primitives are the MCP tool list), `README.md` (spec "Behaviour", format, layout, status).
- [ ] **Step 6:** Verify: `grep -rnE "skills/index|_proposed|propose-skill|reverify|last_verified|success_rate|verified_by|pick-cube|constraints\.md|topdown|triangulate|N ?= ?3" --exclude-dir=.git --exclude-dir=docs --exclude-dir=.superpowers .` prints nothing. Tests pass and the index script prints no warnings.
- [ ] **Step 7:** Commit: `Describe skills as knowledge`.
