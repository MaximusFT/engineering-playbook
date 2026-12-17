import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_bundle(*args):
    return subprocess.run([sys.executable, "-B", str(ROOT / "tools/bundle.py"), *args],
                          capture_output=True)


class BundleTest(unittest.TestCase):
    def test_core_only(self):
        result = run_bundle()
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        base = (ROOT / "core/base.md").read_text(encoding="utf-8").strip()
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.decode(),
                         f"# Engineering Playbook\n\nVersion {version} · core\n\n{base}\n")

    def test_language_policy_is_included_in_every_profile(self):
        for module in (ROOT / "modules").glob("*.md"):
            with self.subTest(module=module.stem):
                result = run_bundle(module.stem)
                self.assertEqual(result.returncode, 0)
                self.assertIn("Write all project files and recorded engineering work in English.",
                              result.stdout.decode())

    def test_web_selection(self):
        web = run_bundle("services", "react", "react")
        self.assertEqual(web.returncode, 0)
        self.assertEqual(web.stdout, run_bundle("react", "services").stdout)
        text = web.stdout.decode()
        self.assertEqual(text.count("\n## React\n"), 1)
        self.assertIn("\n## APIs,", text)
        self.assertNotIn("\n## Speech recognition", text)

    def test_speech_and_existing_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            instructions = app / "AGENTS.md"
            instructions.write_bytes(b"local")
            path = app / "docs" / "baseline.md"
            self.assertEqual(run_bundle("speech", "--out", path).returncode, 0)
            original = path.read_bytes()
            self.assertIn("## Speech recognition", original.decode())
            self.assertNotIn("## React", original.decode())
            self.assertNotEqual(run_bundle("react", "--out", path).returncode, 0)
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(instructions.read_bytes(), b"local")

    def test_invalid_module_cannot_read_other_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "baseline.md"
            self.assertNotEqual(run_bundle("../README", "--out", path).returncode, 0)
            self.assertFalse(path.exists())
