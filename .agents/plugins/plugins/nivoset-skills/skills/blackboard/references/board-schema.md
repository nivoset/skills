## Design intent

The domain board stores the evolving problem and partial solutions. The control board stores opportunities to reason about that state and the decision about which opportunity receives attention next. Specialists do not form a fixed pipeline. A board event may trigger a specialist that was irrelevant one cycle earlier.

The controller is the only board writer. Specialists receive a versioned snapshot and return proposed events. This keeps material communication inspectable and prevents concurrent agents from silently overwriting one another.

## Files

```text
.tmp/planning/
└── blackboard/
    └── <board-id>/
        ├── board.yaml
        ├── roles.yaml
        ├── control.yaml
        ├── dispatch.yaml
        ├── events/
        │   └── <applied-version>-<event-id>.yaml
        ├── objectives.yaml
        ├── decisions/
        │   └── <decision-id>.yaml
        ├── sidebars/
        │   └── <sidebar-id>.yaml
        ├── parking-lot.yaml
        ├── documents/
        │   └── <projected drafts: .feature, .md, .mmd>
        └── iterations/
            └── <cycle-id>.md
```

`.tmp/planning/` is the generic root for temporary planning work. `blackboard/` is this skill's namespace; other planning workflows may use sibling namespaces without mixing their schemas or lifecycle state. Verify that `.tmp/` is excluded by the repository ignore rules before creating the board. If it is not ignored, do not write the board until the temporary-root policy is corrected or the user authorizes another safe temporary location.

- `board.yaml` is the materialized current domain-board snapshot.
- `roles.yaml` contains reusable and dynamically introduced knowledge-source definitions.
- `control.yaml` contains the mode, roster and coverage matrix, contribution ledger, current agenda, focus, strategy, signals, and run budget.
- `dispatch.yaml` records planned and actual delegated work.
- `events/` is immutable history and the source for reconstructing why the snapshot changed.
- `objectives.yaml` holds the mission, objective tree, non-goals, and evaluation criteria.
- `decisions/` holds decision records (MADR fields plus Y-statement and stances).
- `sidebars/` preserves disagreement rooms and working or verification sidebars through harvest.
- `parking-lot.yaml` holds parked items and their dispositions.
- `documents/` holds draft domain documents (Gherkin, diagrams, ADR drafts) until promoted.
- `iterations/` contains concise human-readable deltas, not hidden reasoning transcripts.

Do not create placeholder files. Create each artifact when its first real record exists.

Never commit files under `.tmp/planning/`. When the user explicitly requests a durable deliverable, derive it from the accepted snapshot and write only that projection to the user-approved permanent location. Record the source board version and destination as a promotion event before the temporary state is cleaned.

## Board snapshot

`board.yaml` contains:

```yaml
board_id: board-<stable-id>
version: 1
parent_version: null
updated_at: <timestamp>
status: exploring
scope:
  statement: <bounded scope>
  non_goals: []
  authority: <named decision authority>
evaluation_criteria: []
artifacts: []
case_families: []
islands: []
relations: []
open_questions: []
```

Allowed in-progress `status` values are `exploring`, `waiting`, and `budget-exhausted`. A completion projection uses `parent-ready`, `final-ready`, or `blocked` as defined in `SKILL.md`. A board may contain blocked islands while its overall status remains `exploring`.

### Domain artifact

Every entry in `artifacts` is typed and located on both a functional plane and an abstraction level:

```yaml
- id: hypothesis-routing-by-risk
  type: hypothesis
  plane: plan-abstractions
  level: designs
  island_id: parent
  revision: 2
  state: contested
  statement: <one falsifiable or decision-relevant statement>
  evidence_ids: [evidence-current-routing]
  authority: <who may accept or reject this kind of item>
  created_by: role-architecture
  created_at: <timestamp>
  last_event_id: event-014
```

Useful `type` values include `objective`, `option`, `document`, `plan-step`, `goal`, `non-goal`, `constraint`, `observation`, `evidence`, `question`, `hypothesis`, `alternative`, `behavior`, `risk`, `dependency`, `decision`, `finding`, `capability`, `slice`, and `evaluation-criterion`. Extend the vocabulary only when the new type changes validation, authority, or routing.

Domain artifacts use the `knowledge`, `plan-abstractions`, or `emerging-plan` plane. Their abstraction level is `outcomes`, `designs`, `behaviors`, or `delivery`. This permits movement both across levels and between evidence, candidate structure, and the partial plan. Executive and meta-plan records live in `control.yaml` rather than being disguised as domain conclusions.

Allowed artifact `state` values are `proposed`, `accepted`, `contested`, `rejected`, `superseded`, `deferred`, and `blocked`. `accepted` means accepted by the recorded authority, not merely repeated by several roles.

A `deferred` artifact additionally records `owner`, `authority`, `rationale`, `expires_at`, `affected_ids`, and `reentry_condition`. Expiry reopens the artifact; it never silently accepts it. Work required for correctness, safety, or authorization remains blocking unless the proper authority explicitly changes the scope that made it required.

### Typed relation

```yaml
- from: finding-missing-recovery
  type: challenges
  to: hypothesis-happy-path-sufficient
  event_id: event-019
```

Prefer `supports`, `challenges`, `responds-to`, `refines`, `depends-on`, `blocks`, `answers`, `derived-from`, `supersedes`, `duplicates`, `requires-review`, `same-family-as`, `shares-invariant-with`, `can-regress`, and `counterexample-to`. Preserve both nodes when creating a relation. Semantic cleanup may change the derived snapshot only after equivalence, traceability, and reversibility have been checked; the events remain immutable.
