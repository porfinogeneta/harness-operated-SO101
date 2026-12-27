# images/

`images/<skill-name>/` holds reference frames for a skill (what success and failure look like). Skills reference them by path; the harness loads them only when it needs to compare. Copy frames here from `runs/<id>/frames/` rather than moving them, so runs stay intact. Nothing can save frames yet (see `scripts/README.md`), so this folder is empty for now.
