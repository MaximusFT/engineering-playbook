# Coordinate parallel implementation

Split work only when stable interfaces and non-overlapping write areas let workers make independent progress. Prefer one worker for small or tightly coupled changes. Use the existing [spec or tracker](specification.md) as the shared record, not a second plan.

1. Record the common checkout revision, authoritative contract revision, and open decisions. Name one integration owner and one owner for each shared file or generation target.
2. For each work item, record the worker, acceptance IDs, permitted write paths, dependencies, focused checks, and handoff target. Use separate branches or worktrees when they prevent overwriting changes. Isolation does not grant permission to change unassigned paths or the contract.
3. Agree on a coordination channel in the shared record. If two workers need one file, pause those edits and report the file, the conflicting intent and the next needed decision. Its owner makes the combined change, or the integration owner explicitly reassigns it. Do not race by writing competing changes.
4. If a contract changes or a dependency slips, mark only affected work blocked. Notify the coordinator with the affected contract, criteria and owner. Update the shared revision and assumptions after the decision is recorded. A worker may continue verified, independent work without silently inventing a replacement contract or bypassing a required dependency.
5. Hand off each patch or branch with its tested revision, changed paths, criterion results, pending checks and risks. The integration owner checks the stated merge order, refreshes each affected worker's assumptions, and reruns shared contract and end-to-end checks on the combined revision. A mocked worker result does not verify a missing dependency.

See the [dashboard work allocation](../examples/report-retry-allocation.md) for a simulated handoff.
Use the [decision matrix](decision-authority.md) and existing spec IDs for escalations. A coordinator can reassign an edit, but cannot substitute for product, contract or external execution approval.
