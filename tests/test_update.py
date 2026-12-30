import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import publish_update
import update


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], stderr=subprocess.PIPE).decode().strip()


def init(repo):
    repo.mkdir()
    git(repo, "init", "-q", "--object-format=sha1")
    git(repo, "config", "user.name", "Fixture Maintainer")
    git(repo, "config", "user.email", "fixture@example.test")
    git(repo, "config", "commit.gpgsign", "false")
    git(repo, "config", "tag.gpgsign", "false")
    git(repo, "config", "core.autocrlf", "false")


def write(repo, name, content):
    file = repo / name
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_bytes(content.encode() if isinstance(content, str) else content)


def commit(repo):
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "Fixture revision")
    return git(repo, "rev-parse", "HEAD")


class FakeGitHub:
    def __init__(self, base, expected):
        self.base = base
        self.tip = None
        self.tree = {base: expected}
        self.commits = {}
        self.prs = []
        self.opens = 0
        self.appends = 0

    def head(self, branch):
        return self.tip if branch == publish_update.BRANCH else self.base

    def proposals(self):
        return self.prs

    def compare(self, base, head):
        return {"ahead_by": len(self.commits), "commits": list(self.commits.values()),
                "merge_base_commit": {"sha": self.base}}

    def blob(self, sha, name):
        return self.tree[sha][name]

    def commit(self, sha):
        return self.commits[sha]

    def create_branch(self, base):
        self.tip = base

    def append(self, head, files, body):
        if self.tip != head:
            raise AssertionError("Expected head is stale")
        oid = str(self.appends + 1) * 40
        self.commits[oid] = {
            "sha": oid, "parents": [{"sha": head}], "author": {"login": publish_update.BOT},
            "commit": {"verification": {"verified": True},
                       "message": f"{publish_update.TITLE}\n\n{publish_update.MARKER}\n\n{body}"},
            "files": [{"filename": name, "status": "modified"} for name in files],
        }
        self.tree[oid] = {**self.tree[head], **files}
        self.tip = oid
        self.appends += 1
        for pr in self.prs:
            pr["head"]["sha"] = oid
        return oid

    def open_draft(self, base_branch, body):
        self.opens += 1
        url = "https://example.test/project/pull/1"
        self.prs.append({"state": "open", "draft": True, "base": {"ref": base_branch},
                         "head": {"sha": self.tip}, "html_url": url, "body": body})
        return url


class UpdateTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.work = Path(scratch.name).resolve()
        self.source = self.work / "upstream"
        self.project = self.work / "consumer"
        init(self.source)
        init(self.project)
        write(self.source, "tools/bundle.py", (ROOT / "tools/bundle.py").read_bytes())
        write(self.source, "VERSION", "0.1.0\n")
        write(self.source, "core/base.md", "## Core\n\n### Rules\n\nCurrent rule.\n")
        write(self.source, "modules/react.md", "## React\n\nSelected rule.\n")
        write(self.source, "modules/speech.md", "## Speech\n\nUnrelated rule.\n")
        self.old = commit(self.source)
        git(self.source, "tag", "v0.1.0")
        self.data = {"schema": 1, "source": str(self.source), "pin": self.old, "version": "0.1.0",
                     "modules": ["react"], "baseline": "docs/baseline.md", "mode": "pull-request",
                     "target_policy": "stable-tag", "instructions": ["AGENTS.md"]}
        self.baseline = self.project / self.data["baseline"]
        self.manifest = self.project / update.MANIFEST
        self.configure()
        old = subprocess.check_output([sys.executable, "-B", str(self.source / "tools/bundle.py"), "react"])
        self.baseline.write_bytes(old.replace(b"\n", b"\r\n"))
        write(self.project, "AGENTS.md", "## Engineering standard\n\n- Keep stricter tests and mappings.\n")
        write(self.project, "unrelated.txt", "Original content.\n")
        self.base = commit(self.project)

    def configure(self, **options):
        (self.project / "docs").mkdir(exist_ok=True)
        self.manifest.write_bytes(update.json_bytes({**self.data, **options}))

    def release(self, name="core/base.md", text="## Core\n\n### Rules\n\nNew rule.\n",
                version="0.2.0", tag=None):
        write(self.source, "VERSION", version + "\n")
        if text is None:
            (self.source / name).unlink()
        else:
            write(self.source, name, text)
        sha = commit(self.source)
        git(self.source, "tag", "-am", "Reviewed fixture release", tag or f"v{version}")
        return sha

    def cli(self, action, code, *args):
        run = subprocess.run([sys.executable, "-B", str(ROOT / "tools/update.py"), action, "--project",
                              str(self.project), *args], capture_output=True, text=True)
        self.assertEqual(run.returncode, code, (run.stdout, run.stderr))
        self.assertEqual(run.stderr, "")
        return json.loads(run.stdout)

    def snapshot(self):
        return (git(self.project, "status", "--short"), self.baseline.read_bytes(), self.manifest.read_bytes(),
                (self.project / "AGENTS.md").read_bytes(), (self.project / "unrelated.txt").read_bytes())

    def test_upgrade_check_preview_prepare_duplicate_and_rollback(self):
        target = self.release()
        before = self.snapshot()
        checked = self.cli("check", 10)
        self.assertEqual((checked["old_sha"], checked["new_sha"]), (self.old, target))
        self.assertEqual(checked["rule_files"], ["core/base.md"])
        preview = self.cli("preview", 10)
        self.assertIn("+New rule.", preview["diff"])
        self.assertIn(target, preview["diff"])
        self.assertEqual(self.snapshot(), before)
        self.assertTrue(self.cli("prepare", 10)["prepared"])
        self.assertEqual(json.loads(self.manifest.read_bytes())["pin"], target)
        self.assertEqual(git(self.project, "diff", "--name-only").splitlines(),
                         ["docs/baseline.md", update.MANIFEST])
        updated = self.snapshot()
        self.cli("prepare", 0)
        self.assertEqual(self.snapshot(), updated)
        self.cli("preview", 10, "--target", self.old)
        self.cli("prepare", 10, "--target", self.old)
        self.assertEqual(self.manifest.read_bytes(), before[2])
        self.assertEqual(update.normalize(self.baseline.read_bytes()), update.normalize(before[1]))

    def test_stable_policy_does_not_roll_back_a_manually_pinned_commit(self):
        self.release()
        self.cli("prepare", 10)
        git(self.source, "tag", "-d", "v0.2.0")
        result = self.cli("prepare", 0)
        self.assertIn("No newer stable", result["message"])
        self.assertEqual(result["new_sha"], self.old)

    def test_unrelated_module_and_version_do_not_repin_procedures_reported_separately(self):
        write(self.source, "workflows/update.md", "# Updated procedure\n")
        self.release("modules/speech.md", "## Speech\n\nNew unrelated rule.\n")
        self.release("modules/speech.md", "## Speech\n\nPrerelease rule.\n", "9.0.0", "v9.0.0-rc.1")
        before = self.snapshot()
        result = self.cli("prepare", 0)
        self.assertEqual(result["new_version"], "0.2.0")
        self.assertEqual(result["rule_files"], [])
        self.assertEqual(result["procedural_files"], ["workflows/update.md"])
        self.assertEqual(self.snapshot(), before)

    def test_local_divergence_and_metadata_conflict(self):
        self.release()
        original = self.baseline.read_bytes()
        self.baseline.write_bytes(original + b"Local instruction.")
        self.assertIn("diverges", self.cli("prepare", 20)["message"])
        self.assertTrue(self.baseline.read_bytes().endswith(b"Local instruction."))
        self.baseline.write_bytes(original)
        line = "\n## Engineering standard\n- Source — {}, version 0.1.0, commit {}.\n"
        write(self.project, "AGENTS.md", line.format(self.source, self.base))
        self.assertIn("disagrees", self.cli("preview", 20)["message"])
        write(self.project, "AGENTS.md", line.format(self.source, self.old))
        self.assertIn("Remove the matching", self.cli("prepare", 20)["message"])

    def test_bad_source_pin_missing_module_and_unknown_builder(self):
        self.configure(source="https://someone:credential@example.test/owner/repo")
        bad_source = self.cli("check", 20)["message"]
        self.assertIn("credential-free HTTPS Git URL", bad_source)
        self.assertNotIn("someone:credential", bad_source)
        self.configure(pin="abc")
        self.assertIn("full lowercase", self.cli("check", 20)["message"])
        self.configure(pin="f" * 40)
        self.assertIn("fetch failed", self.cli("check", 30)["message"])
        self.configure()
        self.release("modules/react.md", None)
        self.assertIn("modules/react.md", self.cli("prepare", 20)["message"])
        write(self.source, "modules/react.md", "## React\n\nSelected rule.\n")
        self.release("tools/bundle.py", "raise SystemExit('do not run candidate code')\n", "0.3.0")
        self.assertIn("Unsupported bundle format", self.cli("prepare", 20)["message"])

    def test_path_escape_and_symlink_are_rejected(self):
        self.configure(baseline="../outside.md")
        self.assertIn("Unsafe consumer path", self.cli("check", 20)["message"])
        outside = self.work / "outside.md"
        outside.write_bytes(self.baseline.read_bytes())
        self.configure()
        self.baseline.unlink()
        try:
            self.baseline.symlink_to(outside)
        except OSError as error:
            if getattr(error, "winerror", None) != 1314:
                raise
            # Windows can restrict symlink creation. Exercise the guard and
            # verify a real directory escape through an unprivileged junction.
            with patch.object(Path, "is_symlink", return_value=True):
                with self.assertRaisesRegex(update.Conflict, "Symlinks"):
                    update.safe_path(self.project, "docs/baseline.md")
            junction = self.project / "linked"
            subprocess.run(["cmd.exe", "/d", "/c", "mklink", "/J", str(junction),
                            str(self.work)], check=True, capture_output=True)
            try:
                self.configure(baseline="linked/outside.md")
                self.assertIn("outside the checkout", self.cli("prepare", 20)["message"])
                self.assertTrue(outside.exists())
            finally:
                junction.rmdir()
            return
        self.assertIn("Symlinks", self.cli("prepare", 20)["message"])
        self.assertTrue(outside.exists())

    def test_interrupted_preparation_recovers_even_after_a_partial_write(self):
        self.release()
        before = self.snapshot()
        _, changes = update.evaluate(self.project, "prepare")
        folder = update.journal_path(self.project)
        original_replace = update.replace

        def interrupted(path, content, scratch):
            if path == self.manifest:
                raise SystemExit("Simulated abrupt termination")
            original_replace(path, content, scratch)

        with patch.object(update, "replace", side_effect=interrupted), self.assertRaises(SystemExit):
            update.prepare(self.project, folder, changes)
        self.assertNotEqual(self.baseline.read_bytes(), before[1])
        self.assertEqual(self.manifest.read_bytes(), before[2])
        (folder / "staged-interrupted").write_text("abandoned staged bytes")
        self.cli("check", 20)
        self.cli("recover", 0)
        self.assertEqual(self.snapshot(), before)
        self.assertFalse(folder.exists())

    def test_write_failure_rolls_back_and_does_not_discard_subsequent_edits(self):
        self.release()
        before = self.snapshot()
        _, changes = update.evaluate(self.project, "prepare")
        folder = update.journal_path(self.project)
        original_replace = update.replace

        def failed(path, content, scratch):
            if path == self.manifest:
                raise OSError("Fixture write failure")
            original_replace(path, content, scratch)

        with patch.object(update, "replace", side_effect=failed), self.assertRaises(OSError):
            update.prepare(self.project, folder, changes)
        self.assertFalse(folder.exists())
        self.assertEqual(self.snapshot(), before)

        def edited(path, content, scratch):
            if path == self.manifest:
                self.baseline.write_bytes(b"Human edits.")
                raise OSError("Fixture write failure after concurrent edit")
            original_replace(path, content, scratch)

        with patch.object(update, "replace", side_effect=edited), self.assertRaises(update.Conflict):
            update.prepare(self.project, folder, changes)
        self.cli("recover", 20)
        self.assertEqual(self.baseline.read_bytes(), b"Human edits.")

    def test_automation_opt_out_and_notify(self):
        self.release()
        self.manifest.unlink()
        self.assertEqual(self.cli("check", 0, "--automated")["mode"], "disabled")
        self.configure(mode="disabled")
        with patch.object(update, "revision", side_effect=AssertionError("must not fetch")):
            self.assertEqual(update.evaluate(self.project, "check", automated=True)[0]["mode"], "disabled")
        self.configure(mode="notify")
        self.assertEqual(self.cli("check", 10, "--automated")["mode"], "notify")
        output = self.work / "notify.json"
        result = update.run(SimpleNamespace(project=self.project, action="proposal", target=None,
                            allowed_source=None, automated=True, proposal_file=output))
        self.assertNotIn("proposal_written", result)
        self.assertFalse(output.exists())
        self.assertIn("trusted HTTPS source",
                      self.cli("check", 20, "--automated", "--allowed-source",
                               "https://example.test/owner/repository")["message"])

    def proposal(self, name):
        output = self.work / name
        result = update.run(SimpleNamespace(project=self.project, action="proposal", target=None,
                            allowed_source=None, automated=True, proposal_file=output))
        self.assertTrue(result["proposal_written"])
        return update.read_json(output.read_bytes())

    def test_proposal_update_deduplicates_and_protects_human_changes(self):
        self.baseline.write_bytes(update.normalize(self.baseline.read_bytes()))
        self.base = commit(self.project)
        first = self.release()
        before = self.snapshot()
        plan = self.proposal("first.json")
        expected, files, result = publish_update.load_plan(self.project, plan, self.base)
        adapter = FakeGitHub(self.base, expected)
        self.assertEqual(self.snapshot(), before)
        published = publish_update.publish(adapter, "main", self.base, expected, files, result)
        self.assertIn(first, adapter.prs[0]["body"])
        adapter.prs[0]["body"] += "\nHuman review notes."
        self.assertEqual(publish_update.publish(adapter, "main", self.base, expected, files, result), published)
        self.assertEqual((adapter.opens, adapter.appends), (1, 1))
        second = self.release(text="## Core\n\n### Rules\n\nSecond rule.\n", version="0.3.0")
        plan = self.proposal("second.json")
        expected, files, result = publish_update.load_plan(self.project, plan, self.base)
        self.assertEqual(publish_update.publish(adapter, "main", self.base, expected, files, result), published)
        self.assertEqual((adapter.opens, adapter.appends), (1, 2))
        self.assertIn(second, adapter.commits[adapter.tip]["commit"]["message"])
        self.assertIn("Human review notes.", adapter.prs[0]["body"])
        adapter.commits[adapter.tip]["author"]["login"] = "human"
        with self.assertRaises(update.Conflict):
            publish_update.publish(adapter, "main", self.base, expected, files, result)
        self.assertEqual((adapter.opens, adapter.appends), (1, 2))
        tampered = copy.deepcopy(plan)
        tampered["files"][0]["path"] = "AGENTS.md"
        with self.assertRaises(update.Conflict):
            publish_update.load_plan(self.project, tampered, self.base)
