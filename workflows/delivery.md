# Deliver and review a change

Use this workflow for a change that needs review or a cross-repository handoff. For an obvious local fix, read the nearby code and requirements, make the smallest change, and use the focused check and final diff review from core. This workflow does not grant tool access or override the project's approval rules.

## Establish the task

- Read the current request or tracked item, acceptance criteria, and relevant decisions and review threads. Note conflicting or missing criteria instead of inventing them. When scope changes, record the agreed behavior in the source of truth if authorized; otherwise flag the discrepancy at handoff.
- Identify the repository that owns the behavior and any other repositories affected by a shared contract. Verify the branch, working tree, and applicable instructions before editing in each checkout. Keep independent changes separate; establish compatible rollout order when a release can happen on only one side.
- For an ambiguous or risky change, record a brief plan with the acceptance outcome, risks, and checks before implementation. Use the existing issue or decision record when possible. A clear, small change does not need a standalone plan, a specialist agent, or a new file.

## Prepare the review

- Make small, testable changes. Start with the focused check, then run the applicable project gates. Use the final diff to challenge the implementation, tests, and scope. If a build or test depends on unavailable access or an unsafe environment, report what was not verified and continue safe checks.
- Before a commit, check the repository's configured author and committer and review what is staged. Before a push or external write, also verify the authenticated account, host, target repository, and base branch as applicable. A Git author setting does not establish who is authenticated. Do not switch identities or publish without authority for that action.
- If publication is authorized, follow the repository's branch policy, PR or MR template, and draft/review requirements. Explain why the change is needed, what changed, and what was checked or remains pending. Fill checkboxes only for checks actually performed. A green check on a prior revision is not evidence for the current one.
- When writing in someone's voice, use their confirmed account and the observed evidence. Do not claim that they tested manually, approved a change, or held an opinion unless confirmed. Flag unknowns and ask for approval of substantive personal claims before sending.

## Apply feedback and hand off

- Read the current diff and relevant review comments, replies, and unresolved threads. Group duplicates, verify each concern against the current requirements and code, and address valid feedback. Distinguish blocking defects from suggestions; non-blocking does not mean irrelevant.
- Rerun affected checks after changes, including required gates before handoff. If authorized to respond, state what changed and how it was verified, or explain why it was not changed. Resolve threads only after a fix or agreed disposition, and only if the repository permits you to do so. Do not infer human approval from CI, self-review, or automated feedback.
- At handoff, give the revision, result, relevant commands or check links, known limitations, and the next required decision or review. Distinguish checks you ran from external results you observed. For work that spans sessions, put these facts in the existing task record rather than a transcript or a new parallel tracker.
