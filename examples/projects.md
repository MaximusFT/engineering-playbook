# Two example projects

The commands below are illustrative. Verify the actual commands in each project. Both projects keep one rules file and a short section in their local instructions.

## React dashboard with a backend

Include core + react + services. Apply react to `apps/web/src` and services to `apps/api` and `apps/worker`. The existing data client handles requests. The project requires `pnpm check` before handoff.

When switching reports, the screen sometimes shows the previous report. Read core and React, delay response A, open B, receive B, then release A. Check that B stays visible. If the server stays unchanged, skip the queue guidance.

## Local Python transcription tool

Include core + speech. Apply speech to `src/transcription` and its tests. Source recordings stay on the device. Use `python -m unittest discover -s tests` for focused checks if the project uses unittest.

The final word appears twice. Supply two identical final events, fix transcript assembly, and verify a separate session. This requires no React code, model, network, or audio recording.

## Decide whether a lesson transfers

"Store final phrases in the transcripts table" depends on one project's storage design. "A duplicate final event for the same segment must produce a single phrase" applies to multiple recognition engines. Skip this rule if the application has no segments.

## Work across languages

A contributor discusses a bug in their preferred language. The agent replies in that language, then writes the regression test, issue, and commit message in English. A localized string used to reproduce the bug stays in its original language.
