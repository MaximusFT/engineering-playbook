# Organize project documentation

Start at the existing README or documentation landing page. Point readers to the current sources and owners; do not move files or introduce a new tree just to follow these examples. Put frequently needed reading and verified commands in local instructions. Keep the pinned engineering baseline separate: it describes how to work, not what the product does.

| Artifact | Question it answers | Add it when | Authoritative source and review trigger |
| --- | --- | --- | --- |
| [Documentation index](../templates/documentation-index.md) | Where should I start and who owns each area? | More than one source is hard to discover | Links to the actual sources; update when locations, commands or owners change. |
| [Product overview](../templates/product-overview.md) | Who is this for, what works now, and what is outside scope? | A README paragraph is no longer enough | Product owner's current behavior record, backed by specs and checks; review on changed user flows or scope. |
| [Architecture overview](../templates/architecture-overview.md) | Which component owns each responsibility and how do they interact today? | Boundaries or runtime dependencies are not obvious from the code | Maintained component map checked against code and configuration; review on boundary, data ownership or deployment changes. |
| [Roadmap](../templates/roadmap.md) | What is planned, by whom, and what blocks it? | Multiple milestones need coordination | Existing tracker or maintained planning record; review on sequencing, commitment or dependency changes. Plans are not current behavior. |
| [ADR](../templates/adr.md) | Why was this significant trade-off chosen? | A decision is costly to reverse or likely to be revisited | The accepted decision record; revisit when assumptions fail or a replacement is proposed. |
| [Contract reference](../templates/contract-reference.md) | Where is the exact interface and how is it verified? | There are consumers that need to find the authoritative definition | Link the schema, versioned definition or generated catalog; review when contract, consumers or verification change. Do not copy signatures or fields. |
| [Feature spec](../templates/feature-spec.md) | What behavior is agreed and what proves it? | Work is ambiguous, high-impact or coordinated | The [spec or adequate ticket](specification.md) with approval evidence and criterion checks; review when behavior, dependencies or assumptions change. |

## Record a lasting decision

1. Give a proposed ADR a stable ID. Name the decision owner, context, constraints and alternatives (including keeping the current design if viable).
2. Describe the chosen option and consequences, including costs and assumptions. Record who accepted it and where. Use proposed, accepted, rejected or superseded status; a proposal is not approval.
3. If the choice changes, write a replacement ADR and link in both directions. Mark the old record superseded without rewriting its original rationale. Update the architecture overview to show the current design, not the chronology.

## Adopt incrementally

Follow the [two project profiles](../examples/projects.md). A small tool can answer everything applicable in its README and local instructions; skip roadmaps, ADRs or directories with no content. For a larger application, add an index entry only when it helps. Prefer an existing tracker, schema, or catalog at its source over a second editable copy.
