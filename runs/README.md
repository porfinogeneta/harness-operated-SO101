# Run log format

One folder per run, named `<YYYYMMDD-HHMMSS>-<task-slug>/`.

Every run starts in `runs/`. When it creates or updates a skill, move it to `skills/<name>/runs/`.
A run that used several skills stays in `runs/`.

```
run.md          # frontmatter + short narrative
steps.jsonl     # one JSON object per tool call
frames/         # step-<NNN>-<camera>.jpg, copied from the harness's tool-results folder
```

The procedure is in `../learn/run-and-log/SKILL.md`; the templates for `run.md` and `steps.jsonl` are in
`../learn/run-and-log/assets/`. Failed runs are as valuable as successful ones: keep every run, partial
and aborted ones included.
