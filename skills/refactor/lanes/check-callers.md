# Exercise the changed behavior and its callers

Inputs: current revision and local changes, affected chunk, consumer paths, baseline test commands and case list. Run checks without editing source or tests.

Run the chunk's behavior tests and tests for all affected consumers, including indirect consumers of changed outputs. Include the named success, boundary and failure cases. Run relevant project checks for the changed paths. Capture what actually ran, not just the exit code.

Return the tested snapshot, commands, exit statuses, cases, skips and failure output. Flag missing, skipped or unavailable checks. Stop on failure and identify the failing case. Do not loosen an assertion or treat a partial run as approval. Send raw evidence to an independent contract reviewer.
