# Two example projects

The commands below are illustrative. Verify the actual commands in each project. Both projects keep one rules file and a short section in their local instructions.

## React dashboard with a backend

Include core + react + services. Apply react to `apps/web/src` and services to `apps/api` and `apps/worker`. The existing data client handles requests. The project requires `pnpm check` before handoff.

Keep the existing README as the index. These are fictional consumer paths and records, shown as code rather than links in this repository:

| Need | Existing source | Owner |
| --- | --- | --- |
| Current report behavior | `handbook/reports.md`, including the report-switch scenario | Mira, product |
| Current boundaries | `handbook/runtime.md`, mapping the UI, API and worker | Casey, integration |
| Report-job contract | `contracts/report-job.schema.json`, linked from the runtime guide | Alex, API |
| Why report requests use a queue | `handbook/decisions/ADR-004.md`, accepted and linked from the runtime guide | Casey, integration |
| Planned work | Tracker view `DASH-ROADMAP`, linked from the README | Mira, product |
| Verification | Local `AGENTS.md`: `pnpm check`, plus the existing browser gate | Casey, integration |

Add pointers to the README, not new copies of the contract or tracker. If the queue decision changes, preserve `ADR-004`, link it to its replacement and update `handbook/runtime.md` to show the current boundary.

Use the [report retry spec](report-retry.md) and its [work allocation](report-retry-allocation.md) for coordinated UI, API and worker work. The shared record shows what can proceed independently of a blocked decision or dependency.

The [documentation impact examples](documentation-impact.md) show when the same dashboard needs a spec update and when an internal refactor does not.

When switching reports, the screen sometimes shows the previous report. Read core and React, delay response A, open B, receive B, then release A. Check that B stays visible. If the server stays unchanged, skip the queue guidance.

When adding validation to a cached report list, pass a synthetic older record with its optional title omitted through the real parser and list renderer. Expect the existing fallback title and the other reports to remain visible. Use a fixture instead of a network response. This catches a parser that accidentally rejects the entire list, even if its isolated tests pass.

For an empty-state change, read the ticket discussion, linked component rollout, and exact design frame. Compare the chosen shared component in Storybook and inspect the rendered page at narrow and wide widths. If the design connector can only supply an image, report that exact spacing was not verified. Link the ticket and rollout in the draft PR. If CI fails on a missing empty-state fixture, fix it and wait for checks on the new commit before requesting automated review. If the reviewer is queued, report it as requested, not completed.

## Local Python transcription tool

Include core + speech. Apply speech to `src/transcription` and its tests. Source recordings stay on the device. Use `python -m unittest discover -s tests` for focused checks if the project uses unittest.

Keep the existing README and `AGENTS.md`; do not add a roadmap or move files. The README's Usage section describes local-only transcription, names Rowan as maintainer, and explains that source recordings remain on-device for privacy. Its Settings section points to the existing settings reader as the authoritative stored-format reference, rather than copying fields. `AGENTS.md` links those sections and records the focused unittest command. There is no separate architecture or ADR file unless a consequential decision earns one.

The final word appears twice. Supply two identical final events, fix transcript assembly, and verify a separate session. This requires no React code, model, network, or audio recording.

When changing the reader for stored transcript settings, pass an older settings fixture through the reader and timestamp formatter. Check that an omitted optional field still selects the established default. The same compatibility rule applies without a browser or service.

If a test run prints thousands of transcript events, inspect the exit status and test summary first. For a failed repetition test, check the segment IDs in the failure trace. Expand to the full event sequence if the trace omits the IDs.

## Update and roll back

The dashboard has a pinned core + react + services baseline and a stricter local browser gate. Preview a newer bundle with the same modules. If a local setup note was added directly to the baseline, move it to the dashboard's instructions when the update is approved. Verify the clean bundle matches its new SHA and that `pnpm check` and the browser gate remain in place. The transcription tool stays at its own pin. To roll back the dashboard, restore its previous bundle and pin without undoing unrelated project instructions.

## Decide whether a lesson transfers

"Store final phrases in the transcripts table" depends on one project's storage design. "A duplicate final event for the same segment must produce a single phrase" applies to multiple recognition engines. Skip this rule if the application has no segments.

## Work across languages

A contributor discusses a bug in their preferred language. The agent replies in that language, then writes the regression test, issue, and commit message in English. A localized string used to reproduce the bug stays in its original language.
