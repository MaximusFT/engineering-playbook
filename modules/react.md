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

### Verify the user flow

- Where applicable, distinguish loading, empty, error, and denied states from successful data. Verify recovery or retry and use the project's shared controls and design tokens rather than creating variants of established UI.
- For design work, inspect the approved frame and the matching component and token in the project's design-system guide or Storybook. Use approved design or UI library connectors when available. Compare the rendered result at relevant viewport sizes and states, including typography, spacing, alignment, and interaction. State what could not be verified instead of guessing exact values from a screenshot.
- Test pure transformations separately. In component tests, observe what the user sees or can do; cover whether special handling applies without repeating every transformation case. For changes that depend on layout, browser behavior, or multiple screens, use the project's browser check in an isolated test environment. Report when browser verification was not run.

### Quick check

For lists, check stable keys, the empty state, and keyboard access. For a switch from A to B, delay A, open B, and return A last. While B loads, old data must never appear to belong to B. Once B responds, its data should be visible and loading should finish. Control the response order in the test instead of sleeping for a fixed time.
