# Adopt the playbook in an application

1. Find the application root. Check Git status, local instructions, manifests, and entry points. For a new project, use the task description. If the stack is unknown, start with core alone. Preserve other people's changes.
2. Locate the requested revision. In a local clone, run `git status -sb` and `git rev-parse HEAD` at the playbook root. Use a clean copy at the selected SHA. When reading through GitHub, use the same SHA for every file. Keep access tokens out of recorded URLs.
3. Choose modules from the README table using the actual responsibilities of the affected paths. Read applicable workspace rules as well as repository and nested rules. Where the project already achieves the same result, keep its approach. For example, an existing data library may already handle cancellation. Keep stronger requirements and documented exceptions local; avoid adding infrastructure solely to match the playbook.
4. Create `docs/engineering/baseline.md` in the application. If the project already uses the playbook, follow the [update workflow](update.md). If an unrelated file occupies the path, choose an unused path and adjust the link. Assembly options appear below.
5. Add the [project snippet](../templates/project.md) to the project's established instruction file. Keep local content. Fill in every applicable placeholder in English, omit unused optional lines, use a relative baseline link, remove the template's `doc-check` marker, and avoid duplicate sections. Keep commands, approved connector and reviewer choices, project decisions, and exceptions in local instructions, not in the generated baseline. Keep the playbook's own AGENTS.md upstream.
6. Verify links, commands, language, and the diff. Confirm that the recorded source SHA and module names reproduce the local baseline. Explain how the rules apply to one typical task and which existing checks stay in force. Keep adoption focused on instructions. Leave application code, dependencies, workflows, and permissions unchanged. Follow the project's required checks and publication rules.

For a workspace with separate repositories, start with one representative project. Preserve shared workspace instructions and give each adopting repository its own pin and applicable modules. Review the pilot before expanding; neither the workspace nor another project updates automatically.

To improve documentation discoverability separately, use the [documentation guide](project-documentation.md). Link sources in place; adopting the baseline does not require a documentation reorganization.

Adoption is manual by default. To migrate the source line to a manifest or schedule checks, follow the separate [opt-in procedure](automated-updates.md).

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
