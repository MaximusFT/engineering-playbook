# Adopt the playbook in an application

1. Find the application root. Check Git status, local instructions, manifests, and entry points. For a new project, use the task description. If the stack is unknown, start with core alone. Preserve other people's changes.
2. Locate the requested revision. In a local clone, run `git status -sb` and `git rev-parse HEAD` at the playbook root. Use a clean copy at the selected SHA. When reading through GitHub, use the same SHA for every file. Keep access tokens out of recorded URLs.
3. Choose modules from the README table. Check local decisions for conflicts. For example, an existing data library may already handle cancellation. Avoid adding infrastructure solely to match the playbook.
4. Create `docs/engineering/baseline.md` in the application. If the project already uses the playbook, follow the [update workflow](update.md). If an unrelated file occupies the path, choose an unused path and adjust the link. Assembly options appear below.
5. Add the [project snippet](../templates/project.md) to the root AGENTS.md or the project's established instruction file. Keep local content. Fill in every placeholder in English, use a relative link, and avoid duplicate sections. Check relevant nested instructions in monorepos. Keep the playbook's own AGENTS.md upstream.
6. Verify links, commands, language, and the diff. Explain how the rules apply to one typical task. Keep adoption focused on instructions. Leave application code, dependencies, workflows, and permissions unchanged. Follow the project's required checks and publication rules.

## Assemble with Python

Run the appropriate command from a clean playbook checkout. Replace the destination path as needed. On Windows, use `py -3` if necessary.

```sh
python tools/bundle.py react services --out "../my-app/docs/engineering/baseline.md"
python tools/bundle.py speech --out "../transcriber/docs/engineering/baseline.md"
python tools/bundle.py --out "../small-script/docs/engineering/baseline.md"
```

Omit `--out` to print the result. The tool creates missing directories and writes only to a new file. It performs no downloads, AGENTS.md edits, or Git operations. Record the full SHA separately in the project instructions. Review scripts from external repositories before running them.

## Assemble without Python

Start with `# Engineering Playbook`, then the version from VERSION and the module list, for example `Version 0.1.0 · core + react + services`. Append core/base.md followed by the selected modules/*.md in alphabetical order by filename. Separate parts with a blank line. Keep the English wording intact for easy version comparisons. See the [bundle test](../tests/test_bundle.py) for the exact format.
