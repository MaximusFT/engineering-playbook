## React

### Organize a feature

- Follow the installed framework's conventions. Keep a feature's screen, local components, calculations, and tests close together. A search feature might have `SearchPanel.tsx`, `useSearch.ts`, `rankResults.ts`, and `rankResults.test.ts` in `features/search/`. Create only the files you need.
- Let the screen connect data to actions. Components render props and report events. Extract pure transformations into ordinary functions when independent tests are useful. Use a hook for behavior that depends on React.
- Extract a component when it has a separate responsibility, changes independently, or has multiple uses. Move stable, feature-independent elements into shared UI. Avoid wrappers introduced solely to meet a line limit.
- Access authorized data through a client interface. Keep database drivers, server secrets, and privileged SDKs out of client code. Make server and client entry points clear in mixed applications.

### State and effects

- Keep state close to its owner. Derive filters, totals, and available actions from current data. Handle user actions in their event handlers.
- Use effects to synchronize with external systems such as subscriptions, timers, or DOM focus. Check dependencies, cleanup, and cancellation when the active object changes. Explain any necessary warning suppression.
- Decide which form fields should survive a change of object. If all state belongs to one object, consider using its identifier as a component key. Preserve edits during ordinary data refreshes.
- Guard both reads and late write completions. Before canceling a load or applying a response, check that the operation still belongs to the current context. Use a request generation when a key can recur.

### Quick check

For lists, check stable keys, the empty state, and keyboard access. For a switch from A to B, delay A, open B, and return A last. While B loads, old data must never appear to belong to B. Once B responds, its data should be visible and loading should finish. Control the response order in the test instead of sleeping for a fixed time.
