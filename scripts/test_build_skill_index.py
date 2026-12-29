import tempfile
import unittest
from pathlib import Path

from build_skill_index import BEGIN, END, build

AGENTS = f"# Rules\nhand written\n\n{BEGIN}\nstale\n{END}\nafter\n"
GOOD = "Picks up a cube. Use when a cube must be lifted. Don't use for socks."


class BuildSkillIndexTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.agents = self.write("AGENTS.md", AGENTS)

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def skill(self, folder, name=None, description=GOOD, approved="false", body="body\n"):
        self.write(f"skills/{folder}/SKILL.md",
                   f"---\nname: {name or folder}\ndescription: {description}\n"
                   f"human_approved: {approved}\n---\n{body}")

    def test_lists_skill_with_approval(self):
        self.skill("pick", approved="true")
        self.skill("place", approved="false   # set by the human")
        text, warnings = build(self.root)
        self.assertIn(f"- **pick** (human approved: yes) — {GOOD} `skills/pick/`", text)
        self.assertIn("- **place** (human approved: no)", text)
        self.assertEqual(warnings, [])

    def test_no_skills(self):
        self.skill("_template", name="skill-name")
        text, warnings = build(self.root)
        self.assertIn("No skills yet.", text)
        self.assertEqual(warnings, [])

    def test_warns_about_format(self):
        cases = {"name": {"name": "Other"},
                 "Use when": {"description": "Picks. Don't use for socks."},
                 "Don't use": {"description": "Picks. Use when asked."},
                 "third person": {"description": GOOD + " You run it."},
                 "1,024": {"description": GOOD + "x" * 1024},
                 "500 lines": {"body": "x\n" * 500},
                 "human_approved": {"approved": "maybe"}}
        for expected, kwargs in cases.items():
            with self.subTest(expected):
                self.skill("pick", **kwargs)
                text, warnings = build(self.root)
                self.assertEqual(len(warnings), 1, warnings)
                self.assertIn(expected, warnings[0])
                self.assertIn("skills/pick/SKILL.md", warnings[0])
                self.assertIn("**pick**", text.replace("**Other**", "**pick**"))

    def test_warns_about_bad_folder_name(self):
        for folder in ("Pick", "pick--up", "-pick", "a" * 65):
            with self.subTest(folder):
                root_skill = self.root / "skills" / folder
                self.skill(folder)
                self.assertIn("name", "\n".join(build(self.root)[1]))
                (root_skill / "SKILL.md").unlink()

    def test_skips_unreadable_skill(self):
        self.write("skills/broken/SKILL.md", "no frontmatter\n")
        self.skill("pick")
        text, warnings = build(self.root)
        self.assertIn("**pick**", text)
        self.assertNotIn("broken", text)
        self.assertIn("skills/broken/SKILL.md", warnings[0])

    def test_skips_file_that_cannot_be_read(self):
        (self.root / "skills/odd/SKILL.md").mkdir(parents=True)
        self.skill("pick")
        text, warnings = build(self.root)
        self.assertIn("**pick**", text)
        self.assertIn("skills/odd/SKILL.md", warnings[0])

    def test_no_false_warnings(self):
        for description in ("Picks up a cube, i.e. a block. Use when asked. Don't use for socks.",
                            "Checks I/O. Use when asked. Don't use for socks.",
                            "Picks up a cube. Use when asked. Don\u2019t use for socks."):
            with self.subTest(description):
                self.skill("pick", description=description)
                self.assertEqual(build(self.root)[1], [])

    def test_block_description_warns(self):
        self.skill("pick", description=">\n  Picks up a cube.")
        text, warnings = build(self.root)
        self.assertIn("skills/pick/SKILL.md", warnings[0])
        self.assertNotIn("**pick**", text)

    def test_strips_quotes(self):
        self.skill("pick", description=f'"{GOOD}"')
        text, warnings = build(self.root)
        self.assertIn(f"— {GOOD} `", text)
        self.assertEqual(warnings, [])

    def test_is_idempotent(self):
        self.skill("pick")
        first = build(self.root)[0]
        self.agents.write_text(first, encoding="utf-8")
        self.assertEqual(build(self.root)[0], first)

    def test_keeps_hand_written_text(self):
        text = build(self.root)[0]
        self.assertTrue(text.startswith(f"# Rules\nhand written\n\n{BEGIN}\n"))
        self.assertTrue(text.endswith(f"{END}\nafter\n"))
        self.assertNotIn("stale", text)

    def test_missing_marker_raises(self):
        self.agents.write_text("no markers\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "marker"):
            build(self.root)


if __name__ == "__main__":
    unittest.main()
