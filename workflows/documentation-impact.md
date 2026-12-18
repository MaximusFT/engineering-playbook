# Check documentation impact

During delivery and review, ask what a reader could get wrong after this diff. In the existing task, change description or handoff, name the material you updated, a specific blocker and owner, or a short no-impact reason. Scale the check to the change; do not create a new record for an internal fix.

| Change | Check the authoritative material |
| --- | --- |
| User behavior | Update the agreed spec or ticket and acceptance checks; update current usage if users need it. |
| Interface | Update the schema or other authoritative contract; trace consumers and run applicable generation and compatibility checks. |
| Component boundaries | Update the architecture reference and ownership map. |
| Reversed decision | Write and link a superseding ADR; retain the old rationale. |
| Setup or usage | Verify and update the actual commands, prerequisites and troubleshooting instructions. |

Update affected sources with the change. If a source is blocked (for example, the contract owner must publish the schema), name the exact source, missing action and owner and carry that risk into review. Do not replace authoritative sources with local copies. Reuse project-defined generation, contract and documentation checks rather than inventing a duplicate check.

## Structural check

For this repository, run `python3 -B tools/check_docs.py` from the root. The tool reads Markdown, checks common inline Markdown links and reference definitions for existing local targets, and checks ATX heading fragments in Markdown targets. It reports the source file and line number and exits `1` for structural findings, `2` for input or read errors. It is not a complete Markdown renderer: it ignores ordinary fenced code, inline code and comments, does not validate reference-label use, and makes no network requests for external URLs. Use ordinary relative links and ATX headings for links you want checked.

Use code formatting for fictional project paths, commands and IDs that do not exist in this repository. A reusable template may annotate a concrete consumer-relative destination on its link line with `<!-- doc-check: consumer-path path/to/file.md -->`. The exact target alone is skipped and only in `templates/`; remove the marker when instantiating the template and verify the actual link in the consumer. For semantic review, trace important claims to the current behavior, agreed criteria, executable checks or authoritative contracts.

See [the dashboard examples](../examples/documentation-impact.md) for impact, no impact and a structural failure.
