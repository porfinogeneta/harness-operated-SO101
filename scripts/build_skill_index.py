#!/usr/bin/env python3
"""Rebuild the skill map in AGENTS.md from each skill's frontmatter, and warn about format breaks.

Run after adding or editing a skill:  python3 scripts/build_skill_index.py
Only the text between the two markers is replaced. Warnings block nothing; the rules are in
learn/create-skill.md. Standard library only.
"""
import re
import sys
from pathlib import Path

BEGIN = "<!-- BEGIN GENERATED SKILL MAP -->"
END = "<!-- END GENERATED SKILL MAP -->"
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
PERSON = re.compile(r"\b(i(?![./]\w)|me|my|we|our|you|your)\b", re.I)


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
            if key == "description" and data[key][:1] in (">", "|"):
                raise ValueError("write the description on one line")
        else:
            raise ValueError(f"cannot read frontmatter line: {raw!r}")
    return data


def check(folder, data, text):
    """Return the format rules this skill breaks."""
    name, description = data["name"], data["description"]
    broken = []
    if name != folder or len(name) > 64 or not NAME.fullmatch(name):
        broken.append("name must equal the folder: 1-64 lowercase letters, numbers and single hyphens")
    if len(description) > 1024:
        broken.append("description is over 1,024 characters")
    if "use when" not in description.lower():
        broken.append('description has no "Use when ..."')
    if not re.search(r"(don['\u2019]t|do not) use", description, re.I):
        broken.append('description has no "Don\'t use for ..."')
    if PERSON.search(description):
        broken.append("description must be in the third person")
    if len(text.splitlines()) >= 500:
        broken.append("SKILL.md must be under 500 lines")
    if data.get("human_approved") not in ("true", "false"):
        broken.append("human_approved must be true or false")
    return broken


def read_skill(path):
    text = path.read_text(encoding="utf-8")
    data = parse_frontmatter(text)
    for field in ("name", "description"):
        value = data.get(field)
        if isinstance(value, str) and len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
            data[field] = value[1:-1]
        if not data.get(field) or not isinstance(data[field], str):
            raise ValueError(f"missing {field}")
    return data, check(path.parent.name, data, text)


def build(root):
    """Return the new text of AGENTS.md and the warnings."""
    root = Path(root)
    skills, warnings = [], []
    for path in root.glob("skills/*/SKILL.md"):
        if path.parent.name == "_template":
            continue
        rel = path.relative_to(root).as_posix()
        try:
            data, broken = read_skill(path)
        except (ValueError, OSError) as error:
            warnings.append(f"{rel}: left out of the map: {error}")
            continue
        warnings += [f"{rel}: {rule}" for rule in broken]
        skills.append((data, path.parent.name))
    lines = [f"- **{data['name']}** (human approved: {'yes' if data.get('human_approved') == 'true' else 'no'}) "
             f"— {data['description']} `skills/{folder}/`"
             for data, folder in sorted(skills, key=lambda s: s[1])]
    text = (root / "AGENTS.md").read_text(encoding="utf-8")
    head, begin, rest = text.partition(BEGIN)
    _, end, tail = rest.partition(END)
    if not begin or not end:
        raise ValueError("AGENTS.md: missing BEGIN or END marker")
    return "\n".join([head + BEGIN, *(lines or ["No skills yet."]), END + tail]), sorted(warnings)


def main():
    root = Path(__file__).resolve().parent.parent
    try:
        text, warnings = build(root)
    except (ValueError, OSError) as error:
        sys.exit(str(error))
    (root / "AGENTS.md").write_text(text, encoding="utf-8")
    for warning in warnings:
        print(f"warning: {warning}", file=sys.stderr)


if __name__ == "__main__":
    main()
