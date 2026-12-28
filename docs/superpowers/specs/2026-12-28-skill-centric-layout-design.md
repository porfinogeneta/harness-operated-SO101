# Skill-centric layout

## Intent
The harness should open one index, pick a skill, and find everything about it in that skill's folder.

## Goals and non-goals
- Goals: one folder per skill; one generated index; recovery skills are ordinary skills; update all related files.
- Non-goals: no change to the robot server or hard limits; no new skills; no socks or bins.

## Approaches to keeping the index accurate
1. **Generated from skill frontmatter (chosen).** Cannot silently drift; one more script.
2. Hand-written by the harness. Simpler, but drifts, as the frame-saving notes did.

## Layout
```
AGENTS.md                  rules, and "start at skills/index"
constraints/               hard.md (unchanged), soft.md (general entries)
runs/                      multi-skill tasks, and runs with no skill yet
scripts/build_skill_index.py
scripts/learned/           scripts for multi-skill tasks, or with no skill yet
skills/index/SKILL.md      primitives + generated skill map
skills/_template/
skills/_proposed/<name>/   drafts, same shape as a skill
skills/<name>/             SKILL.md, constraints.md, scripts/, runs/, images/
```

## Behaviour
- **Before a skill exists:** runs and scripts collect at the top level.
- **After 3 consistent successes:** the harness drafts the skill in `_proposed/` and moves that skill's runs and scripts into it. A human approves by moving the folder to `skills/`.
- **After that:** single-skill runs and scripts go in the skill's folder.
- **Multi-skill tasks:** runs and scripts stay at the top level.
- **Constraints:** the harness decides. Useful to more than one skill goes in `constraints/soft.md`; otherwise in the skill's `constraints.md`.
- **Reuse:** a script stays with its owning skill; others call it by path, found through the index.
- **Recovery:** no `skills/recovery/`, no `learn/write-recovery-skill.md`, no `recovery:` field.

## Index
- Hand-written part: each primitive with its arguments and known quirks. The server's live tool list wins on any difference.
- Generated part, between markers: for each skill and draft, its name, status, description, success rate, last verified date, path, and what it `provides` (scripts and procedures, one line each).
- `build_skill_index.py` uses only the Python standard library and is run whenever a skill's folder or frontmatter changes.

## Migration
- Into `skills/pick-cube/`: all five runs, `locate_cube.py`, `images/pick-cube/`.
- `.gitattributes`: Git LFS patterns cover `skills/**` media, set before files move.
- `soft.md`: grasp-specific entries (squareness and success reading, level jaws, 0.8 cm offset) move to `pick-cube/constraints.md`; arm and camera facts stay.
- Fix outdated statements: frames can be saved; the README status; the `pick-cube` jaw reading (successes read about 10 to 13).
- Update `AGENTS.md`, `README.md`, `learn/`, `runs/README.md`, `images/README.md`, `scripts/README.md`, the skill template.
- Past run records are moved, not rewritten.

## My calls (correct any)
- A skill made for recovery follows the same promotion rule as any other (3 successes). The old trigger of 2 repeated failures goes away.
- If a draft is rejected, its runs and scripts go back to the top level.
- The top-level `images/` folder is removed.

## Checks
- The index script gives the same output when run twice and lists `pick-cube`.
- `locate_cube.py` still runs from its new path on a saved frame.
- No remaining references to old paths outside past run records.
- Moved images are still tracked by Git LFS.
