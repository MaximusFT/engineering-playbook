"""Publish a trusted playbook proposal as a draft GitHub pull request."""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import quote, urlencode

from update import MANIFEST, SHA, Conflict, OperationalError, config, matches, read_json, safe_path


BRANCH = "automation/playbook-update"
TITLE = "Update Engineering Playbook baseline"
MARKER = "Engineering Playbook automation v1"
BOT = "github-actions[bot]"
MAX_COMMITS = 50
COMMIT = """
mutation($input: CreateCommitOnBranchInput!) {
  createCommitOnBranch(input: $input) { commit { oid } }
}
"""


class GitHub:
    def __init__(self, repository):
        if not matches(re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"), repository):
            raise Conflict("Expected a GitHub owner/repository name.")
        self.repository = repository

    def api(self, endpoint, payload=None, missing_ok=False):
        command = ["gh", "api", "--hostname", "github.com", endpoint]
        if payload is not None:
            command += ["--method", "POST", "--input", "-"]
        try:
            result = subprocess.run(command, input=None if payload is None else json.dumps(payload),
                                    text=True, capture_output=True, timeout=60)
        except subprocess.TimeoutExpired:
            raise OperationalError("GitHub API request timed out.") from None
        if result.returncode:
            if missing_ok and "(HTTP 404)" in result.stderr:
                return None
            raise OperationalError("GitHub API request failed; check token, workflow and branch settings.")
        return json.loads(result.stdout)

    def repo(self, endpoint="", **kwargs):
        return self.api(f"repos/{self.repository}{endpoint}", **kwargs)

    def head(self, branch):
        ref = self.repo(f"/git/ref/heads/{quote(branch, safe='/')}", missing_ok=True)
        return None if ref is None else ref["object"]["sha"]

    def proposals(self):
        owner = self.repository.split("/")[0]
        return self.repo("/pulls?" + urlencode({"head": f"{owner}:{BRANCH}", "state": "all",
                                                "per_page": 100}))

    def compare(self, base, head):
        return self.repo(f"/compare/{base}...{head}")

    def commit(self, sha):
        return self.repo(f"/commits/{sha}")

    def blob(self, sha, path):
        file = self.repo(f"/contents/{quote(path, safe='/')}?ref={sha}")
        if file["type"] != "file" or file["encoding"] != "base64":
            raise Conflict("Could not verify managed file bytes at the proposal branch.")
        return base64.b64decode(file["content"])

    def create_branch(self, base):
        self.repo("/git/refs", payload={"ref": f"refs/heads/{BRANCH}", "sha": base})

    def append(self, head, files, body):
        response = self.api("graphql", {"query": COMMIT, "variables": {"input": {
            "branch": {"repositoryNameWithOwner": self.repository, "branchName": BRANCH},
            "expectedHeadOid": head, "message": {"headline": TITLE, "body": f"{MARKER}\n\n{body}"},
            "fileChanges": {"additions": [{"path": path, "contents": base64.b64encode(data).decode()}
                                          for path, data in files.items()]},
        }}})
        if response.get("errors") or not response.get("data", {}).get("createCommitOnBranch"):
            raise OperationalError("GitHub refused the commit or the proposal head changed; rerun safely.")
        return response["data"]["createCommitOnBranch"]["commit"]["oid"]

    def open_draft(self, base_branch, body):
        return self.repo("/pulls", payload={"title": TITLE, "head": BRANCH, "base": base_branch,
                                            "body": body, "draft": True})["html_url"]


def digest(content):
    return hashlib.sha256(content).hexdigest()


def load_plan(root, plan, base_sha):
    if plan["schema"] != 1 or plan["base_sha"] != base_sha or not matches(SHA, base_sha):
        raise Conflict("Proposal does not match the trusted consumer revision.")
    previous_bytes = safe_path(root, MANIFEST).read_bytes()
    previous = read_json(previous_bytes)
    baseline, _ = config(previous, root)
    expected = {baseline.relative_to(root).as_posix(): baseline.read_bytes(), MANIFEST: previous_bytes}
    if previous["mode"] != "pull-request" or plan["result"]["mode"] != "pull-request" \
            or plan["result"]["status"] != "available":
        raise Conflict("The reviewed consumer did not opt in to a pull request for this update.")
    rows = plan["files"]
    if len(rows) != len(expected) or {row["path"] for row in rows} != set(expected):
        raise Conflict("A proposal can only replace its dedicated baseline and manifest.")
    files = {}
    for row in rows:
        name = row["path"]
        if digest(expected[name]) != row["before_sha256"]:
            raise Conflict("Managed files changed since proposal evaluation.")
        files[name] = base64.b64decode(row["after_base64"], validate=True)
    replacement = read_json(files[MANIFEST])
    config(replacement, root)
    result = plan["result"]
    if result["old_sha"] != previous["pin"] or result["new_sha"] != replacement["pin"] \
            or result["old_version"] != previous["version"] \
            or result["new_version"] != replacement["version"] \
            or replacement != {**previous, "pin": result["new_sha"], "version": result["new_version"]}:
        raise Conflict("Proposal pin metadata disagrees with its evaluated update.")
    return expected, files, result


def summary(result):
    def items(values):
        return "\n".join(f"- {value}" for value in values) or "- None"

    return (f"Pin: `{result['old_sha']}` ({result['old_version']}) → "
            f"`{result['new_sha']}` ({result['new_version']})\n\n"
            f"### Selected rules\n{items(result['rule_files'])}\n\n"
            f"### Optional upstream procedures\n"
            f"{items(quote(path, safe='/') for path in result['procedural_files'])}\n\n"
            f"### Checks performed\n{items(result['checks'])}\n\n"
            f"### Review before merging\n{items(result['review_questions'])}")


def verify_branch(adapter, base_sha, head, expected):
    if head == base_sha:
        return {head}
    comparison = adapter.compare(base_sha, head)
    commits = comparison["commits"]
    if not 0 < comparison["ahead_by"] == len(commits) <= MAX_COMMITS:
        raise Conflict("Proposal history cannot be verified; review the automation branch manually.")
    fork = comparison["merge_base_commit"]["sha"]
    if any(adapter.blob(fork, name) != value for name, value in expected.items()):
        raise Conflict("Managed files changed on the base since this draft was started.")
    parent = fork
    seen = {fork}
    for item in commits:
        commit = adapter.commit(item["sha"])
        if (commit.get("author") or {}).get("login") != BOT \
                or not commit["commit"]["verification"]["verified"] \
                or commit["commit"]["message"].splitlines()[:3] != [TITLE, "", MARKER] \
                or [row["sha"] for row in commit["parents"]] != [parent] \
                or {row["filename"] for row in commit["files"]} - expected.keys() \
                or any(row["status"] != "modified" for row in commit["files"]):
            raise Conflict("The automation branch contains unrecognized changes; no writes made.")
        parent = commit["sha"]
        seen.add(parent)
    if parent != head:
        raise Conflict("Proposal head changed during verification.")
    return seen


def publish(adapter, base_branch, base_sha, expected, files, result):
    if adapter.head(base_branch) != base_sha:
        raise Conflict("The default branch moved; rerun from its new head.")
    proposals = adapter.proposals()
    active = [pr for pr in proposals if pr["state"] == "open"]
    head = adapter.head(BRANCH)
    if len(active) > 1 or (active and (
            head is None or active[0]["base"]["ref"] != base_branch
            or active[0]["head"]["sha"] != head or not active[0]["draft"])):
        raise Conflict("An existing proposal needs human review; no writes made.")
    if head is not None:
        seen = verify_branch(adapter, base_sha, head, expected)
        if not active and any(pr["state"] == "closed" and pr["head"]["sha"] in seen for pr in proposals):
            raise Conflict("Previous proposal was closed; review and remove its old branch before retrying.")
    if adapter.head(base_branch) != base_sha:
        raise Conflict("The default branch moved during verification; rerun from its new head.")
    if head is None:
        adapter.create_branch(base_sha)
        head = base_sha
    details = summary(result)
    if any(adapter.blob(head, name) != content for name, content in files.items()):
        head = adapter.append(head, files, details)
    if active:
        return active[0]["html_url"]
    return adapter.open_draft(base_branch, details + "\n\nFor updates, see the newest automation commit. "
                              "The owner decides whether to merge.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposal", type=Path, required=True)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    args = parser.parse_args()
    try:
        if os.environ.get("GITHUB_SERVER_URL") != "https://github.com":
            raise Conflict("The supplied publisher supports github.com only.")
        base = os.environ["GITHUB_SHA"]
        branch = os.environ["PLAYBOOK_DEFAULT_BRANCH"]
        if os.environ["GITHUB_REF"] != f"refs/heads/{branch}" or not branch or branch == BRANCH:
            raise Conflict("Publication must run from the consumer's trusted default branch.")
        plan = read_json(args.proposal.read_bytes())
        expected, files, result = load_plan(args.project.resolve(), plan, base)
        url = publish(GitHub(os.environ["GITHUB_REPOSITORY"]), branch, base, expected, files, result)
    except (Conflict, OperationalError) as error:
        parser.exit(1, f"Update not published: {error}\n")
    except (KeyError, TypeError, ValueError, OSError):
        parser.exit(1, "Update not published: invalid proposal, environment or API response.\n")
    print(f"Draft proposal: {url}")


if __name__ == "__main__":
    main()
