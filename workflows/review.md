# Review a code change

Use this workflow for a focused self-review or a review requested by another contributor. Scale the depth to the change; the goal is to catch material problems, not to fill a comment quota.

## Establish the review scope

- Identify the target repository, PR or diff, base branch, and current head SHA. Read the PR description, [task context](task-context.md), applicable project rules, relevant checks, and existing discussion. If the branch is behind or the base is unclear, say how that limits the review. Do not rebase or change the author's branch just to review it.
- Read the changed behavior and its callers, tests, and affected shared flows. Check meaningful removals as well as additions. If an export, field, or function is removed, look for actual callers before raising it. Do not treat generated noise as a defect; review the source contract or generator when that change matters.
- Prioritize correctness, contract compatibility, permission and privacy regressions, error paths, and tests that would catch the failure. Consider accessibility, maintainability, and performance where the diff makes them relevant. Verify that an asserted repository rule is real; cite its configuration or check output when claiming an enforced violation.

## Decide what to comment on

Check [documentation impact](documentation-impact.md) against the diff. Trace changed claims to current behavior, contract definitions and applicable checks. A passing structural check proves that checked references resolve, not that the text is accurate.

| What you found | What to do |
| --- | --- |
| A verified regression or violated requirement | Give the exact location, triggering case, and consequence. Mark it blocking if the impact warrants it. |
| A concrete improvement without a current defect | Label it a suggestion. Give the benefit, and omit it if the value is too small to interrupt review. |
| A material uncertainty | Inspect available evidence first. If it remains unresolved, ask a focused question and state what you could not verify. Do not present it as a defect. |
| The same root cause appears in several places | Leave one comment at the best changed line and identify other affected paths when useful. Keep genuinely distinct failures separate. |
| Already addressed, already discussed, or only a personal preference | Do not post a duplicate or filler comment. Add to an existing thread only when you have new evidence or an unresolved consequence. |

- Keep comments natural, brief, and actionable: state what happens and in which case, then suggest a fix or ask a specific question. Use an inline comment on an actual changed line; use the review summary for cross-cutting findings with no single valid location.
- For example: "The CSV reader still imports `formatDate` on its fallback path. Can we update that caller before removing the export?" Avoid a generic "Is this used anywhere?" when you can check. A review without findings needs no filler; report its scope and limits without claiming the change is safe to merge.
- Before publishing, verify authority, refresh the head SHA and threads, and recheck any findings invalidated by new commits. Keep automated and human review status distinct. Do not publish an approval or a request for changes unless authorized to take that action.

For responding to feedback, see [delivery](delivery.md#apply-feedback-and-hand-off).
