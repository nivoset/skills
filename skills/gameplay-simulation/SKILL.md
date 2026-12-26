---
name: gameplay-simulation
description: "Define or diagnose game mechanics and autonomous worlds. Use for player feedback, NPC priorities, task reservations, resources, ecology, economy, saves and recovery."
---

# Gameplay and Simulation

## Run this group

When directly invoked, coordinate a small specialist team for each substantive step. Read [the step workflow](references/step-workflow.md) first. When already delegated, act as the assigned specialist only. Never recursively fan out.

For a resource task, pair an NPC scheduling specialist with a resource accounting specialist on the same trace. For an interruption add a recovery specialist to challenge ownership on resume.

**Trigger and outcome.** A rule, AI decision, resource flow, interaction, state change or recovery path is introduced or disputed. Return a testable behavior model with explicit responsibilities and failure paths.

1. State player intention, NPC incentive, information available, meaningful choice, expected feedback and success. Identify the source of truth for each resource and distinguish consumption, replenishment and repair.
2. Map states using actor, precondition, action, reservation, inventory change, visible feedback, exit and recovery. Include timing and units. Separate navigation, animation events and authoritative state commits. Specify what happens on simultaneous requests, no eligible worker, blocked destination, interruption, cancellation, retry and reload when relevant.
3. Walk through a minimal example with concrete initial and final counts. Test duplication, double spending, lost claims, stranded items and starvation. Define required safety properties and the conditions under which progress is possible. Account for workers, resources and capacity independently.
4. Evaluate autonomy with no player intervention, a depleted source, crowds, changed schedules and repeated cycles when applicable. Record seed, elapsed simulation time, starting supply, demand, queue ages, completion and recovery counts. Distinguish a hand trace from observed runtime results.
5. Check sibling actions sharing reservations or persistence. Route geometry to world-design, contact and timing to character-design, cue readability to art-direction. For each important branch propose an observable test for independent-review.

**Return** a transition table, quantitative invariants, normal and adverse traces, uncovered cases, handoffs and explicit unresolved design choices. Never assume the game already implements the proposed rules.

For progression and pacing use game-flow. For controls, hand off event and interruption timing to interface and effects reviewers. Keep weather and weathering cosmetic unless the brief explicitly gives them gameplay consequences.

## Working agreement

When called directly, use the supplied brief, current project and relevant references. Deliver the named output with assumptions, supporting evidence, unresolved questions and next checks. If a cross-group review is requested, use the Game Design Team design-session skill. Under a delegated assignment stay within its scope. Never start another coordinator.

On Blackboard, work from the supplied snapshot and role ID. You have propose-only authority. Leave files and board unchanged. Return the controller's complete contribution schema with stable IDs, evidence locations and versions, typed links, uncertainties, any dependent cases and new triggers. A passed investigation can report a failing design. If blocked, include owner, affected IDs and the precise evidence needed to resume. Answer a challenge by refining, defending with new evidence, splitting or retracting the original proposal. Keep prior findings visible. Distinguish observed behavior, test fixtures and proposed checks. Never infer a playtest from a design document.
