## Plan steps

The final plan is projected from `plan-step` artifacts. Each records `id`, `objective_ids`, `question_ids`, `owner`, `decider`, `inputs`, `actions`, `outputs` (artifact IDs and document paths), `exit_criterion`, `redirect_if`, `verification`, `depends_on`, `effort` (Fibonacci signal), and `risks`. See `planning-outputs.md`.

## Sensitive evidence and retention

Persist only the evidence needed to support the board. Redact secrets, credentials, personal data, and unrelated sensitive content before writing, indexing, or forwarding it to a specialist. A dispatch may not widen its role's recorded path or data permissions merely because additional context would be convenient.

Deferred and historical artifacts remain available for traceability only while the temporary board exists. Cleanup may remove the entire board. If work must continue beyond that cleanup boundary, obtain authorization to promote a compact handoff or final deliverable; otherwise treat loss of temporary history as expected. On resume without the board, reconstruct current state from authoritative inputs and identify any event history, disagreement state, or deferred context that could not be recovered.

## Islands and joins

An island record includes `island_id`, scope, parent board version, artifact IDs, local agenda, shared invariant IDs, exit condition, owner, status, and join point. Specialists on separate islands may run concurrently only when they cannot mutate the same decision or invalidate one another's assumptions without a recorded join.

At a join point:

1. compare each island's base with the current parent version;
2. test every shared invariant;
3. preserve cross-island contradictions as new artifacts;
4. run the integration activation;
5. merge through normal versioned events.

A blocked island does not block siblings. Promote the block to the parent only when it affects a parent outcome, evaluation criterion, material decision, or shared invariant.

## Control signals and learning

When estimates help scheduling, `control.yaml` may track:

```yaml
signals:
  domain_difficulty:
    value: 8
    scale: fibonacci
    evidence_event_ids: [event-019, event-021]
  scope_confidence:
    value: medium
    evidence_event_ids: [event-018]
  solution_confidence:
    value: low
    evidence_event_ids: [event-019]
```

Use Fibonacci values `1, 2, 3, 5, 8, 13, 21` only as comparative difficulty signals. Confidence values are `low`, `medium`, or `high`. A change is invalid without causal event IDs. Do not combine these into an automatic truth or readiness score.

After an activation completes, record whether it produced the expected delta, a different useful delta, no material delta, or duplication. This history may inform later scheduling and role design. It cannot silently rewrite trigger rules or grant a role more authority.

## Cycle note

`iterations/<cycle-id>.md` contains only information useful for review and resumption:

- starting and ending board versions;
- observed delta and triggered activation IDs;
- selected focus and why;
- dispatches and contribution statuses;
- applied event IDs;
- implication sweeps opened, updated, or closed, including coverage balance changes;
- sidebars opened, harvested, or abandoned, and parking-lot changes;
- roster changes (recruited, benched, merged) and the reason;
- strategy shift or stall result;
- remaining agenda and next resume trigger.

Do not store private chain-of-thought. Record decisions, evidence, concise rationale, and observable outcomes.

## Readiness validation

Before `parent-ready`, verify:

- outcome, non-goals, evaluation criteria, and material constraints are explicit;
- central behaviors and live hypotheses are represented at the right abstraction levels;
- every material claim is evidence-linked, authorized, or explicitly unverified;
- current blockers and human-required questions name affected IDs and re-entry conditions;
- material changes have case-family boundaries recorded or evidence that no related family exists;
- known family members are accounted for under consistent relevant dimensions, with unexplained exceptions represented as open cases;
- no global block was inferred from an island-only problem;
- the agenda contains no unresolved activation that could materially reframe the parent.

Before `final-ready`, additionally verify:

- the requested downstream artifact exists and traces back to board artifacts;
- all joins and required current-snapshot reviews completed;
- every material case-family record is balanced; no case remains `required` or `research`, and every `duplicate` points to a canonical case with a nonblocking disposition;
- no unresolved material disagreement, stale contribution, or authority decision remains;
- rejected and superseded alternatives retain rationale and reopening conditions;
- the final completeness delta triggered no additional required activation.

Budget exhaustion, an empty current roster, or all dispatched agents returning are not readiness conditions.
