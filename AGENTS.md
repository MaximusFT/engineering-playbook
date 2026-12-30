# Maintaining Engineering Playbook

Keep this file in the playbook repository. Applications use the [project snippet](templates/project.md).

## Understand the request

Use the user's own language and the current conversation to infer the goal. Choose the workflow yourself. No special phrase, file path, or finding ID is required.

| User intent | Action |
| --- | --- |
| Understand the playbook | Explain the relevant rules from [README.md](README.md) and the selected modules. |
| Review a project or compare practices | [Compare](workflows/compare.md) both ways in chat without edits. |
| Use the playbook in a new or existing project | [Adopt](workflows/adopt.md) the applicable rules. |
| Organize project documents or record a lasting decision | Use the [documentation guide](workflows/project-documentation.md) and select only the needed forms. |
| Clarify, approve or resume substantial planned work | Use [specification](workflows/specification.md); reuse the existing ticket when it is sufficient. |
| Split implementation among workers | Use [parallel development](workflows/parallel-development.md) only when work can be isolated. |
| Decide whether approval is needed or already recorded | Use the [decision matrix](workflows/decision-authority.md) and stronger local controls. |
| Bring a connected project up to date | [Update](workflows/update.md) its local copy. Preview changes when asked to check for updates. |
| Check automatically or propose updates on a schedule | Use [opt-in updates](workflows/automated-updates.md) only in the consuming repository. |
| Gather context for a tracked task or design | Read [task context](workflows/task-context.md), then follow the project's own instructions. |
| Deliver a project change | Use the project's own instructions and the [delivery workflow](workflows/delivery.md) when useful. |
| Review code | Use the project's own instructions and the [code review workflow](workflows/review.md). |
| Check whether documentation needs to change | Use [documentation impact](workflows/documentation-impact.md) in delivery or review. |
| Teach the playbook a lesson from this project | [Contribute](workflows/contribute.md) the reusable idea. “Prepare an update” means draft English wording in chat. Edit the playbook when asked to apply it. Open a PR or MR only when requested. |

If the target is still unclear, ask one short question before editing. Never update both repositories on the strength of a request about one.

## Language

Write all repository content in English, including names, code, comments, instructions, documentation, examples, generated output, tests, and templates. Use English for commits, issues, reviews, and pull requests. Speak with each person in their preferred language. Translate decisions and summaries into English before saving them. Apply the [core language policy](core/base.md#language) to every change.

## Scope and review

- Read README.md and the affected section. Put universal rules in core, technology and domain guidance in modules, and occasional procedures in workflows. Application commands, permissions, infrastructure, and product decisions belong in the consuming project.
- Address one recurring problem per change. State when the rule applies, what to do, how to check it cheaply, and any useful exception. Consolidate duplicates. Give new modules short English names and add them to the README table.
- Each bundled file needs one level-two heading and level-three subheadings. Keep bundled sections self-contained and free of repository-relative links.
- Use fictional examples. Instructions grant no access to applications or external services.
- Check examples/projects.md and build the affected profiles. Run `python3 -B tools/check_docs.py` for documentation changes and `python -B -m unittest discover -s tests` for tooling changes. Review the diff for correctness and English wording. Add a note under Unreleased. The owner changes the version at release time.
