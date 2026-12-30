# Engineering Playbook

A reusable engineering standard for teams and coding agents. Each project keeps a short local instruction and a pinned copy of the rules it needs. Everyday work requires no access to the upstream repository.

Ask in your own words, for example “Compare this project with my playbook” or “Prepare a playbook update based on what we just learned.” Share the repository link if the project has no recorded source yet. Agents should [choose the workflow by intent](AGENTS.md#understand-the-request).

## Language policy

Use English for all repository content and engineering communication recorded in project tools. This includes file and directory names, code identifiers, comments, documentation, instructions, prompts, examples, generated files, commit messages, issues, and pull requests. In conversation, use the language each person prefers. Translate decisions into English when recording them. See the [core policy](core/base.md#language) for how to handle localized content and source data.

## Get started

1. Move the contents of this folder into the root of a standalone repository, such as `engineering-playbook`. Include hidden files and directories, especially `.github/`.
2. After publication, select a reviewed commit. Tag releases with names such as `v0.1.0`. Record the full commit SHA in each project so others can reproduce the exact rules.
3. Open an application and give your coding agent the following prompt. Replace the placeholder with a link or local path. Private repositories require read access.

### Compare an existing project first

Start with a [two-way review](workflows/compare.md) when you want advice. It works before adoption and after local rules have evolved.

```text
Compare this project with <playbook URL or local path> using workflows/compare.md.
What should we keep, what could this project learn, and what could the playbook
learn from this project? Cite evidence, prioritize up to three improvements,
and reply in my language. Keep both repositories unchanged.
```

You can then say "Apply P1 locally" or "Open a draft MR for U1 in the playbook." Each command selects one change in one repository.

### Adopt the playbook

```text
Adopt the engineering standard from <URL or local path>.
Read README.md and workflows/adopt.md at the requested revision.
If I did not specify a revision, resolve the default branch once and pin its SHA.
Identify the stack from the project and my task. Include core and only relevant modules.
Preserve existing instructions, permissions, and commands. Write project files in English.
Verify the result. Summarize the revision, selected modules, and local exceptions in my language.
```

### Contribute an improvement

```text
Follow workflows/contribute.md in <playbook URL or recorded project source>.
Proposed improvement — <review ID and summary, or describe the lesson>.
Check whether it applies elsewhere. Use a fictional example.
Write the proposal in English. Keep application code and private data out of it.
Open a draft merge request on GitLab or a draft pull request on GitHub.
Leave merging and project upgrades to the owner.
```

## Choose modules

| Project | Rules to include |
| --- | --- |
| Any application, script, or library | [Core](core/base.md) is always included |
| React interface | [react](modules/react.md) |
| HTTP API, worker, or integration | [services](modules/services.md) |
| Speech recognition or recorded audio processing | [speech](modules/speech.md) |
| Web recorder with server-side processing | react + services + speech |

Choose modules by responsibility. TypeScript alone does not imply React. In a monorepo, map each module to specific paths. See [two project examples](examples/projects.md).

## Keep the standard and projects in sync

1. [Compare](workflows/compare.md) existing practice with the playbook. Keep stronger local requirements and look for gaps that affect real work.
2. [Contribute](workflows/contribute.md) a reusable lesson with a fictional example and a cheap check. Keep application commands, review gates, and policy in the application or its workspace.
3. After review, [adopt](workflows/adopt.md) or [update](workflows/update.md) one representative project at a pinned SHA. Review old, new, and local rules separately before expanding to other repositories. Existing pins stay valid; there is no automatic update.

## Repository guide

- [AGENTS.md](AGENTS.md) governs changes to the playbook itself. Applications use the [project snippet](templates/project.md).
- [Adoption](workflows/adopt.md) and [updates](workflows/update.md) are occasional tasks. During normal development, read the local copy.
- [Opt-in updates](workflows/automated-updates.md) check pinned rules locally or prepare a draft through an inactive consumer workflow template.
- [Project documentation](workflows/project-documentation.md) helps make existing sources and owners discoverable without moving documents or duplicating contracts.
- [Specifications](workflows/specification.md) make substantial work resumable from approved decisions and acceptance evidence, without requiring a spec for small changes.
- [Parallel development](workflows/parallel-development.md) assigns write areas, shared boundaries and integration ownership when work can proceed independently.
- [Decision authority](workflows/decision-authority.md) distinguishes approved implementation from authorized publication or execution and explains local overrides.
- [Task context](workflows/task-context.md) explains how to read tickets, linked decisions, and designs through approved MCP connectors and verify UI against the design system and rendered result.
- [Delivery](workflows/delivery.md) covers short draft PRs, CI, automated first-pass review, authorized task updates, and handoff. [Code review](workflows/review.md) explains how to check the current diff and write evidence-based feedback without noise. Use these workflows when useful, not as a required pipeline for every change.
- [Documentation impact](workflows/documentation-impact.md) maps changes to the sources worth reviewing, with a local structural link check (`python3 -B tools/check_docs.py`).
- [Contributions](workflows/contribute.md) and the [shared PR/MR template](.github/pull_request_template.md) help separate reusable lessons from project decisions. On GitLab, use the same text in the merge request description.
- The optional [bundle tool](tools/bundle.py) uses Python 3.9+ and the standard library. Markdown alone is enough for manual adoption.
- The [changelog](CHANGELOG.md) explains the impact of releases on existing projects.

The generated baseline contains only core and the selected modules. Local instructions, project documents, and the baseline remain available offline if stored locally. The workflows, templates, tools, and examples are optional upstream material: open the recorded source at the reviewed full SHA, or use a local checkout of that SHA. A project can review a newer procedure separately without changing its baseline pin. The implementation brief is not part of any application bundle.

Share the repository link once. Review updates when you next work on an affected area.
