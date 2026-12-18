# Update one application

This manual procedure applies to all projects. For projects that explicitly opt in, the [automated procedure](automated-updates.md) checks the same pinned baseline without granting permission to remove local controls or merge a proposal.

## Prompt for the agent

```text
Compare this project's pinned playbook with <tag, SHA, or current default branch>.
Follow workflows/update.md. Show only changes that affect this project and any
conflicts with local rules. Wait for my decision before applying changes.
```

## Procedure

1. Read the source, SHA, selected modules, and local exceptions. Capture the old pin for rollback. Rebuild the old bundle from that SHA and compare it with the current local baseline after normalizing line endings.
2. Resolve the requested target once to a full SHA. Read its CHANGELOG.md and build the same modules at that SHA in a temporary file outside the project. Use each revision's own bundle format. Do not select new modules unless requested. If an existing module is unavailable, stop before editing and explain the migration choice.
3. Compare old upstream to new upstream for incoming changes and old upstream to local for project-specific edits. For example, use `git diff --no-index -- old.md new.md` and `git diff --no-index -- old.md local.md`; exit code 1 means the files differ. Check the incoming rules against applicable workspace and repository instructions, not just against the baseline. If the old SHA cannot be rebuilt, any comparison against the local file is preliminary; do not overwrite it or repin without an agreed reconciliation.
4. Preview what applies, what conflicts, and what would remain local, in the user's preferred language. If only unrelated modules changed, consider keeping the existing pin. A changed rule is not authorization to change application code or remove a stronger local control.
5. When the owner requests the update, replace a clean baseline with the new bundle and update its recorded version and full SHA in the same project change. If the baseline diverged, review each local edit first: preserve project decisions in local instructions, reconcile conflicts explicitly, and leave the baseline and pin unchanged if a material conflict remains. Do not silently drop local edits or label a locally modified file as a clean bundle.
6. Verify that the new pin reproduces the baseline, the link and module mappings remain valid, and local decisions and required commands survived. Review the diff and run applicable project checks. Report the old and new SHA. Roll back by comparing and applying the previous pin and corresponding bundle through the same procedure; keep unrelated local changes.

Each project updates independently. In a workspace, start with one project that exercises the changed rule, and expand only after verifying that project's fit. A lesson submitted upstream does not update any project; adoption or a pin update is a separate, reviewed change.
