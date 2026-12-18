# Implement six improvements to Engineering Playbook

**Assignment for the implementing agent** — Implement all six stages in [MaximusFT/engineering-playbook](https://github.com/MaximusFT/engineering-playbook). Start with stage 1 and continue through verification and delivery. A plan alone is insufficient. This file is a work order for this task only. Exclude it from application bundles.

## Start here

1. Use a current checkout of the target repository. Verify the remote, branch, revision, working tree and applicable instructions. Preserve unrelated work. Read [AGENTS.md](../AGENTS.md), [README](../README.md), [core](../core/base.md), [project snippet](../templates/project.md), [examples](../examples/projects.md), the affected workflows, bundle tool and tests. The brief was prepared against `b6f87a9`. Reconcile later changes without reverting them.
2. Keep repository content and commits in English. Report to the owner in Russian. Follow the active workspace's permissions and Git rules. Use separate reviewable changes for each stage. If an external operation is blocked, finish independent local work and report what remains.
3. Keep the existing Markdown-only workflow and pinned offline baseline working. Put short universal rules in core, occasional procedures in workflows and reusable forms in templates. Make the relevant procedures discoverable by intent in AGENTS.md, README and the consuming project snippet. Explain which files are available offline and how to locate optional upstream material at a reviewed revision.
4. Work only in this repository and disposable test fixtures. Do not onboard live projects, enable schedules, open live PRs, publish releases, change VERSION or modify external services as part of this assignment. Keep project-specific choices local. Use fictional examples.

**Out of scope** — A shared product documentation repository, synchronization of product specs across repositories, a new architecture language, catalog integration, architecture tooling installation or changes to any other repository. Existing project references may be used as opaque links or IDs. No specific architecture tool is required.

## 1. Standardize project documentation

Create a short guide and reusable templates for a documentation index, product overview, architecture overview, roadmap, architecture decision record (ADR) and contract reference. Stage 2 supplies the feature spec. Describe when each artifact earns its upkeep, the question it answers, its authoritative source and what triggers review. Include an ADR procedure covering context, alternatives, consequences, status and supersession. Preserve historical decisions and link replacements.

Support a small tool with a README and local instructions as well as a larger application with separate documents. Show how to reuse an existing tracker, schema or generated catalog by reference. Keep current design, decision history, planned work and generated engineering rules distinct. Avoid copies of contract definitions and mandatory empty directories.

**Acceptance** — Extend both profiles in `examples/projects.md`. A new agent can locate the current behavior, owner, relevant contract, decision rationale and verification command where applicable. Demonstrate how to adopt the guide without moving existing documentation or adding a roadmap to the small tool.

## 2. Make Markdown specifications usable across sessions

Add a spec template and authoring workflow. Use it for ambiguous, high-impact or coordinated work. Keep a goal and a focused check sufficient for small, clear tasks. Reuse an adequate existing ticket or spec.

- Capture goal, scope and exclusions, agreed behavior, constraints, affected components and contracts, dependencies, failure cases, acceptance criteria with checks, and rollout or recovery when relevant.
- Group open decisions in one editable section. Give each a stable ID, options, trade-offs, recommendation, owner and space for a free-form answer. Let the owner answer in any order. Keep recommendations and confirmed decisions distinct.
- Define draft, approval, implementation and verification states. Record approval evidence and the agreed revision. Silence and unchecked suggestions confer no approval. On resumption, re-read edits, reconcile contradictions, identify affected criteria and reopen only decisions invalidated by material changes. Continue unaffected work.

**Acceptance** — Show a worked example with two questions answered out of order, one unresolved dependency and a later change to an approved requirement. A fresh agent can identify what to implement now, what is blocked and how to verify each criterion without chat history.

## 3. Automate updates for opted-in projects

Deliver working tooling, tests, operator instructions and an opt-in scheduled and manually triggerable GitHub Actions **template for a consuming repository**. Keep the template outside active workflows here. Provide a provider-independent local command. Prefer Python 3.9+ standard library and a versioned JSON manifest unless there is a clear reason to add dependencies.

1. Define and validate a machine-readable project configuration for source, pinned full commit SHA, release version, selected modules, baseline path, update mode and target policy. Use one authoritative pin. Explain migration from the current snippet, preserve path mappings and exceptions, and detect disagreement with any mirrored metadata. Existing projects remain manual until explicitly configured.
2. Provide a read-only check, a diff preview and an explicit operation to prepare the update. Document commands, machine-readable results and distinct outcomes for current, available, conflict and operational failure. Resolve a stable release once to an immutable SHA. Support an explicit target SHA for tests and rollback. Never silently fall back to a moving branch.
3. Implement the three-way comparison in [update.md](../workflows/update.md). Reproduce the old bundle, compare it with local content allowing line-ending differences, then compare old and target rules for the selected profile. Ignore version-only noise when deciding relevance. Report procedural changes separately when relevant. Stop safely on local edits, unavailable history, unsupported formats, missing modules, unsafe paths or conflicting metadata. Surface local policy questions for human review.
4. Preserve unrelated files, project commands and stronger local rules. Prepare baseline and metadata together, verify reproducibility and recover from partial failure. A repeated run must produce no extra change. Document rollback using the old SHA.
5. Support notification through a visible check summary and automatic PR preparation for opted-in projects. Default automated adoption to a reviewable PR. Update one existing proposal per target project without overwriting human changes. Include old/new SHAs, relevant changes, checks and review questions. Leave merging to the owner. Defer auto-merge until a separate approval policy exists.
6. Document private-source access, minimal permissions, schedule configuration and how to disable updates. Keep credentials out of configuration and logs. Separate read-only evaluation from publication. Use trusted pinned tooling. Never execute arbitrary candidate-revision scripts with write credentials. Decline unsupported historical formats with a clear manual recovery path.

**Acceptance** — Use temporary local Git repositories and a fake publication adapter to exercise a clean upgrade, unrelated module change, local divergence, invalid source or pin, removed module, attempted path escape, interrupted write, duplicate run, existing PR, rollback and disabled automation. Verify check and preview never modify the consumer. Validate the workflow template and demonstrate the commands end to end without live credentials. Document any untested hosted behavior.

## 4. Coordinate parallel implementation

Add a parallel development workflow and a compact work allocation example. Use the existing spec or tracker as the shared record. Define the common revision and contract, scope per worker, permitted write areas, shared-file owner, dependencies, independent checks, integration owner and merge order. Explain isolation using branches or worktrees where useful.

Define what happens when two workers need the same file, a contract changes mid-task, or an upstream dependency is delayed. Pause affected work, notify the coordinator through the agreed channel, refresh affected assumptions and rerun integration checks. Record handoff evidence and remaining risks. Avoid parallel overhead for tightly coupled or trivial tasks.

**Acceptance** — Walk through a fictional UI, API and worker change in one repository. Demonstrate a shared schema conflict, continued independent work and a final end-to-end check with a named integration owner. The example can be simulated without launching agents.

## 5. Clarify decision authority

Create a reusable decision matrix and local override guidance. For each category give the default action, conditions, who decides, acceptable evidence of prior approval and escalation trigger. Cover routine fixes, tests, internal refactors, dependencies, public contracts, architecture, product behavior, permissions, paid actions, publication and irreversible migrations.

Respect explicit instructions and stronger local controls. Distinguish design approval from permission to perform an external action. Avoid asking twice for an already authorized action within scope. When blocked, present the decision, impact, options and recommendation together and continue independent work. Reuse the decision IDs from stage 2.

**Acceptance** — Demonstrate a routine change, a previously approved API change, a new breaking change and a migration whose design is approved but production execution is pending. The spec, parallel workflow and delivery guidance must agree on each outcome.

## 6. Keep documentation current

Integrate a short impact check into delivery and review. Map behavior changes to specs and acceptance checks, interface changes to authoritative contracts and consumers, boundary changes to architecture references, reversed decisions to superseding ADRs and setup changes to usage instructions. Update affected material with the change or record a specific blocker. Allow an explained no-impact result.

Add a low-cost automated check for objectively verifiable issues such as missing local document targets and broken example references. Test valid and broken fixtures. Handle intentional template placeholders and external links explicitly. Reuse project-defined generation and contract checks when available. Reserve semantic agreement between behavior and documentation for evidence-based review.

**Acceptance** — Demonstrate a behavior change that requires a spec update, an internal refactor requiring none and a stale reference caught by automation. Show that passing structural checks cannot certify behavioral accuracy.

## Final verification and handoff

- Update the relevant guides and the Unreleased changelog as each stage lands. Keep examples consistent across stages. Avoid overlapping rules or a new mandatory process for every task.
- Run the following from the repository root, plus new checks and any additional applicable project checks.

```sh
python -B -m unittest discover -s tests
python -B tools/bundle.py
python -B tools/bundle.py react services
python -B tools/bundle.py speech
python -B tools/bundle.py react services speech
git diff --check
```

- Inspect generated profiles, ensure unrelated modules stay excluded, review the complete diff and verify a clean checkout can repeat the documented examples. Preserve the existing bundle CLI and its refusal to overwrite files. Verify any newly added profiles.
- Report each stage with changed paths and acceptance evidence, actual test results, limitations, branch and commit IDs, push status and any outstanding owner decisions. Include a short pilot procedure for a single opt-in project, with rollback. Do not claim a live rollout from local tests.
