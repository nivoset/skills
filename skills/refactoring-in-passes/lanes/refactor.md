# Plan and refactor one chunk

Inputs: approved scope and paths, frozen public contract, affected callers, current test-readiness pass and check commands. Stop without production edits if the pass is missing or stale.

Record the proposed boundary, affected files and callers, behavior to preserve and verification commands before editing. Leave a block in place if extraction would obscure its purpose or create tighter coupling.

- Give each private function one responsibility. Keep related operations together and make inputs, effects and results easy to trace from the caller.
- Extract a complete responsibility into a specifically named file when it stands alone. Keep smaller local operations near their callers. Avoid generic utility collections.
- Apply `naming` to files, functions, parameters, imports and aliases. Use domain terms that distinguish effects from calculations and expose significant conditions. Parameterize real variation only. Do not force an abstraction.
- Preserve public names, paths, signatures and behavior outside explicit user authorization. Update affected private references together. Do not rewrite tests to accommodate a changed result.

Return changed paths and a list of every private function in this chunk, including existing functions and new helpers. Identify definitions, imports and caller ranges separately. Record untouched candidates and reasons. Keep the plan separate from reviewer inputs. If the scope or contract must expand, stop and return to mapping and readiness.
