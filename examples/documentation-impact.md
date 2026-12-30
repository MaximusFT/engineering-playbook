# Dashboard documentation impact examples

These alternatives illustrate reviewing [DASH-214](report-retry.md), not changes made in a consumer.

- **Behavior change.** Suppose the product owner later approves showing disabled Retry during a queue outage rather than hiding it. Record the new approved revision and affected criterion A1, specify the message and eligibility, and update the focused UI fixture and the report-usage explanation together. The earlier r3 wording and tests are not evidence for the new behavior.
- **No impact.** Extract the UI test fixture builder into a helper without changing the fixture data, runtime behavior, interfaces, architecture, decisions, or commands. Report “No documentation impact: the same fixtures and acceptance outcomes are exercised by the existing check.”
- **Stale reference.** After renaming the fictional setup page, an example still links to `../docs/old.md`. The missing-target fixture in [test_check_docs.py](../tests/test_check_docs.py) produces `examples/broken.md:1: missing local target`. Fix the pointer rather than restoring a second setup guide.
- **Structural pass, semantic failure.** A link to a settings file can be valid while the prose claims three attempts and the setting allows one. The structural fixture passes; a reviewer still compares the claim with the setting and behavior check. Never use green link checks as approval of product behavior.
