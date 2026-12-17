# Contribute a lesson from an application

Start from an upstream finding such as U1 in a [two-way review](compare.md) or a specific lesson supplied by the owner. Prior adoption is optional. For a fresh chat, use the playbook URL, proposed rule, evidence, and intended scope. An ID alone has meaning only within its original review. If the context is missing, recover it from an available review or ask for the short description before editing.

## Select the action

| Request | Result |
| --- | --- |
| Compare or recommend | Read-only review in chat |
| Draft a proposal in chat | English title, proposed wording, rationale, exception, and quick check |
| Apply in a local playbook checkout | Reviewed local changes; commit only if authorized |
| Open a draft MR or PR | One reviewed change in the specified playbook repository |

Authorization for a playbook change does not authorize edits in the application. Keep private review notes, internal paths, and customer details out of the public proposal.

## Prepare one improvement

1. Describe the recurring problem, a minimal example, and a way to verify the result. Decide whether the lesson applies to another application. Keep agreements about a specific API, price, or release process in the application.
2. Choose the narrowest applicable section. The general principle of stale results belongs in core. React effect lifecycles belong in react. Duplicate final segment handling belongs in speech. Refine similar guidance instead of repeating it.
3. Before opening an MR or PR, verify the host, namespace, and repository against the owner's destination and any recorded project source. Resolve conflicting destinations before publishing. Check the current default branch and existing proposals for duplicates. If the change is already covered, point to the existing rule or proposal and stop. Otherwise work in a separate playbook checkout on a dedicated branch such as `codex/speech-final-segment` based on the latest default branch. Leave the application's Git remotes untouched.
4. Write the change and an Unreleased entry in English, regardless of the discussion language. Include a useful exception and a check using a fictional example. Omit production logs, client source code, private service URLs, voice recordings, and user data.
5. Build the affected profiles. For a core change, compare the web and local script [examples](../examples/projects.md). Review the diff. When authorized, push the playbook branch and open one draft merge request on GitLab or draft pull request on GitHub against the verified default branch. Use the [shared template](../.github/pull_request_template.md) for the English description on either host. Return the link and check results. If write access is missing, return the proposed diff and description in chat. If the branch was pushed but the draft failed, report the branch and reuse it on retry.
6. The owner decides when to merge and release. At release time, update VERSION and CHANGELOG.md together. Bump patch for wording fixes, minor for compatible additions, and major for incompatible rule changes. Explain the migration path and tag the release once approved. [Update applications separately](update.md).
