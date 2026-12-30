# DASH-214: Work allocation and integration

Use the [DASH-214 report retry spec](report-retry.md) as the shared record. This is a simulation, not a record of executed project tests.

- Base: consumer Git revision `dashboard-base` (fictional alias for the full SHA recorded in a real task). Contract: `contracts/report-job.schema.json` at that revision. A1 and the unaffected A2 cases use `DASH-214@r3`; the proposed after-start change at r4 is not approved.
- Integration owner: Casey. Coordination channel: updates in `DASH-214`, addressing Casey and the affected owners. Use an isolated worktree or branch per person.

| Work and owner | Permitted writes | Depends on | Focused evidence for Casey |
| --- | --- | --- | --- |
| UI, Sam | `apps/web/src` and `apps/web/tests` | Current owner/status fixture; no live queue | A1 via `pnpm test:web report-retry`; report which fixtures were exercised. |
| API and schema, Alex | `apps/api` and `contracts/report-job.schema.json` | Confirmed behavior for the part of A2 being changed | `pnpm test:api report-retry` for authorization, retry deduplication and the current after-start conflict. |
| Worker, Lee | `apps/worker` only | Approved schema and a queue test target for A3 | `pnpm test:worker report-retry`; name the local fixture and flag the missing integration evidence. |

**Simulated conflict.** Lee needs to add an attempt ID to the shared schema while Alex needs to document the existing conflict response there. Lee pauses the schema edit and records both intents for Casey; Alex owns the file and the D2 response decision. Changing the contract requires the affected decision at a new spec revision, not two edits in separate worktrees. Sam continues A1 with the approved fixture; Alex continues authorization and pre-start tests; Lee can work on existing-shape duplicate delivery fixtures while the queue target is delayed. A3 stays blocked, not verified.

**Simulated handoff.** When the owners resolve D2 and the queue dependency, Casey records the final contract revision and has workers refresh only affected fixtures and checks. Integrate the approved schema/API patch first, then the worker, then the UI. Record each patch SHA, changed paths, command/results and remaining rollout risk in `DASH-214`. On the combined revision, Casey reruns `pnpm check`, the existing browser gate and `pnpm test:integration report-retry`; the end-to-end result must show one authorized retry attempt, the approved after-start response, non-owner rejection and a queue outage still shown as queued. Do not claim verification from this simulation.

Casey's integration role does not grant [publication or production execution authority](report-retry-authority.md).
