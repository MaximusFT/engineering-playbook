# Opt in to pinned update automation

The [manual Markdown workflow](update.md) remains valid. Automation manages one consumer Git checkout and does not change project code or instructions. Use Python 3.9+, Git with SHA-1 support, and a reviewed copy of the tools. GitHub CLI is required only by the GitHub publisher.

## Configuration and migration

Copy and fill [playbook-update.json](../templates/playbook-update.json) in the consumer root. The sample SHA refers to the upstream playbook, not the consumer; use the project's actual recorded pin and verify the existing baseline before changing the snippet.

| Key | Schema 1 |
| --- | --- |
| `schema` | Integer `1`. Unknown fields or versions are rejected. |
| `source` | Credential-free HTTPS Git URL, or absolute local Git directory for local use. |
| `pin`, `version` | Authoritative 40-character lowercase commit SHA-1 and stable `X.Y.Z` matching its `VERSION`. |
| `modules`, `baseline` | Selected module names (core is implicit) and a dedicated consumer-relative Markdown file; no symlinks or dot segments. |
| `mode` | `disabled` is manual, `notify` produces a workflow check summary, `pull-request` also prepares a single draft when selected rules change. |
| `target_policy` | `stable-tag`: choose the highest `vX.Y.Z` Git tag by numeric version, ignore prerelease tags, peel annotated tags, and fetch that exact commit. Its `VERSION` must match the tag and be newer to trigger an update; use `--target` for rollback. Tags should be reviewed and protected from retargeting. |
| `instructions` | List of applicable instruction paths to scan for the legacy Source line (root `AGENTS.md` is also scanned). |

Replace `- Source — <URL>, version <version>, commit <SHA>.` under `## Engineering standard` with an authoritative link to `playbook-update.json`. Keep baseline link, module-to-path mappings, exceptions, commands and permissions. The tool rejects disagreement between the old line and the manifest; remove even a matching mirror before repinning. Do not create private pin aliases elsewhere. The tool checks the standard snippet on disk, not arbitrary alternate sources or workspace policy.

## Local commands and result contract

Run from the consumer or set `--project`. `update.py` can live outside the consumer in a checkout of a trusted tool revision. Set `TOOL` to its absolute path. Replace `OLD_SHA` with the manifest pin captured before updating.

```sh
python3 -B "$TOOL" check
python3 -B "$TOOL" preview
python3 -B "$TOOL" prepare
python3 -B "$TOOL" check
python3 -B "$TOOL" preview --target "$OLD_SHA"
python3 -B "$TOOL" prepare --target "$OLD_SHA"
```

`check` and `preview` do not write to the consumer; `preview` includes a unified `diff` field when an update applies. `prepare` requires an explicit command and updates only the baseline and manifest, without committing, regardless of the automation mode. `--target` accepts a full immutable commit SHA, including an older release; it never resolves a moving branch. Capture stdout as one JSON object and handle exit codes explicitly (not simply `&&` between commands).

| Exit | `status` | Meaning |
| --- | --- | --- |
| 0 | `current` | No selected-rule change; automated checks also use this result for disabled or absent configuration, with an explicit reason. |
| 10 | `available` | Selected rules changed; `prepared: true` indicates successful local preparation, or `proposal_written: true` indicates a staged publication artifact. |
| 20 | `conflict` | Invalid metadata, local divergence, missing modules, unsupported format, busy transaction or unsafe paths; manual reconciliation needed. |
| 30 | `error` | Unavailable history or stable tag, Git or filesystem failure; diagnose access/recover before retrying. |

Successful evaluations include `old_sha`, `new_sha`, versions, `rule_files`, `procedural_files`, `checks` and `review_questions`. The tool reproduces the old bundle, compares local content allowing line-ending differences, and compares selected rules to the target. Header version changes and unrelated modules do not trigger repinning. The separate procedure list (shared guides and templates) is advisory even when rules are unchanged. Review the rule diff against local exceptions and stronger controls; a bundle comparison cannot adjudicate them.

Use a clean branch and avoid concurrent edits to managed files. `prepare` journals the old bytes in the checkout's Git metadata, replaces files separately, verifies the result, and restores both files on a handled interruption. If killed, wait for the process to stop and run `python3 -B "$TOOL" recover`; it rolls back the transaction only if both files are still in their expected before/after states. It is not a database transaction or a guarantee against power loss. If manual edits intervene, reconcile the journal without overwriting them. Any repeated completed preparation is a no-op. For old history Git cannot fetch, obtain a trusted clone that contains the old ref and retry or use the manual workflow; for unknown formats, rebuild in a disposable checkout with reviewed revision-specific tooling and reconcile unchanged project rules before repinning. Never use candidate scripts in the publication context.

## GitHub Actions installation

1. Select and review a full playbook SHA. Vendor `tools/update.py` and `tools/publish_update.py` from that SHA into the consumer's `.github/playbook-tools/` in a reviewed commit. Record the tooling revision in local instructions separately from the mutable rules pin. Review changes to installation files and this workflow like other privileged code. Keep candidate files out of executable paths.
2. Copy the [inactive workflow template](../templates/playbook-update.yml) to the consumer's `.github/workflows/playbook-update.yml`. Set `PLAYBOOK_SOURCE` to the exact approved HTTPS URL. The read-only job runs only from the default branch and uses the tools in that immutable consumer revision. It accesses the upstream source as data, never checks out or runs candidate code, and uploads a proposal only in `pull-request` mode. The write job has no upstream token and uses the same reviewed tooling and its own run's artifact. The template targets github.com and GitHub-hosted Ubuntu runners.
3. For a private source, use a short-lived read-only token with access only to that source (`contents: read` for a fine-grained token), provided as the consumer Actions secret `PLAYBOOK_SOURCE_TOKEN`. Only enable this for your trusted GitHub HTTPS source; the credential is scoped to the exact URL and redirects are disabled. Do not put it in the URL, manifest, logs or artifacts. CLI users can instead configure an approved Git credential helper locally.
4. Start with `notify` and `workflow_dispatch`; remove the `schedule:` block until scheduling is approved. The sample cron is weekly at 06:23 UTC on Mondays, subject to GitHub scheduling and repository policy. The run summary is the notification; no external service is configured. Use `disabled` or remove the manifest to stop evaluations, and disable/remove the workflow to stop the schedule itself.
5. If the owner opts into `pull-request`, allow GitHub Actions to create PRs in repository settings. The publication job uses only `contents: write` and `pull-requests: write`; protections may still reject branch or PR operations. Arrange approved CI separately: events produced by `GITHUB_TOKEN` may not run ordinary PR workflows without approval or a separate authorized trigger. Do not bypass required checks. Adapt the draft description to local PR requirements before enabling this mode; the template's summary distinguishes reproducibility checks from unrun project checks. There is no auto-merge.

The publisher uses a reserved branch `automation/playbook-update` and a single draft. It appends a GitHub-signed bot commit with an expected-head check, retaining prior commits, draft text, and comments. The newest bot commit carries the new SHAs, impact and review questions. It stops on unverified history, human branch edits, a non-draft PR, conflicting base changes, or a closed proposal whose old branch remains; review and remove a finished automation branch manually or enable repository cleanup after merges if approved. An unchanged rerun does not issue another commit or PR. Action syntax was validated with actionlint, and draft creation, duplication and refresh were exercised with a fake adapter; GitHub permissions, bot identity and signing, private-source authentication, scheduled execution and consumer CI still require the approved pilot.

## Pilot one project and roll back

Pick a consumer with a clean reproducible pin and one active profile. Start with a local preview and `notify` by manual dispatch; compare the result to the old/new selected documents and preserve all local gates. After approving PR automation, watch a manual run produce/update one draft, review the baseline and pin together, verify consumer checks separately and merge only when the owner approves. Record the prior pin. For rollback before merge, close the draft; after merge, disable automation if needed, preview and prepare `--target "$OLD_SHA"`, and review the two-file rollback with local gates. Do not roll back unrelated changes or automatically roll forward again. Expand or add the schedule only after this pilot has been reviewed.
