# Deliver and review a change

Use this workflow for a change that needs review or a cross-repository handoff. For an obvious local fix, read the nearby code and requirements, make the smallest change, and use the focused check and final diff review from core. This workflow does not grant tool access or override the project's approval rules.

## Establish the task

- Follow [task context](task-context.md) to read the tracked item, its discussion, linked tasks, documentation, and design when they apply. When scope changes, record the agreed behavior in the source of truth if authorized; otherwise flag the discrepancy at handoff.
- Identify the repository that owns the behavior and any other repositories affected by a shared contract. Verify the branch, working tree, and applicable instructions before editing in each checkout. Keep independent changes separate; establish compatible rollout order when a release can happen on only one side.
- For an ambiguous or risky change, record a brief plan with the acceptance outcome, risks, and checks before implementation. Use the existing issue or decision record when possible. A clear, small change does not need a standalone plan, a specialist agent, or a new file.
- When independent workers are useful, agree on [write areas and integration ownership](parallel-development.md) in that same record.

## Prepare the review

- Make small, testable changes. Start with the focused check, then run the applicable project gates. Use the final diff for a [self-review](review.md) of the implementation, tests, and scope. If a build or test depends on unavailable access or an unsafe environment, report what was not verified and continue safe checks.
- Record the [documentation impact](documentation-impact.md) in the existing task or change description: updated sources, a specific blocker, or a reason for no impact.
- Before a commit, check the repository's configured author and committer and review what is staged. Before a push or external write, also verify the authenticated account, host, target repository, and base branch as applicable. A Git author setting does not establish who is authenticated. Do not switch identities or publish without authority for that action.
- Use the [decision matrix](decision-authority.md) for missing authority. Confirm the external action separately from design approval, reuse approval evidence already in scope, and record blockers under the existing decision IDs.

## Open a draft PR

- When publication is authorized, follow the project's branch and title conventions. Open a draft by default unless the project requires another process. Check for an existing PR for that branch before creating another one.
- Read the applicable repository PR or MR template before opening or materially updating the PR. Keep required headings and checklists. Check off only verified items; leave pending checks unchecked and label inapplicable items as the template permits.
- Keep the description short and reviewer-oriented: why, what behavior changed and where to look, what was verified, and any material limitation. Link the primary task and any prerequisite, related PR, or design that the reviewer needs. Use the tracker link convention if one exists. Do not copy the full ticket or narrate the implementation history.
- If no template exists, use a short description like this. Omit the related link if it adds nothing.

  ```markdown
  Task: [APP-42](<task URL>) | Related: [Component rollout](<related URL>)

  - Change: Show an empty state when no reports match. Start in `ReportList`.
  - Checks: Focused UI tests passed; CI pending.
  ```

## Verify CI and request an automated review

1. After opening or updating the draft, watch the applicable required checks for the current PR head (or its corresponding merge revision). Wait for results within the available time; a pending, missing, or cancelled check is not green. Do not mark the delivery verified against an older revision.
2. If a required check fails, read the job evidence. Fix failures caused by the change, rerun affected local checks, push when authorized, and watch CI on the new revision. For evidenced infrastructure or baseline failures, use a permitted bounded rerun or report the blocker. Never weaken a required check just to make CI green. If checks cannot run on drafts, time runs out, or access is missing, leave the draft as-is and report the exact pending or failed check and next action.
3. Before requesting the project's configured first-pass reviewer (for example, GitHub Copilot), confirm required CI is green and the reviewed revision is still current. Request review if supported and authorized. Reuse an existing request for the current change rather than asking twice. Confirm the request was accepted and wait for feedback when practical; if queued, report it as requested, not completed. If the reviewer is unavailable or cannot run on drafts, say so without changing the draft's status to work around it. Automated review is not human approval.

## Write in the user's voice

- For authorized comments on tasks, PRs, and review threads, write in concise, natural first person as a message from the user. For example: "I found that the empty state only appears after a refresh. I updated the list to show it on the first load. Could you confirm the wording?" Use the confirmed facts of the task; avoid third-person boilerplate about commenting on someone's behalf.
- Post only when the comment adds an update, a decision, a blocker, or a specific question. Address or tag the relevant person when helpful. Do not invent personal opinions or claim manual testing, approval, or actions not performed. Get confirmation for a substantive personal judgment before posting it. Preserve required automation attribution; do not present unattended bot output as human review.

## Apply feedback and hand off

- Read the current diff and all review comments, replies, and unresolved threads, including automated feedback. Group duplicates and verify each concern against current requirements and code. Correct valid findings, even when marked non-blocking, or explain why an item is already addressed, inapplicable, or outside the agreed scope. Do not implement bot advice blindly.
- Rerun affected tests and verify required CI again on the latest revision. If authorized to reply, briefly state what changed and how it was verified, or explain the disposition before closing a thread. Leave human threads for the reviewer unless project policy explicitly permits author resolution. Resolve automated threads only after an evidenced fix or agreed disposition, not by default.
- At handoff, give the revision, result, relevant commands or check links, known limitations, and the next required decision or review. Distinguish checks you ran from external results you observed. Green CI and a requested automated review do not authorize marking the PR ready or merging. For work that spans sessions, put these facts in the existing task record rather than a transcript or a new parallel tracker.
