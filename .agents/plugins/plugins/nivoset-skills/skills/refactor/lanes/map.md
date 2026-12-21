# Map one responsibility

Inputs: authorized scope, baseline source and callers, project check instructions, previously visited areas and any explicit contract changes.

1. List unvisited areas with a concrete readability or duplication problem. Choose one bounded responsibility with identifiable callers. Prefer high impact with low coupling. Among comparable candidates, look first at files with 200 or more lines of code. Prefer files under 100 lines where natural, but size alone never justifies a pass. Stop when no worthwhile candidate remains.
2. Capture the starting revision and relevant local changes. Preserve unrelated work. Identify production paths, consumers, dependencies, private functions, tests and exact targeted and full validation commands.
3. Record the public contract from source, documented requirements and real uses. Include import paths, exports, signatures, defaults, accepted inputs, results, ordering, errors and visible side effects. Cite the evidence for each relevant success, boundary and failure case. Separate explicit user authorizations from proposed changes.
   - For each affected screen, identify its main component file, even when only a supporting module changes. Record what users see and do, significant states, triggers, outcomes and interactions between behaviors. Cite original evidence. Keep this inventory out of blind reader inputs.
4. Run the focused and caller tests before editing. Record command, exit status, cases run, failures and skips. If tests do not exist, identify the closest runnable public boundary for the test writer.

Return the bounded scope, baseline evidence, contract cases, private function list and commands. Report conflicting expectations or unexplained failures as `blocked`. Do not change production code or infer new requirements from a suspected bug.
