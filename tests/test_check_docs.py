import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


TOOL = Path(__file__).resolve().parents[1] / "tools/check_docs.py"


class CheckDocsTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)

    def put(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def run_check(self):
        return subprocess.run([sys.executable, "-B", str(TOOL), "--root", str(self.root)],
                              capture_output=True, text=True)

    def test_valid_docs_placeholders_external_and_ignored_examples(self):
        self.put("docs/Quick start.md", "# Quick start\n# Quick start\n")
        self.put("examples/use.md", "[Install](<../docs/Quick start.md#quick-start-1>)\n"
                 "[external](https://example.invalid/docs)\n"
                 "[install-reference]: ../docs/Quick%20start.md#quick-start\n"
                 "[use the reference][install-reference]\n"
                 "`[literal](./not-a-link.md)`\n"
                 "<!-- [hidden](./not-a-link.md) -->\n"
                 "```md\n[illustration](./not-a-link.md)\n```\n")
        self.put("templates/project.md", "[Baseline](docs/baseline.md) "
                 "<!-- doc-check: consumer-path docs/baseline.md -->\n")
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("0 issue(s)", result.stdout)

    def test_stale_example_reference_missing_anchor_and_escape_fail(self):
        self.put("docs/new.md", "# New setup\n")
        self.put("examples/broken.md", "[Old setup](../docs/old.md)\n"
                 "[Old heading](../docs/new.md#old-setup)\n"
                 "[escaped]: ../../secret.md\n")
        result = self.run_check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("examples/broken.md:1: missing local target", result.stderr)
        self.assertIn("examples/broken.md:2: missing Markdown heading", result.stderr)
        self.assertIn("examples/broken.md:3: target escapes repository", result.stderr)

    def test_exemption_is_limited_to_its_target_and_template(self):
        self.put("templates/form.md", "[Expected](placeholder.md) and [Oops](typo.md) "
                 "<!-- doc-check: consumer-path placeholder.md -->\n")
        self.put("examples/use.md", "[Missing](placeholder.md) "
                 "<!-- doc-check: consumer-path placeholder.md -->\n")
        result = self.run_check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("form.md:1: missing local target: typo.md", result.stderr)
        self.assertNotIn("form.md:1: missing local target: placeholder.md", result.stderr)
        self.assertIn("use.md:1: invalid consumer-path exemption", result.stderr)

    def test_structural_success_says_nothing_about_documented_behavior(self):
        self.put("settings.json", '{"default_attempts": 1}\n')
        misleading = "The default is 3 attempts. See [settings](settings.json).\n"
        self.put("README.md", misleading)
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        actual = json.loads((self.root / "settings.json").read_text())["default_attempts"]
        self.assertNotIn(f"The default is {actual} attempt", misleading)
