# External Integrations Review

## Purpose

Use this skill to investigate whether third-party dependencies fail safely, visibly, and consistently.

## When to Use

- Use for external APIs, SDKs, webhooks, auth providers, storage services, messaging platforms, and file or export integrations.
- Use when the user names a vendor, adapter, client, webhook, or sync process.

## Scope Inputs

Inspect only the element and source scope assigned by the parent; do not broaden to the full codebase. Answer one assigned question and route adjacent concerns as handoffs.

## Core Rules

- Inspect provider interactions, retries, timeouts, and fallback behavior before asking questions.
- Prefer existing mocks, fixtures, and integration-specific tests where they are trustworthy.
- Do not commit or repair code.
- If current tests over-mock the provider boundary, explain the minimum stable contract coverage needed.
- Use the shared severity, confidence, and finding schema from `vette`.

## Investigation Focus

Look for:

- timeout handling gaps
- malformed or partial responses
- non-200 response handling
- auth expiration or credential drift
- rate limiting behavior
- retry exhaustion
- partial success where local and remote state diverge
- sync jobs that silently fall behind
- tests that mock away the behavior they claim to verify

Attack vectors to emphasize:

- external dependency failure
- silent failure
- unhandled exception
- swallowed error
- file, import, or export failure
- background job failure
- configuration or environment assumption
- mock honesty

## Workflow

1. State the resolved scope.
2. Map provider calls, inbound events, retries, and fallbacks.
3. Inspect adapters, consumers, jobs, and tests.
4. Verify whether failures are surfaced, retried appropriately, and kept consistent with local state.
5. Report impact on users, operators, and downstream systems.

## Reporting

Return the shared vette critic result: inspected scope, commands actually run, and candidate findings, `no issue`, or `not assessable` with missing evidence. Each candidate gives location, observation, evidence, impact, confidence, smallest recommendation or question, and classification (defect, requirement/canon contradiction, clarity risk, taste preference, or unverified concern). Do not set final severity or produce a standalone report.

Treat overly fake integration tests as findings when they create false confidence around important business behavior.
