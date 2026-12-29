"""Run: python3 learn/run-and-log/scripts/test_record.py"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("record.py")


class RecordTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.run_dir = self.root / "run"
        self.run_dir.mkdir()
        self.image = self.root / "shot.jpg"
        self.image.write_bytes(b"img")

    def record(self, *args):
        return subprocess.run([sys.executable, "-B", str(SCRIPT), str(self.run_dir), *args],
                              capture_output=True, text=True)

    def lines(self):
        return [json.loads(l) for l in (self.run_dir / "steps.jsonl").read_text().splitlines()]

    def test_steps_are_numbered_and_frames_copied(self):
        call = json.dumps({"tool": "get_robot_state"})
        self.assertEqual(self.record("step", call, f"wrist={self.image}").returncode, 0)
        self.assertEqual(self.record("step", call).returncode, 0)
        first, second = self.lines()
        self.assertEqual((first["step"], second["step"]), (1, 2))
        self.assertEqual(first["frames"], ["frames/step-001-wrist.jpg"])
        self.assertEqual(second["frames"], [])
        self.assertIn("t", first)
        self.assertEqual((self.run_dir / first["frames"][0]).read_bytes(), b"img")

    def test_final_copies_one_frame_per_camera(self):
        self.assertEqual(self.record("final", f"side_left={self.image}").returncode, 0)
        self.assertTrue((self.run_dir / "frames/final-side_left.jpg").is_file())

    def test_bad_input_writes_nothing(self):
        for args in (["step", "{not json"], ["step", "{}", f"top={self.image}"],
                     ["step", "{}", f"wrist={self.image}", "side_left=/no/such.jpg"]):
            result = self.record(*args)
            self.assertNotEqual(result.returncode, 0, args)
            self.assertIn("error:", result.stderr)
        self.assertFalse((self.run_dir / "steps.jsonl").exists())
        self.assertFalse((self.run_dir / "frames").exists())


if __name__ == "__main__":
    unittest.main()
