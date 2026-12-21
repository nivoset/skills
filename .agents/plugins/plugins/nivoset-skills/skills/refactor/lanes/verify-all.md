# Verify the combined result

Inputs: final working snapshot, original project validation instructions, manifests, CI configuration and any required runtime prerequisites. Run after the last planned pass, not instead of targeted checks. Do not edit code or grade the changes.

1. Identify all test suites across the project, including separately invoked integration, end-to-end and workspace suites. Identify required build, static and other validation commands.
2. Run all tests and required checks against the final snapshot. Capture commands, exit statuses, executed suites, counts, failures, skips and unavailable prerequisites. Distinguish verified pre-existing failures from new failures without converting either into success.
3. Return the full evidence for a fresh combined contract review. If a required check failed, was skipped or could not run, report incomplete verification and the exact blocker. Never substitute an earlier full run or targeted results.

Investigate failures before sign-off. Route corrections through the affected pass, including renewed readiness when the baseline or tests change. Repeat affected helper checks, caller tests and independent reviews. Confirm each affected screen has a separate discovery and grading pass for its final file and behavior. Repeat both with fresh agents if a later pass changed either. After any edit, rerun the entire final round. Completion requires all required checks and independent gates to pass on the applicable code.
