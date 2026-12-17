# learn/understand-environment — building soft constraints

Soft constraints are guidelines and observations in `constraints/soft.md`. Hard safety limits live in code and `constraints/hard.md`; never edit those.

**When:** at the start of a session in a new setup, and whenever a run reveals something about the environment.

1. Capture grid-overlaid frames from all three cameras with the arm at `go_home()`. Describe: workspace extent in grid cells, where the bins/targets are, surface, lighting, reflective or occluded areas, what each camera sees best.
2. Probe carefully (small moves, human watching) only to learn something specific, e.g. the reachable cell range.
3. Write each observation as one entry:

```
- [observation|guideline|avoid] <statement>
  source: <run ID or "human"> · date: <YYYY-MM-DD> · confidence: <low|med|high>
```

4. Human-written entries (`source: human`) override harness-written ones. If you find a contradiction, flag it to the human instead of deleting either entry.
5. Prune: entries contradicted by newer runs get marked `superseded by <run>`, not silently removed.
