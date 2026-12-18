## Engineering standard

- Source — <repository URL>, version <version>, commit <full SHA>.
- Updates (optional) — Manual by default. To opt in, follow `workflows/automated-updates.md` at a reviewed SHA and replace the Source line with a link to the authoritative `playbook-update.json`; do not keep two pins.
- Language — Write all project files, instructions, descriptions, code, comments, commits, issues, and PRs in English. Use each person's preferred language in chat. Record decisions in English. Follow the language policy in the local copy.
- Rules — Read the core and the sections relevant to the affected paths in the [local copy](docs/engineering/baseline.md). Consult the upstream repository for adoption, comparisons, updates, or contributions.
- Playbook requests — Resolve “my playbook” using the source above. Read its root `AGENTS.md` section “Understand the request” and choose the workflow from context in any language. Reuse the lesson just discussed. Do not ask for a path or a repeated explanation. Reviews and drafts stay in chat. Distinguish updating this project from changing the shared standard. Publish only on explicit request.
- Scope — <module to path mapping>. Core applies everywhere.
- Local decisions and exceptions — <applicable workspace or repository rule, rationale for any exception, and optional ADR link>. Keep these in local instructions, not in the generated baseline.
- Verification — <verified focused command and required checks, or link to local instructions>.
- Documentation (optional) — <existing README or index for behavior, owners, contracts and decisions>. To organize documents or record a lasting decision, open `workflows/project-documentation.md` and its forms at the recorded source and reviewed SHA. The baseline and stored project sources are offline; upstream forms and workflows are not bundled.
- Specifications (optional) — <local ticket or spec location and decision owner>. For substantial work or resumption, use `workflows/specification.md` at the reviewed SHA. Keep decisions and checks in the chosen project record.
- Parallel work (optional) — Use `workflows/parallel-development.md` at the reviewed SHA when splitting independent work. Record the common revision, write areas, integration owner and coordination channel in the spec or tracker.
- Delivery (optional) — <approved tracker, docs, design or UI library connectors; CI and reviewer conventions; or link to local instructions>. For shared procedures, consult the playbook's delivery, task context, and code review workflows at the reviewed revision. Record capabilities, not secrets or credentials.
- Resolve conflicts using the owner's explicit instructions and applicable workspace and repository rules. Keep stronger local controls and flag unresolved conflicts before applying changes. The playbook grants no permission to access data, spend money, publish, or deploy.
