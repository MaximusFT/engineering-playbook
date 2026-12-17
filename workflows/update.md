# Update one application

## Prompt for the agent

```text
Compare this project's pinned playbook with <tag, SHA, or current default branch>.
Follow workflows/update.md. Show only changes that affect this project and any
conflicts with local rules. Wait for my decision before applying changes.
```

## Procedure

1. Read the source, SHA, selected modules, and local exceptions in the application. Rebuild the old bundle from its SHA and compare it with the local copy after normalizing line endings. If the SHA is unavailable or the copy contains edits, preserve local work and explain the differences.
2. Read CHANGELOG.md at the new revision. Build the same modules at the new SHA in a temporary file outside the project. Leave new modules out unless requested. Compare the files with `git diff --no-index -- old.md new.md`. Exit code 1 means the files differ.
3. Summarize affected areas, required code changes, and conflicts in the user's preferred language. Use English for any written project record. If only unrelated modules changed, consider keeping the existing revision. Check local exceptions when the format changes or a rule disappears.
4. When the owner requests the update, apply the reviewed differences and update the version and SHA together. Preserve local decisions in project instructions. Review the diff and run required checks. Plan any application refactoring separately.
5. To return to an earlier revision, repeat the comparison with the previous SHA. Each application updates independently.
