# Observability Review

## Purpose

Use this skill to investigate whether meaningful failures, risky actions, and important state changes are visible to engineers, operators, support, and auditors.

## When to Use

- Use for logging, metrics, tracing, alerts, audit trails, correlation IDs, admin visibility, and operator diagnosis gaps.
- Use when the user names a high-risk workflow, background job, integration, or regulated action.

## Scope Inputs

Inspect only the element and source scope assigned by the parent; do not broaden to the full codebase. Answer one assigned question and route adjacent concerns as handoffs.

## Core Rules

- Inspect runtime signals and failure surfaces before asking questions.
- Prefer existing tests and operational docs when present.
- Do not commit or patch code.
- If observability is hard to verify automatically, describe the minimum logging or audit checks needed.
- Use the shared severity, confidence, and finding schema from `vette`.

## Investigation Focus

Look for:

- missing logs on important failures
- logs without enough context to diagnose issues
- absent or weak audit trails for destructive or privileged actions
- missing traces or correlation IDs across async boundaries
- no operator signal for repeated retries or dead-letter paths
- no user-visible indication when background work fails
- tests that ignore observability requirements around important flows

Attack vectors to emphasize:

- silent failure
- background job failure
- external dependency failure
- observability gap
- configuration or environment assumption
- destructive action safety

## Workflow

1. State the resolved scope.
2. Map the important actions and failures that should leave diagnostic signals.
3. Inspect logs, telemetry hooks, audit records, jobs, and tests.
4. Verify whether support or engineering could detect and diagnose a failure.
5. Report the business and operational cost of hidden failures.

## Reporting

Return the shared vette critic result: inspected scope, commands actually run, and candidate findings, `no issue`, or `not assessable` with missing evidence. Each candidate gives location, observation, evidence, impact, confidence, smallest recommendation or question, and classification (defect, requirement/canon contradiction, clarity risk, taste preference, or unverified concern). Do not set final severity or produce a standalone report.

Treat missing observability around destructive actions, billing, permissions, and background jobs as high-risk even when the product still appears to function.
