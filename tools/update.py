"""Check, preview, or prepare a pinned playbook update in a consumer Git checkout."""
from dataclasses import dataclass
import argparse
import base64
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import tempfile


MANIFEST = "playbook-update.json"
SHA = re.compile(r"[0-9a-f]{40}")
VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
NAME = re.compile(r"[a-z][a-z0-9-]*")
SOURCE = re.compile(r"https://[A-Za-z0-9.-]+(?::[0-9]+)?(?:/[A-Za-z0-9_.-]+){2,}")
PATH_PART = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9_.-]*")
FORMAT_V1 = "080902a4d78d76e1229fa2541ea34311794b9b5f"
REVIEW = [
    "Do incoming rules conflict with stronger local policy, path mappings or exceptions?",
    "Which local gates apply? Consumer CI and human approval are still pending.",
]
EXIT = {"current": 0, "available": 10, "conflict": 20, "error": 30}


class Conflict(ValueError):
    pass


class OperationalError(ValueError):
    pass


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result


def read_json(data):
    return json.loads(data, object_pairs_hook=unique_object)


def json_bytes(data):
    return (json.dumps(data, indent=2, ensure_ascii=True) + "\n").encode()


def matches(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def safe_path(root, name):
    if not isinstance(name, str) or not all(
        PATH_PART.fullmatch(part)
        and not part.endswith(".")
        and not re.fullmatch(r"(?i:con|prn|aux|nul|com[0-9]|lpt[0-9])", part.split(".")[0])
        for part in name.split("/")
    ):
        raise Conflict("Unsafe consumer path; use ordinary relative paths without dot segments.")
    path = root
    for part in name.split("/"):
        path = path / part
        if path.is_symlink():
            raise Conflict("Symlinks are not supported in managed or instruction paths.")
    if not path.resolve().is_relative_to(root):
        raise Conflict("Consumer path resolves outside the checkout.")
    if path.exists() and not path.is_file():
        raise Conflict("Expected an ordinary file in the consumer checkout.")
    return path


def config(data, root, allowed_source=None):
    fields = {"schema", "source", "pin", "version", "modules", "baseline",
              "mode", "target_policy", "instructions"}
    if not isinstance(data, dict) or set(data) != fields or type(data["schema"]) is not int \
            or data["schema"] != 1:
        raise Conflict("Unsupported manifest schema; see workflows/automated-updates.md.")
    source = data["source"]
    if allowed_source is not None and (source != allowed_source or not matches(SOURCE, source)):
        raise Conflict("Manifest source does not match the trusted HTTPS source.")
    if not matches(SOURCE, source):
        if not isinstance(source, str) or not Path(source).is_absolute() or not Path(source).is_dir():
            raise Conflict("Use a credential-free HTTPS Git URL or an absolute local Git directory.")
    elif any(part in {".", ".."} for part in source.split("/")[3:]):
        raise Conflict("Dot segments are not allowed in source URLs.")
    if not matches(SHA, data["pin"]) or not matches(VERSION, data["version"]):
        raise Conflict("Manifest requires a full lowercase SHA-1 and a stable X.Y.Z version.")
    modules = data["modules"]
    if not isinstance(modules, list) or not all(matches(NAME, name) for name in modules) \
            or len(set(modules)) != len(modules):
        raise Conflict("Modules must be a list of unique lowercase names.")
    if data["mode"] not in ("disabled", "notify", "pull-request") \
            or data["target_policy"] != "stable-tag":
        raise Conflict("Invalid update mode or target policy.")
    baseline = safe_path(root, data["baseline"])
    instructions = data["instructions"]
    if not isinstance(instructions, list) or not all(isinstance(name, str) for name in instructions):
        raise Conflict("Instructions must list the local files checked for duplicate pin metadata.")
    inputs = [safe_path(root, name) for name in sorted({"AGENTS.md", *instructions})]
    if baseline.suffix != ".md" or baseline.name.casefold() in {"agents.md", "readme.md"} \
            or baseline.relative_to(root).parts[0].casefold() in {"tasks", "tools", "workflows"} \
            or any(str(path).casefold() == str(baseline).casefold() for path in inputs):
        raise Conflict("Choose a dedicated Markdown baseline, not project instructions or tooling.")
    return baseline, inputs


def git(cwd, *args):
    try:
        process = subprocess.run(
            ["git", "--no-pager", "-c", "protocol.allow=never", "-c", "protocol.file.allow=always",
             "-c", "protocol.https.allow=always", "-c", "http.followRedirects=false", *args],
            cwd=cwd, capture_output=True, timeout=90, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        )
    except subprocess.TimeoutExpired:
        raise OperationalError("Git timed out; check source availability.") from None
    if process.returncode:
        # Remote stderr may include credentials or arbitrary upstream text.
        operation = next(arg for arg in args if not arg.startswith("-"))
        raise OperationalError(f"Git {operation} failed; check source access, history or checkout.")
    return process.stdout


def revision(repo, source, sha):
    git(repo, "fetch", "--quiet", "--no-tags", "--depth=1", "--", source, sha)
    if git(repo, "cat-file", "-t", sha).strip() != b"commit":
        raise Conflict("The pinned or target SHA must name a commit, not a tag or a tree.")


def stable_release(repo, source):
    tags = git(repo, "ls-remote", "--tags", "--", source).decode().splitlines()
    releases = {}
    for line in tags:
        sha, ref = line.split("\t", 1)
        match = re.fullmatch(r"refs/tags/v([0-9.]+)(\^\{\})?", ref)
        if not match or not matches(VERSION, match[1]) or not matches(SHA, sha):
            continue
        version = tuple(map(int, match[1].split(".")))
        if match[2] or version not in releases:
            releases[version] = (sha, match[1])
    if not releases:
        raise OperationalError("No stable vX.Y.Z tag found; publish a reviewed tag or use --target.")
    return releases[max(releases)]


def blob(repo, sha, name, required=True):
    entry = git(repo, "ls-tree", "-z", sha, "--", name)
    if not entry and not required:
        return None
    match = re.fullmatch(rb"100(?:644|755) blob ([0-9a-f]{40})\t[^\0]+\0", entry)
    if not match:
        raise Conflict(f"Missing or unsupported upstream file: {name}; use a reviewed manual update.")
    return match[1].decode()


def normalize(data):
    return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def bundle(repo, sha, modules):
    # Identify formats from known builder blobs; never run code from another revision.
    if blob(repo, sha, "tools/bundle.py", required=False) != FORMAT_V1:
        raise Conflict("Unsupported bundle format; rebuild at the recorded SHA in a disposable "
                       "checkout using reviewed tooling and follow the manual update workflow.")

    def read(name):
        return normalize(git(repo, "cat-file", "blob", blob(repo, sha, name))).decode().strip()

    version = read("VERSION")
    if not matches(VERSION, version):
        raise Conflict("Upstream VERSION is not a supported stable version.")
    names = sorted(modules)
    files = ["core/base.md", *(f"modules/{name}.md" for name in names)]
    sections = {name: read(name) for name in files}
    if any(not content.startswith("## ") for content in sections.values()):
        raise Conflict("Upstream rules do not use the supported section format.")
    parts = ["# Engineering Playbook", f"Version {version} · {' + '.join(['core', *names])}",
             *sections.values()]
    return version, ("\n\n".join(parts) + "\n").encode(), sections


def check_mirrors(data, inputs):
    found = False
    for path in inputs:
        if not path.exists():
            continue
        in_engineering = False
        for line in path.read_text(encoding="utf-8").splitlines():
            if re.match(r"^#{1,2} ", line):
                in_engineering = line.strip() == "## Engineering standard"
            if not in_engineering or not re.match(r"^\s*-\s+Source\s+[—-]", line):
                continue
            match = re.fullmatch(r"\s*-\s+Source\s+[—-]\s+(.+), version ([^,]+), commit ([^.]+)\.\s*", line)
            if not match or match.groups() != (data["source"], data["version"], data["pin"]):
                raise Conflict("The instruction source metadata disagrees with the manifest.")
            found = True
    return found


def diff(before, after, name):
    return "".join(difflib.unified_diff(
        before.decode().splitlines(keepends=True), after.decode().splitlines(keepends=True),
        f"a/{name}", f"b/{name}",
    ))


@dataclass(frozen=True)
class Change:
    path: Path
    before: bytes
    after: bytes

    def export(self, root):
        return {
            "path": self.path.relative_to(root).as_posix(),
            "before_sha256": hashlib.sha256(self.before).hexdigest(),
            "after_base64": base64.b64encode(self.after).decode(),
        }


def evaluate(root, operation, target=None, allowed_source=None, automated=False):
    manifest = safe_path(root, MANIFEST)
    if not manifest.exists() and automated:
        return {"status": "current", "mode": "disabled", "message": "No manifest; manual updates only."}, []
    original = manifest.read_bytes()
    data = read_json(original)
    baseline, inputs = config(data, root, allowed_source)
    if automated and data["mode"] == "disabled":
        return {"status": "current", "mode": "disabled", "message": "Automation is disabled."}, []
    result = {"mode": data["mode"], "old_sha": data["pin"], "old_version": data["version"]}
    legacy = check_mirrors(data, inputs)
    local = baseline.read_bytes()
    with tempfile.TemporaryDirectory(prefix="playbook-source-") as scratch:
        repo = Path(scratch)
        git(repo, "init", "--quiet", "--object-format=sha1")
        revision(repo, data["source"], data["pin"])
        old_version, old, old_sections = bundle(repo, data["pin"], data["modules"])
        if old_version != data["version"]:
            raise Conflict("Manifest version disagrees with VERSION at the old pin.")
        if normalize(local) != old:
            raise Conflict("Local baseline diverges from the old bundle; reconcile local rules manually.")
        if target is not None:
            if not matches(SHA, target):
                raise Conflict("--target requires a full lowercase commit SHA.")
            expected_version = None
        else:
            target, expected_version = stable_release(repo, data["source"])
        if target != data["pin"]:
            revision(repo, data["source"], target)
        version, updated, sections = bundle(repo, target, data["modules"])
        if expected_version is not None and version != expected_version:
            raise Conflict("Stable tag disagrees with VERSION at the target commit.")
        procedures = git(repo, "diff", "--name-only", "-z", data["pin"], target, "--",
                         "workflows", "templates", "README.md", "AGENTS.md").decode().split("\0")
    relevant = [name for name in sections if sections[name] != old_sections[name]]
    result.update(
        status="available" if relevant else "current", new_sha=target, new_version=version,
        rule_files=relevant, procedural_files=sorted(filter(None, procedures)),
        checks=["Old pin reproduced; local baseline matches (line endings normalized).",
                "Target rules reproduced with trusted format v1."], review_questions=REVIEW,
    )
    if target != data["pin"] and expected_version is not None \
            and tuple(map(int, version.split("."))) <= tuple(map(int, old_version.split("."))):
        result.update(status="current", message="No newer stable release; use --target for an explicit repin.")
        return result, []
    if not relevant:
        result["message"] = "No selected rule changes; no repin (procedures are optional)."
        return result, []
    if legacy:
        raise Conflict("Remove the matching legacy pin mirror before updating; keep only the manifest pointer.")
    replacement = json_bytes({**data, "pin": target, "version": version})
    changes = [Change(baseline, local, updated), Change(manifest, original, replacement)]
    if operation == "preview":
        result["diff"] = diff(old, updated, data["baseline"]) + diff(original, replacement, MANIFEST)
    return result, changes


def replace(path, content, folder):
    with tempfile.NamedTemporaryFile(dir=folder, prefix="staged-", delete=False) as handle:
        staged = Path(handle.name)
        try:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
            if path.exists():
                staged.chmod(stat.S_IMODE(path.stat().st_mode))
            handle.close()
            os.replace(staged, path)
        finally:
            staged.unlink(missing_ok=True)


def journal_path(root):
    top = Path(os.fsdecode(git(root, "rev-parse", "--show-toplevel")).rstrip("\n")).resolve()
    if top != root:
        raise Conflict("Run from the consumer Git root or pass it with --project.")
    git_dir = Path(os.fsdecode(git(root, "rev-parse", "--absolute-git-dir")).rstrip("\n"))
    return git_dir / "playbook-update.transaction"


def clear_journal(folder):
    for staged in folder.glob("staged-*"):
        staged.unlink()
    (folder / "before.json").unlink(missing_ok=True)
    folder.rmdir()


def recover(root, folder):
    pending = folder / "before.json"
    if not pending.exists():
        clear_journal(folder)
        return
    rows = read_json(pending.read_bytes())
    changes = []
    for row in rows:
        path = safe_path(root, row["path"])
        original = base64.b64decode(row["before_base64"], validate=True)
        content = path.read_bytes()
        if content != original and hashlib.sha256(content).hexdigest() != row["after_sha256"]:
            raise Conflict("An interrupted update has subsequent edits; reconcile the journal manually.")
        changes.append(Change(path, content, original))
    for item in changes:
        if item.before != item.after:
            replace(item.path, item.after, folder)
    clear_journal(folder)


def prepare(root, folder, changes):
    try:
        folder.mkdir()
    except FileExistsError:
        raise Conflict("An update is active or interrupted; use recover after it has stopped.") from None
    try:
        for item in changes:
            if safe_path(root, item.path.relative_to(root).as_posix()).read_bytes() != item.before:
                raise Conflict("Managed files changed during evaluation; rerun preview.")
            if item.path.parent.stat().st_dev != folder.stat().st_dev:
                raise Conflict("Managed files and Git metadata must be on the same filesystem.")
        rows = [{"path": item.path.relative_to(root).as_posix(),
                 "before_base64": base64.b64encode(item.before).decode(),
                 "after_sha256": hashlib.sha256(item.after).hexdigest()} for item in changes]
        replace(folder / "before.json", json_bytes(rows), folder)
        for item in changes:
            replace(item.path, item.after, folder)
        if any(item.path.read_bytes() != item.after for item in changes):
            raise OperationalError("Prepared files did not match the reproduced update.")
    except (OSError, ValueError, KeyboardInterrupt):
        recover(root, folder)
        raise
    clear_journal(folder)


def run(args):
    root = args.project.resolve()
    if args.action == "recover":
        folder = journal_path(root)
        if folder.exists():
            recover(root, folder)
        return {"status": "current", "message": "No interrupted update remains."}
    folder = journal_path(root)
    if folder.exists():
        raise Conflict("An update is active or interrupted; use recover after it has stopped.")
    result, changes = evaluate(root, args.action, args.target, args.allowed_source, args.automated)
    if args.action == "prepare" and changes:
        prepare(root, folder, changes)
        result["prepared"] = True
    if args.action == "proposal" and changes and result["mode"] == "pull-request":
        output = args.proposal_file.resolve()
        if output.is_relative_to(root):
            raise Conflict("Proposal output must be outside the consumer.")
        head = git(root, "rev-parse", "HEAD").decode().strip()
        for item in changes:
            name = item.path.relative_to(root).as_posix()
            if git(root, "cat-file", "blob", blob(root, head, name)) != item.before:
                raise Conflict("Publication requires each managed file to match the reviewed consumer HEAD.")
        with output.open("xb") as handle:
            handle.write(json_bytes({"schema": 1, "base_sha": head, "result": result,
                                     "files": [item.export(root) for item in changes]}))
        result["proposal_written"] = True
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "preview", "prepare", "recover", "proposal"])
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--target", help="Full target commit SHA; default: highest stable tag.")
    parser.add_argument("--automated", action="store_true")
    parser.add_argument("--allowed-source", help="Require this trusted HTTPS upstream source.")
    parser.add_argument("--proposal-file", type=Path)
    args = parser.parse_args()
    if args.action == "proposal" and not (args.automated and args.allowed_source and args.proposal_file):
        parser.error("proposal requires --automated, --allowed-source and --proposal-file")
    if args.automated and args.action in {"prepare", "recover"}:
        parser.error("Automation must use a read-only action or export a proposal.")
    try:
        result = run(args)
    except Conflict as error:
        result = {"status": "conflict", "message": str(error)}
    except OperationalError as error:
        result = {"status": "error", "message": str(error)}
    except (UnicodeError, ValueError):
        result = {"status": "conflict", "message": "Invalid JSON or unsupported text encoding."}
    except OSError as error:
        result = {"status": "error", "message": f"Filesystem operation failed: {error.strerror}"}
    except KeyboardInterrupt:
        result = {"status": "error", "message": "Update interrupted; use recover if a journal remains."}
    print(json.dumps(result, ensure_ascii=True))
    return EXIT[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main())
