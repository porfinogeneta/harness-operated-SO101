#!/usr/bin/env python3
"""Rebuild the skill map in skills/index/SKILL.md from each skill's frontmatter.

Run after adding, moving or editing a skill:  python3 scripts/build_skill_index.py
Only the text between the two markers is replaced. Standard library only.
"""
import re
import sys
from pathlib import Path

BEGIN = "<!-- BEGIN GENERATED SKILL MAP -->"
END = "<!-- END GENERATED SKILL MAP -->"
COLUMNS = ("name", "status", "description", "success_rate", "last_verified", "path")


def parse_frontmatter(text):
    """Return the leading --- block as {key: str} or {key: [str]} for "- item" lists."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise ValueError("no frontmatter block")
    data, key = {}, None
    for raw in match.group(1).splitlines():
        # a description is prose, so a "#" in it is not a comment
        line = raw if raw.startswith("description:") else re.sub(r"\s+#\s.*$", "", raw)
        line = line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        item = re.match(r"\s+-\s+(.*)", line)
        field = re.match(r"([\w-]+):\s*(.*)", line)
        if item and key:
            if not isinstance(data[key], list):
                data[key] = []
            data[key].append(item.group(1))
        elif field:
            key = field.group(1)
            data[key] = field.group(2)
        else:
            raise ValueError(f"cannot read frontmatter line: {raw!r}")
    return data


def read_skill(root, path):
    rel = path.relative_to(root).as_posix()
    try:
        data = parse_frontmatter(path.read_text(encoding="utf-8"))
        for field in ("name", "description", "status"):
            if not data.get(field):
                raise ValueError(f"missing {field}")
    except ValueError as error:
        raise ValueError(f"{rel}: {error}") from None
    folder = path.parent.relative_to(root).as_posix()
    if path.parent.parent.name == "_proposed":
        data["status"] = "proposed"
    items = data.get("provides") or []
    if items == "[]":
        items = []
    if not isinstance(items, list):
        raise ValueError(f'{rel}: provides must be a list of "- item" lines')
    provides = []
    for item in items:
        target, dash, about = item.partition(" — ")
        if dash:
            if not (path.parent / target).exists():
                raise ValueError(f"{rel}: provides a missing path: {target}")
            item = f"`{folder}/{target}` — {about}"
        elif item.startswith("scripts/"):
            raise ValueError(f'{rel}: write a script as "scripts/<name> — what it gives", got: {item}')
        provides.append(item)
    data["provides"] = provides
    data["path"] = f"`{folder}/`"
    return data


def cell(value):
    return str(value or "-").replace("|", "\\|")


def build(root):
    """Return the new text of the index skill."""
    root = Path(root)
    paths = [*root.glob("skills/*/SKILL.md"), *root.glob("skills/_proposed/*/SKILL.md")]
    skills = sorted((read_skill(root, p) for p in paths if p.parent.name not in ("index", "_template")),
                    key=lambda s: s["name"])
    lines = ["| " + " | ".join(COLUMNS) + " |", "|" + "---|" * len(COLUMNS)]
    lines += ["| " + " | ".join(cell(s.get(c)) for c in COLUMNS) + " |" for s in skills]
    for skill in skills:
        if skill["provides"]:
            lines += ["", f"**{skill['name']}** provides:", *(f"- {item}" for item in skill["provides"])]
    text = (root / "skills/index/SKILL.md").read_text(encoding="utf-8")
    head, begin, rest = text.partition(BEGIN)
    _, end, tail = rest.partition(END)
    if not begin or not end:
        raise ValueError("skills/index/SKILL.md: missing BEGIN or END marker")
    return "\n".join([head + BEGIN, *lines, END + tail])


def main():
    root = Path(__file__).resolve().parent.parent
    try:
        text = build(root)
    except (ValueError, OSError) as error:
        sys.exit(str(error))
    (root / "skills/index/SKILL.md").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
