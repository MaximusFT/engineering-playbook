# Engineering Playbook — a plan for supervised autonomous development

**Draft for review.** This planning record grants no execution authority. Keep it outside application bundles. The proposed 90-day sequence starts after a pilot decision.

The four specification areas come from the [shared outline](https://t.me/HowProgrammingWorks/2250) associated with [this talk](https://youtu.be/nMdJoF7U2ws). The workflow below is a project proposal. Its working hypothesis for 2027 is that an engineer could delegate a bounded task asynchronously and return to verifiable results and unresolved decisions.

## Weeks 1–2 • Define what survives a task

- [ ] Extend the [documentation guide](../workflows/project-documentation.md) with an optional system specification index. Keep the [feature spec](../templates/feature-spec.md) for a particular change. At completion, reconcile changed guarantees with their lasting sources.
- [ ] Map architecture to components, responsibilities, dependencies and ADRs. Map requirements to observable behavior, quality budgets and invariants. Link contracts to declarations, protocols, data formats and state transitions. Link conformance to tests, fixtures, reference vectors and benchmarks.
- [ ] Reuse existing sources. For a fictional report exporter, trace one stable requirement ID through the owning component, contract, forbidden outcome, check and revision-specific evidence. Show which results expire after a contract change. Keep small fixes lightweight.

**Review test.** A new agent can locate the expected outcome and run the relevant check without chat history. A changed requirement invalidates affected results while unrelated approvals remain intact.

## Weeks 3–4 and month 2 • Test the guidance

- [ ] Use EventStem's nested-root experiment to assess whether independent checks catch a plausible regression. Record missing evidence and time spent reviewing the result.
- [ ] Use Architecture Catalog Toolkit's evidence comparison to test boundary review and context selection. Draft optional architecture guidance covering dependency rules, exceptions, impact and escalation. Keep tool commands local to consumers.
- [ ] Run the documentation checker and rebuild affected example profiles before proposing new bundled rules. Collect friction from both pilots before changing defaults.

## Month 3 • Trial a resumable task

- [ ] Specify a single-worker runner using existing CI or scripts. Persist task ID, approved revision, base commit, allowed paths and actions, budget, attempts, decisions and evidence. Select a host repository during review.
- [ ] Queue, analyze, plan, implement in isolation, verify independently and present a review packet. Retry only repairable failures within limits. Block on ambiguous intent, stale approval or exhausted budget. Resume from a checkpoint after revalidating inputs and checking for completed side effects.
- [ ] Apply the [decision matrix](../workflows/decision-authority.md). Keep gates and permission changes outside worker control. Treat publishing, merging and deployment as separate decisions.
- [ ] Rehearse a restart, a failed check, a changed baseline and a scope violation. Require a reproducible result or a named blocker in each case.

## Decide whether to expand

Compare assisted work, verified execution and unattended preparation for review on similar tasks. Track intervention rate, attempts, cost, elapsed time, review minutes, escaped defects, false blocks and recovery time. Agree on thresholds before the trial. Expand to routine maintenance only after reviewing failures and rollback options.

Route recurring lessons through [contribution review](../workflows/contribute.md), then offer approved changes through opt-in updates. Keep product runtime autonomy as a separate future study with its own goals, permissions and recovery model.

**Open decisions.** Which pilot owns the runner? Which checks must be independent? What budget and stop conditions make delegation worthwhile?
