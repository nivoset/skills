# Plan and refactor one chunk

Inputs: approved scope and paths, frozen public contract, affected callers, current test-readiness pass and check commands. Stop without production edits if the pass is missing or stale.

Record the proposed boundary, affected files and callers, behavior to preserve and verification commands before editing.

Prefer files under 100 lines of code. Aim for under 200 where practical. Remove dead code and duplication first, then separate distinct responsibilities. Keep a larger file when splitting would obscure behavior or increase coupling. Never compress formatting or scatter related code just to hit a number.

- Give each private function one responsibility. Keep related operations together and make inputs, effects and results easy to trace from the caller.
- Extract a complete responsibility into a specifically named file when it stands alone. Keep smaller local operations near their callers. Avoid generic utility collections.
- Apply `naming` to files, functions, parameters, imports and aliases. Use domain terms that distinguish effects from calculations and expose significant conditions. Parameterize real variation only. Do not force an abstraction.
- Preserve public names, paths, signatures and behavior outside explicit user authorization. Update affected private references together. Do not rewrite tests to accommodate a changed result.

## Behavior-first composition

Keep the main page or screen component readable as a map of what users see and do. Show how named actions, state, hooks and child components connect. Extract implementation details, not the relationships between primary behaviors. A clear page takes priority over the line target.

For example, `onClick={() => exportOrders(visibleOrders)}` shows which orders the user exports. Keep filtering, cancellation and export identifiable in the page rather than routing them all through `useOrdersPage()` and `<OrdersView {...page} />`. A focused `useCancelOrder()` can compose confirmation, mutation and refresh hooks for that one action. Avoid moving every detail back into the page.

## Handoff

Return changed paths, affected screen entry files and every private function in this chunk, including existing functions and new helpers. Identify definitions, imports and caller ranges separately. Record untouched candidates and reasons. Keep the plan separate from reviewer inputs. If the scope or contract must expand, stop and return to mapping and readiness.
