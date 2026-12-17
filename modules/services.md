## APIs, workers, and integrations

- A handler validates input, establishes the permitted data scope, calls an operation, and builds the response. Keep domain decisions in testable functions. Isolate storage and provider protocols where they differ from the application model.
- In multi-user systems, check permissions on the server for every operation. Carry the verified scope into queries, background jobs, cache keys, and results. Test denial for a second synthetic user.
- Define timeouts, cancellation, and retry behavior for external calls. Before retrying a write, establish what happens to duplicates. When the outcome is unknown, check the result first if the service allows it.
- For polling, avoid overlapping requests or explicitly handle concurrency and discard stale responses. Stop scheduling work when a subscription ends.
- Preserve the source, units, time, and coverage of data when they affect decisions. Distinguish unavailable values from zero. Return only the fields the client needs.
- For storage changes, check existing records, repeated execution, and compatibility during the transition. Establish recovery steps and required approvals before irreversible operations.

### Quick check

Replace the external service with a local response. Check the normal result and the most consequential failure for this operation, such as a duplicate event, delay, denied access, or incomplete response. For example, processing the same queue job twice should produce one intended outcome.
