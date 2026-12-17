## Core engineering rules

### Language

- Write all project files and recorded engineering work in English. Use English for file and directory names, identifiers, comments, documentation, specifications, diagrams, decisions, prompts, agent instructions, examples, tests, templates, messages, and generated descriptions.
- Write commit messages, issue titles and bodies, pull requests, code reviews, release notes, and shared reports in English.
- Use each person's preferred language in conversation. When a discussion leads to a decision, record its meaning in English. Keep the same language policy when switching people, agents, or tools.
- Preserve content whose original language is part of the product or data, such as a translation resource, user input, or a speech sample needed for a language test. Keep its surrounding engineering instructions and explanations in English. Preserve required external identifiers and protocol values.
- Review new and changed text before handoff, including generated output. In existing projects, handle unrelated legacy translations separately so a focused change stays reviewable.

### Before changing code

- Define the expected behavior and one observable success criterion. For a bug, identify the input and expected output. For a wording change, a diff review may suffice.
- Check the working tree and local instructions. Find a similar feature, its callers, and its tests. Preserve other people's work.
- Choose the smallest solution that meets the goal. Confirm changes to public contracts, permissions, paid operations, irreversible data changes, and external publication if the owner has yet to authorize them.

### Organize the code

- Keep code that changes together close together. Give each function one clear responsibility. Name it after the action or result. Make parameters, units, and optional values clear at the interface.
- Separate calculations and domain decisions from I/O. Use a narrow boundary for external dependencies when it helps test behavior offline. Keep simple solutions local until a shared abstraction has a clear purpose.
- Give mutable state one owner. Derive other values from the source. Distinguish missing data, zero, pending work, and failure.
- Validate untrusted inputs. Check who can read or change each object. An identifier alone grants no access. Keep secrets and real user data out of examples, tests, logs, and Git.
- For asynchronous operations, decide when a result becomes stale, who stops the work, and what happens on retry. Leave a clear state on failure. Avoid empty error handlers.
- Use comments to explain a constraint, a surprising decision, or when to remove a workaround. Remove comments that repeat the code. Justify new dependencies and follow the project's dependency policy.

### Verify with a reasonable budget

- Reproduce a bug and add a focused regression check when practical. For new logic, check the main path and a meaningful failure. Run the project's required checks.
- If a check fails unexpectedly, repeat the affected check on the same revision. Report instability even if the retry passes. Investigate before disabling a check or extending a timeout.
- Usually a few lines on the result, checks, limitations, and Git status are enough. Produce screenshots, videos, dumps, and detailed reports only when requested or required by the project.
- Prevent recurring mistakes through interface design, types, tests, or lint rules where practical. If a lesson transfers to other projects, propose one general improvement to the owner.
