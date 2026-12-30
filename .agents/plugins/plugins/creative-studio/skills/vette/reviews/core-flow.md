# Core Flow Review

## Purpose

Use this skill to investigate whether the most important user journeys actually work from entry point to persisted outcome.

## When to Use

- Use for sign-up, onboarding, checkout, content creation, submission, approval, export, setup, or other primary workflows.
- Use when the user names a screen, route, funnel, or business process.

## Scope Inputs

Inspect only the element and source scope assigned by the parent; do not broaden to the full codebase. Answer one assigned question and route adjacent concerns as handoffs.

## Core Rules

- Trace the whole path, not isolated methods.
- Prefer read-only investigation and existing tests.
- Do not commit or repair code.
- If end-to-end confidence is weak because current tests are fragmented, propose the minimum stable coverage needed.
- Use the shared severity, confidence, and finding schema from `vette`.

## Investigation Focus

Look for:

- happy-path breakage
- silent success states
- missing final persistence or side effects
- copy that promises behavior the system does not deliver
- steps that work individually but fail as a flow
- redirect, refresh, or retry paths that lose user progress
- state changes that end in the wrong terminal state

Attack vectors to emphasize:

- core flow happy-path breakage
- silent failure
- unhandled exception
- swallowed error
- missing validation
- state-machine invalid transition
- external dependency failure
- product copy mismatch
- negative-path and regression test gaps

## Workflow

1. State the resolved scope.
2. Identify the intended user journey from code, docs, copy, and tests.
3. Trace the workflow through UI, API, persistence, and side effects.
4. Verify whether success states reflect real completion.
5. Document where the flow breaks, misleads, or ends incompletely.

## Reporting

Return the shared vette critic result: inspected scope, commands actually run, and candidate findings, `no issue`, or `not assessable` with missing evidence. Each candidate gives location, observation, evidence, impact, confidence, smallest recommendation or question, and classification (defect, requirement/canon contradiction, clarity risk, taste preference, or unverified concern). Do not set final severity or produce a standalone report.

Prioritize issues that break the user journey even when the underlying technical defect seems small.
