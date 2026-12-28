import tempfile
import unittest
from pathlib import Path

from build_skill_index import BEGIN, END, build

INDEX = f"# Index\nhand written\n\n{BEGIN}\nstale\n{END}\nafter\n"


class BuildSkillIndexTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.index = self.write("skills/index/SKILL.md", INDEX)

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def skill(self, folder, description="does a thing", extra=""):
        name = folder.split("/")[-1]
        self.write(f"skills/{folder}/SKILL.md",
                   f"---\nname: {name}   # a comment\ndescription: {description}\n"
                   f"status: verified\n{extra}---\nbody\n")

    def test_keeps_hash_and_colon_in_description(self):
        self.skill("pick", description="Pick: cube #1")
        self.assertIn("| Pick: cube #1 |", build(self.root))

    def test_escapes_pipe(self):
        self.skill("pick", description="a|b")
        self.assertIn("a\\|b", build(self.root))

    def test_lists_drafts_as_proposed(self):
        self.skill("_proposed/sort")
        self.assertIn("| sort | proposed |", build(self.root))

    def test_is_idempotent(self):
        self.skill("pick", extra="provides:\n  - A procedure\n")
        first = build(self.root)
        self.index.write_text(first, encoding="utf-8")
        self.assertEqual(build(self.root), first)

    def test_keeps_hand_written_text(self):
        self.skill("pick")
        text = build(self.root)
        self.assertTrue(text.startswith(f"# Index\nhand written\n\n{BEGIN}\n"))
        self.assertTrue(text.endswith(f"{END}\nafter\n"))
        self.assertNotIn("stale", text)

    def test_bad_frontmatter_raises_with_path(self):
        self.write("skills/broken/SKILL.md", "no frontmatter\n")
        with self.assertRaisesRegex(ValueError, "skills/broken/SKILL.md"):
            build(self.root)

    def test_missing_marker_raises(self):
        self.index.write_text("no markers\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "marker"):
            build(self.root)

    def test_missing_provides_path_raises(self):
        self.skill("pick", extra="provides:\n  - scripts/gone.py — finds things\n")
        with self.assertRaisesRegex(ValueError, "scripts/gone.py"):
            build(self.root)

    def test_keeps_spaced_hash_in_description(self):
        self.skill("sort", description="sort socks # pairs")
        self.assertIn("| sort socks # pairs |", build(self.root))

    def test_empty_provides_list_adds_nothing(self):
        self.skill("pick", extra="provides: []\n")
        self.assertNotIn("provides:", build(self.root))

    def test_provides_must_be_a_list(self):
        self.skill("pick", extra="provides: A procedure\n")
        with self.assertRaisesRegex(ValueError, "skills/pick/SKILL.md.*list"):
            build(self.root)

    def test_script_without_separator_raises(self):
        for item in ("scripts/gone.py - finds things", "scripts/gone.py"):
            with self.subTest(item=item):
                self.skill("pick", extra=f"provides:\n  - {item}\n")
                with self.assertRaisesRegex(ValueError, "scripts/gone.py"):
                    build(self.root)


if __name__ == "__main__":
    unittest.main()
