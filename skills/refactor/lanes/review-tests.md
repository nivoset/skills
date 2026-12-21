# Review test readiness

Act as a fresh read-only subagent. Use only original requirements, baseline source and callers, current tests, production comparison to baseline and raw test results. Reject inherited author context. Do not edit or approve your own work.

1. Derive the observable contract from the evidence. Check that the production code is unchanged. Require a passing run of these exact tests against it, including relevant callers.
2. Map each important success, boundary and failure case to a test name and assertion. Identify a plausible regression each assertion would catch. Check returned values, errors and visible effects, including effects that must not occur.
3. Require deterministic, isolated tests. Reject skipped cases, bare execution, mock-only checks of private calls and assertions coupled to the proposed structure. Coverage percentages cannot substitute for evidence.
4. Match names to setup, action and outcome. Require behavior-first names under `test-name` and `naming`. Replace vague or internal descriptions in the affected scope. Use technical terms only for observable technical contracts.

Return `pass` only if every condition holds. Return `revise` with the missing cases or weak assertions when test work can close gaps. Return `blocked` for ambiguous behavior, changed production code, unavailable execution or unexplained failures. Include the case-to-assertion map and run evidence. Missing tests cannot pass.
