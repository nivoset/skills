## Knowledge-source definitions

Each role in `roles.yaml` has a stable identity and an observable activation contract:

```yaml
- role_id: behavior-boundary-reviewer
  speciality: user-visible boundaries and recovery
  goal: every affected behavior has evidence-backed success, failure, and recovery outcomes
  trigger:
    all:
      - artifact_type: behavior
        changed_since_last_cycle: true
      - missing_relation: requires-review
  requires: [current-board, affected-behaviors, cited-evidence]
  may_propose: [behavior, finding, question, relation]
  completion: every affected behavior is reviewed with evidence or marked unverified
  blocking: a material user outcome has no defined failure or recovery behavior
  authority: propose-only
  default_bound: <time, cost, or attempt limit>
  fallback: local bounded review or human-required question
```

The `goal` is mandatory and definitive: it states the observable board change the role is accountable for producing within scope. It is not a topic, activity, or aspiration. The controller validates `passed` against the goal and converts any unmet part into a blocking or follow-up artifact.

Triggers must be inspectable against board state. Avoid triggers such as “when useful” without naming who judges usefulness and from which evidence. A new role may be registered during a run when a board change exposes expertise the current registry does not cover. Record the event that justified its introduction.

An implication-sweep role may propose `case-family` and `case-disposition` updates. It should complete only when the family boundary is evidence-backed or explicitly unverified, all known members are accounted for, relevant dimensions have dispositions, and unexplained exceptions have become cases. A required case, unresolved research case, or missing family member creates an activation; the sweep itself does not authorize expanding product scope.

## Knowledge-source activation record

An agenda entry in `control.yaml` represents an opportunity, not a dispatch:

```yaml
- activation_id: ksar-023
  created_by_event: event-019
  base_version: 7
  trigger_ids: [finding-missing-recovery]
  role_id: behavior-boundary-reviewer
  island_id: onboarding-recovery
  question: What observable recovery behavior is required after partial completion?
  expected_delta: resolve or split question-recovery-contract
  affected_ids: [question-recovery-contract]
  prerequisites: []
  priority_signals:
    safety_or_authority: false
    central_contradiction: true
    information_gain: high
    unblocks: [behavior-retry, slice-recovery]
    evidence_ids: [event-019]
  bound: <deadline or attempt limit>
  state: eligible
  disposition: null
```

Agenda states are `eligible`, `selected`, `dispatched`, `completed`, `blocked`, `expired`, `superseded`, and `rejected`. Retain unselected activations until their trigger is no longer true or a control decision disposes of them.

The `executive` section of `control.yaml` holds priorities, focus decisions, activation records, and dispatch scheduling. The `meta-plan` section holds the current problem framing, reasoning method, global policies, evaluation criteria, and strategy changes. The controller records each focus decision with the candidate activation IDs, selected IDs, current board version, rationale, resource bound, strategy, expected delta, and later the observed delta. This is control evidence and supports stall detection and learning.

## Contribution return contract

Every delegated contribution returns:

```yaml
contribution_id: contribution-<stable-id>
board_id: <board-id>
base_version: <version received>
cycle_id: <cycle-id>
role_id: <stable role ID>
activation_id: <KSAR ID>
status: passed
operation: challenge
target_ids: [hypothesis-routing-by-risk]
artifacts: []
relations: []
case_family_updates: []
evidence:
  - id: evidence-<stable-id>
    source: <path, symbol, test, command, decision, or URL>
    result: <observation, not interpretation>
    version_or_retrieved_at: <version, commit, or timestamp>
    local_verification: <result or not-applicable>
uncertainty: <remaining uncertainty or none>
implication: <what changes if accepted>
new_trigger_conditions: []
changed_paths: []
```

Allowed `status` values are `passed`, `failed`, and `blocked`. Allowed operations are `propose`, `support`, `challenge`, `refine`, `split`, `connect`, `answer`, and `retract`.

`passed` means the role completed its bounded investigation, not that its proposal is accepted. `blocked` names the missing input, affected IDs, owner, and re-entry condition. `failed` records the attempted method, failure evidence, and whether one safe retry is meaningful.

Separate evidence from interpretation inside proposed artifacts. Unsupported material claims are `unverified`; they cannot satisfy readiness merely because the role is confident.

## Applying contributions

Before applying a contribution, the controller checks:

1. the return schema and role authority;
2. evidence existence, scope, version, and freshness;
3. that every target artifact or case-family ID exists or is explicitly proposed in the same contribution;
4. whether target artifacts or dependencies changed after `base_version`;
5. whether the operation creates or resolves a conflict;
6. whether case-family membership, relevant dimensions, equivalence evidence, or shared invariants changed;
7. whether new trigger conditions should create agenda entries, including required or research cases exposed by an implication sweep.

If the board advanced but the targets and dependencies did not change, the controller may apply the contribution and record `stale-base-validated`. If relevant state changed, mark it `rebase-required` and obtain a refreshed review. Never silently reinterpret stale output against the new board.

Applying a contribution creates one immutable event, updates the materialized snapshot, and increments the board version exactly once. Invalid contributions remain dispatch evidence but do not become domain-board facts.

Rollback is a new compensating event that identifies the reverted event or snapshot version and explains why. Never delete or rewrite event history to make the board appear as though the reverted decision never existed.

## Back-and-forth thread

A challenge thread is represented by relations and events rather than overwritten prose:

```text
hypothesis A
  <- challenges — finding B
  <- responds-to — refinement A2
  <- supports/challenges — evidence C
  <- supersedes — accepted hypothesis A3
```

The controller should schedule a response when the challenge is material and the original rationale can still add information. It should not force a reply when decisive evidence already falsifies the proposal or the proposal owner is unavailable and an equivalent role can assess it.

Open a disagreement room (a sidebar of kind `disagreement`, see Sidebars below) when independently supported artifacts conflict on facts, required behavior, authorization, or safety. A room records:

- room ID and affected artifact IDs;
- strongest supported form of each position;
- evidence that would discriminate between them;
- response and investigation activations;
- decision authority and owner;
- closure condition and re-entry condition;
- resolution, rationale, evidence, and any preserved dissent.

Do not close a disagreement through majority vote, confidence averaging, or last-writer-wins. Evidence may settle factual disagreements. The named authority settles value or tradeoff decisions after the evidence is visible.
