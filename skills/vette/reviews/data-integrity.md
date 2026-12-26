# Data Integrity Review

## Purpose

Use this skill to investigate whether the system can lose data, corrupt records, create invalid state, or persist only part of an intended change.

## When to Use

- Use for persistence, transactions, migrations, imports, deletes, duplicate records, and rollback behavior.
- Use when the user names a model, repository, job, API mutation, or workflow that writes data.

## Scope Inputs

Inspect only the element and source scope assigned by the parent; do not broaden to the full codebase. Answer one assigned question and route adjacent concerns as handoffs.

## Core Rules

- Explore first, ask only if business intent cannot be inferred.
- Prefer read-only investigation and existing tests.
- Do not commit or repair code.
- Reuse current test patterns where possible. If stable write-path validation is missing, describe the minimum harness or fixture improvement needed.
- Use the shared severity, confidence, and finding schema from `vette`.

## Investigation Focus

Look for:

- partial writes
- missing transactions
- invalid state transitions
- duplicate creation paths
- unsafe migrations
- rollback gaps
- data deletion or archival mistakes
- import parsing failures
- persistence assumptions that tests do not verify
- background processing that leaves records half-updated

Attack vectors to emphasize:

- destructive action safety
- silent failure
- missing validation
- validation drift
- state-machine invalid transition
- race condition
- idempotency gap
- file, import, or export failure
- background job failure
- weak assertions around persisted state

## Workflow

1. State the resolved scope.
2. Map data models, write paths, transactions, and side effects.
3. Inspect mutation handlers, background jobs, migrations, and tests.
4. Verify whether persistence, rollback, and duplicate protection are actually tested.
5. Report business impact first, then root cause and suggested test coverage.

## Reporting

Return the shared vette critic result: inspected scope, commands actually run, and candidate findings, `no issue`, or `not assessable` with missing evidence. Each candidate gives location, observation, evidence, impact, confidence, smallest recommendation or question, and classification (defect, requirement/canon contradiction, clarity risk, taste preference, or unverified concern). Do not set final severity or produce a standalone report.

Document meaningful data loss or corruption risk even if the bug is not fully reproduced, provided the evidence supports at least `Likely`.
