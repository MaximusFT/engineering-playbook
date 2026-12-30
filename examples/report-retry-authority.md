# DASH-214: Apply decision authority

Use the [shared spec](report-retry.md) and [work allocation](report-retry-allocation.md). These are fictional examples, not instructions to take external actions.

| Case | Evidence and owner | Outcome |
| --- | --- | --- |
| Routine fix under D1/A1 | Mira approved the transient-only behavior at r3. A local fixture shows a non-owner seeing Retry, contrary to A1. | Sam corrects the predicate and runs the focused UI check; no new decision is needed. |
| Previously approved API work under D2/A2 | Alex's answer at r2 was included in the r3 approval. The pre-start duplicate must return the queued job ID. | Alex can implement the approved pre-start response and test it without asking again. This does not authorize a draft PR or production rollout. |
| New breaking API change under reopened D2/A2 | At r4 the proposal would replace a state conflict after an attempt starts. Consumer compatibility was not part of the old approval. | Alex records impact on clients, options (preserve conflict or version a new response) and a recommendation (preserve conflict until consumers agree). Casey pauses affected integration only; A1 and the independent A2 checks continue. |
| Migration follow-up, D3 | In fictional `DASH-241`, the data owner approved a versioned attempt-history backfill design and a rollback plan. No production window or operator approval is recorded. | Validate the design with disposable data only. The production action remains blocked on a separate execution decision with environment, window, operator and recovery preconditions. It is out of scope for DASH-214. |
