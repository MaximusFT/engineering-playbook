# Specify work that must survive a handoff

A clear, small task needs a goal and a focused check. For ambiguity, high impact or coordination, reuse an adequate ticket or spec. Otherwise use the [feature spec](../templates/feature-spec.md). Pick one editable source; link contracts, evidence and related work rather than copying them.

1. **Draft.** Describe the outcome, scope and exclusions, behavior and failures, constraints, components, dependencies and contracts. Specify recovery or rollout if relevant. Assign stable acceptance IDs with observable results and checks. Group uncertainties under stable decision IDs (`D1`, `D2`, and so on); identify options, trade-offs, a recommendation and the owner. Owners may answer in any order and in their own words. Record the meaning in English without turning a recommendation, silence or an unchecked item into approval.
2. **Approved.** Record who agreed to what, the immutable revision (or tracker history version), date and evidence. If approval covers only part, identify exactly which criteria are approved and which stay blocked. Explicit approval of behavior is not permission to publish, deploy or execute a migration.
3. **Implementing.** Re-read the source and edits, not chat history. Reconcile conflicting wording against the approved revision. For a material change, identify affected criteria and mark their approvals or results stale; reopen only decisions invalidated by the change. Record new approval before implementing affected behavior. Continue unaffected approved work; record blockers and owners in the same source.
4. **Verified.** Run each applicable check on the implemented revision. Record command, result and evidence per criterion and identify pending or skipped checks. Do not mark the whole scope verified while accepted criteria are blocked or untested.

See [report retry](../examples/report-retry.md) for an out-of-order decision and a partially invalidated approval.
Use the [decision matrix](decision-authority.md) to identify the owner and evidence of authority for each decision ID.
