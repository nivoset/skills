# Financial Correctness Review

## Purpose

Use this skill to investigate whether money-moving or account-balancing logic can double-charge, misstate balances, drift from subscription state, or silently fail.

## When to Use

- Use for payments, invoices, subscriptions, credits, refunds, usage metering, and billing state transitions.
- Use when the user names a checkout flow, billing route, webhook, ledger model, or finance-related integration.

## Scope Inputs

Inspect only the element and source scope assigned by the parent; do not broaden to the full codebase. Answer one assigned question and route adjacent concerns as handoffs.

## Core Rules

- Explore code, tests, contracts, and provider docs in the repo before asking questions.
- Prefer existing tests and fixtures.
- Do not commit or patch code.
- If stable financial verification is not possible with current tests, explain the minimum regression coverage needed.
- Use the shared severity, confidence, and finding schema from `vette`.

## Investigation Focus

Look for:

- duplicate charges or refunds
- missing idempotency keys
- subscription state drift
- invoice generation gaps
- retries that repeat side effects
- partial success across payment and persistence boundaries
- balance, credit, or metering mismatch
- webhook replay issues
- accounting-sensitive rounding or state transition mistakes

Attack vectors to emphasize:

- payment and billing correctness
- silent failure
- state-machine invalid transition
- race condition
- idempotency gap
- external dependency failure
- background job failure
- configuration or environment assumption
- negative-path gaps in billing tests

## Workflow

1. State the resolved scope.
2. Map payment flows, billing state, retries, webhooks, and side effects.
3. Inspect handlers, jobs, provider adapters, and tests.
4. Check whether tests prove the business outcome rather than only status codes or mock calls.
5. Report business impact, likely financial exposure, and the smallest useful regression suite additions.

## Reporting

Return the shared vette critic result: inspected scope, commands actually run, and candidate findings, `no issue`, or `not assessable` with missing evidence. Each candidate gives location, observation, evidence, impact, confidence, smallest recommendation or question, and classification (defect, requirement/canon contradiction, clarity risk, taste preference, or unverified concern). Do not set final severity or produce a standalone report.

Treat a missing negative or idempotency test around important billing behavior as a real finding when it creates false confidence.
