# DASH-214: Retry a failed dashboard report

Fictional shared record for the [dashboard](projects.md#react-dashboard-with-a-backend). Commands describe the fictional consumer, not this playbook.

- State: Implementing. The agreed revision for A1 and A2 is tracker history `DASH-214@r3`, approved by Mira (product) and Alex (API) on 2026-11-12, after both answers below. A3 was explicitly conditional.
- Goal: let an authorized report owner retry transient failures without duplicate jobs. Exclusions: canceling active reports and changing queue infrastructure.
- Boundaries: `apps/web/src` displays a Retry action; `apps/api` validates owner and state; `apps/worker` processes the queued attempt. `contracts/report-job.schema.json` defines the request and result.
- Constraints and failure behavior: the UI offers Retry only for eligible failures; the API rejects non-owners and reports a state conflict after an attempt starts. Repeated requests before work starts return the already queued job. A worker outage must not turn the queued attempt into a success.
- Rollout: behind the existing report-retry flag; turn it off to stop new retries without dropping already accepted jobs. Production rollout is not authorized by this record.
- Dependency: worker maintainer Lee must confirm the deployed queue supports the synthetic idempotency fixture and supply a test target. Until then A3's queue integration is blocked; UI and API checks use local fixtures.

## Decisions

The log below records the order answers arrived; a recommendation is never an answer.

| ID and criterion | Options and trade-offs | Recommendation | Owner | Free-form answer and evidence | Status |
| --- | --- | --- | --- | --- | --- |
| D1 (A1) | Retry transient failures only (less surprising) or all failures (more coverage, including permanent errors). | Transient only | Mira | Second, `r3`: “Only transient failures this release; permanent failures need support.” | Confirmed at r3 |
| D2 (A2) | Return an existing job (simpler retries) or reject all duplicates (simpler server response, harder clients). | Reuse existing job until it starts | Alex | First, `r2`: “Return the queued job ID, but keep the existing conflict after it starts.” | Reopened at r4; the r2 answer remains historical |

On 2026-11-14, `r4` proposed returning the existing job even after it starts, contradicting the approved A2 and D2. Alex has not answered the reopened question: “May the API return that started job to its authorized owner, or keep the conflict to preserve client handling?” Keep the previous conflict in any landed code; do not implement or mark the changed A2 verified until Alex confirms and the consumer check is agreed. D1 and A1 still apply.

The [decision examples](report-retry-authority.md) distinguish this approval from publication or production execution and show the separate migration follow-up.

## Acceptance and evidence

| ID | Observable criterion | Check and expected result | Work state at r4 |
| --- | --- | --- | --- |
| A1 | Only the owner sees Retry for a transient failure; permanent failures do not offer it. | `pnpm test:web report-retry`: transient owner shows action, permanent and non-owner fixtures do not. | Approved at r3; implement now; check not yet run. |
| A2 | The authorized repeat request returns the queued job ID; the r3 behavior after start is a conflict. r4 proposes changing only the after-start response. | `pnpm test:api report-retry`: two requests before start share one job ID, non-owner is rejected, and started fixture expects a conflict at r3. Refresh the last assertion only if D2 is reapproved. | Changed response blocked on D2; unchanged authorization and pre-start tests may proceed. |
| A3 | One accepted retry is processed once even if the enqueue request is repeated; outage leaves it queued. | `pnpm test:integration report-retry`: synthetic repeated request creates one worker attempt and outage fixture remains queued. | Blocked on Lee's queue test target; no live run. |
