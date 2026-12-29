---
name: understand-environment
description: Records environment observations as soft constraints with provenance. Use when a session starts in a new setup or a run reveals something about the arm, cameras, table or lighting. Don't use for hard safety limits.
---

# understand-environment — building soft constraints

Soft constraints are guidelines and observations. **You decide where each one goes:** if it could matter to more than one skill (arm, cameras, table, lighting), `constraints/soft.md`; if it only matters to one, that skill's `constraints/soft.md`. Unsure: general. Hard safety limits live in code and `constraints/hard.md`; never edit those.

**When:** at the start of a session in a new setup, and whenever a run reveals something about the environment.

1. Call `get_robot_state` and look at the three returned images. Move only during a task whose success criteria are set, or after the human agrees; `move_position("HOME")` also sets the jaws, so not while holding something. Describe: workspace extent, where the objects/targets are, surface, lighting, reflective or occluded areas, what each camera sees best.
2. Probe carefully (small moves, human watching) only to learn something specific, e.g. the reachable x/y range.
3. Write each observation as one entry:

```
- [observation|guideline|avoid] <statement>
  source: <run ID or "human"> · date: <YYYY-MM-DD> · confidence: <low|med|high>
```

4. Human-written entries (`source: human`) override harness-written ones. If you find a contradiction, flag it to the human instead of deleting either entry.
5. Prune: entries contradicted by newer runs get marked `superseded by <run>`, not silently removed.
