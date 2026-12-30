## Core engineering rules

### Language

- Write all project files and recorded engineering work in English. Use English for file and directory names, identifiers, comments, documentation, specifications, diagrams, decisions, prompts, agent instructions, examples, tests, templates, messages, and generated descriptions.
- Write commit messages, issue titles and bodies, pull requests, code reviews, release notes, and shared reports in English.
- Use each person's preferred language in conversation. When a discussion leads to a decision, record its meaning in English. Keep the same language policy when switching people, agents, or tools.
- Preserve content whose original language is part of the product or data, such as a translation resource, user input, or a speech sample needed for a language test. Keep its surrounding engineering instructions and explanations in English. Preserve required external identifiers and protocol values.
- Review new and changed text before handoff, including generated output. In existing projects, handle unrelated legacy translations separately so a focused change stays reviewable.

### Before changing code

- Define the expected behavior and one observable success criterion. For a bug, identify the input and expected output. For a wording change, a diff review may suffice.
- For tracked work, read the current task, acceptance criteria, discussion, and relevant linked work and specs at their source. Use approved connectors such as MCP when available; report missing evidence rather than inferring it from a title or summary.
- Check the working tree and applicable workspace and repository instructions. Find the code that owns the behavior, its callers, and its tests. Verify remembered facts against current sources. Preserve other people's work.
- Choose the smallest solution that meets the goal. Confirm material changes to public contracts, product behavior or architecture that lack approval. Design approval does not grant permission for external publication, permission changes, paid operations or irreversible execution. Do not ask again for approval already recorded within scope.
- Scale planning to risk. A small, clear change needs a goal and a check, not a separate spec. For ambiguous or cross-repository work, establish the agreed behavior, affected boundaries, and verification plan before editing. If a material decision is blocked, continue independent work and name the decision you need.

### Use context efficiently

- Match tool output to the question. For example, use `rg -l` for matching file paths or `rg -c` for counts of matching lines per file. Scope external queries to relevant resources and fields.
- Start with relevant sections of large files. Reuse unchanged material already in context. Recheck sources that may have changed and expand the search when dependencies, contracts, or side effects are unclear.
- Filter large logs and reports locally before bringing them into context. Check the original command's exit status and summary, inspect relevant diagnostics, and keep the full output available for investigation. Run all required checks even when only a summary is needed.

### Organize the code

- Keep code that changes together close together. Give each function one clear responsibility. Name it after the action or result. Make parameters, units, and optional values clear at the interface.
- Separate calculations and domain decisions from I/O. Use a narrow boundary for external dependencies when it helps test behavior offline. Keep simple solutions local until a shared abstraction has a clear purpose.
- Give mutable state one owner. Derive other values from the source. Distinguish missing data, zero, pending work, and failure.
- Validate untrusted inputs. Check who can read or change each object. An identifier alone grants no access. Keep secrets and real user data out of examples, tests, logs, and Git.
- For asynchronous operations, decide when a result becomes stale, who stops the work, and what happens on retry. Leave a clear state on failure. Avoid empty error handlers.
- Use comments to explain a constraint, a surprising decision, or when to remove a workaround. Remove comments that repeat the code. Justify new dependencies and follow the project's dependency policy.

### Keep sources of truth discoverable

- Point readers to the owners, current behavior, boundaries, contracts, rationale and checks that matter to the project. Reuse existing sources; separate current design, historical decisions, planned work and generated engineering rules. Do not require documents nobody needs to maintain.

### Preserve existing contracts

- When changing a parser, validator, cache, migration, or other boundary for existing data, trace the producer or stored representation through the boundary to its real consumers. Inspect callers and representative fixtures; declared types alone may miss accepted runtime variants.
- Exercise those variants through the changed boundary and the real consumer. Assert the same observable result or fallback for unaffected inputs. If one record can invalidate a batch or snapshot, check that case explicitly. Stub external dependencies when needed, not the boundary or consumer being verified.
- For behavior that applies only to certain inputs or flows, decide eligibility before applying the special transformation. Keep the helper's contract narrow and preserve the original behavior for other inputs.
- Treat intentional narrowing as a contract change: agree on the new behavior and any migration or rollout before applying it. A genuinely new contract with no existing data or consumers needs validation tests, not a legacy-compatibility matrix.

### Verify with a reasonable budget

- Reproduce a bug and add a focused regression check when practical. Test observable behavior at the smallest level that can detect the failure. Cover the main path, a meaningful failure, and unaffected paths where the change is conditional. Use synthetic fixtures; keep real logic under test and control external dependencies and timing.
- Run focused checks first, then the project's applicable required checks. A focused run is not a full suite, and a coverage threshold does not prove that the important behavior was tested. Check what a command will do before running it; a test command may install tooling or contact an external environment.
- If a check fails unexpectedly, repeat the affected check on the same revision when safe. Report instability even if the retry passes. Investigate before disabling a check, lowering a gate, or extending a timeout.

### Review and hand off

- Before handoff, read the final diff against the goal and nearby conventions. Check unintended behavior, missing assertions, affected interfaces, and unrelated changes. Examine security and performance proportional to risk. Fix material findings and rerun affected checks; self-review is not independent approval.
- Check whether the diff changes a documented fact or required check. Update affected authoritative material, record a specific blocker, or explain why no documentation changes are needed. Link checks do not verify behavior.
- In reviews, verify findings against the current change and its callers, group repeated instances of the same problem, and distinguish confirmed defects from suggestions and open questions.
- Report the outcome, working-tree status when relevant, checks actually run and their environment, and anything blocked, skipped, or still pending. Keep local or mocked results, browser and live checks, CI, and human review distinct. Do not mark a checklist item complete without evidence for that item. Keep the report brief and produce extra artifacts only when requested or required.
- Prevent recurring mistakes through interface design, types, tests, or lint rules where practical. Keep stronger local controls. If a lesson transfers to another project, propose a general rule with a cheap check and a useful exception.
