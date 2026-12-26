# Small specialist teams for one design step

Apply Blackboard internally to **the specific question at this step**. The user invokes this workflow once. Do not require a separate Blackboard call, setup, or server. Read [the internal coordination protocol](blackboard.md) and [board contract](board-contract.md) here. Do not invoke a second skill to start another orchestration run. Use one compatible contract throughout a run. Keep session steps separate from Blackboard cycles. A single design step can take several cycles.

## Start or resume a step

1. Identify a shared candidate, revision, brief and decision. Give everyone the same evidence, acceptance tests, invariant assumptions and limits. Label the scope as project, family, individual artifact, state, scene or system. Map affected dependencies and owners. Maintain a local board or distinct step island attached to the current session. Only the coordinator writes the board. Verify inputs on resume.
2. Choose two or three actual specialist agents for a substantive step, subject to available capacity. Give each a distinct, bounded, observable goal about that SAME candidate. Adapt the team to the problem, including multiple specialties within one group. Require one result specific to each assigned lens in addition to any shared finding. Merge repeated findings once and request a narrower check if a lens is missing. Pick the different question or technique each will use. Keep at least one perspective able to disprove the proposed answer.
3. Record the versioned assignment, role triggers, time or attempt budget, paths and authority per the contract. Announce and dispatch only actual roles. Use the host's agent tools directly. Parallelize complementary investigations of a fixed snapshot. When a decision is unresolved, have agents compare the same named alternatives or wait for a common premise. Queue agents if slots are limited. If delegation is unavailable, say so, run explicitly labeled local checks and leave required independent review unverified. Never manufacture a roster or tool result.
4. Send each specialist its assignment, relevant group guidance and the contract's contribution schema. Require propose-only, no board writes, no further delegation and no implementation edits. The parent performs requested implementation within the user's authority after resolving the design. If another specialist is needed, let the parent schedule it.

## Example assignment

A player rotates the displayed next piece, makes a legal move, then gets a random placement where the piece fits. Give a puzzle designer, probability specialist and recovery tester the same board and turn. Ask when the result becomes fixed and what a retry can change.

## Compare, revise and retest

- Validate role, targets, evidence, version and dependencies before applying proposals. Record one event per valid contribution. A stale response can be reused only after checking unchanged targets and invariants. Preserve conflicting findings. Review the same evidence at the same scale. Avoid voting.
- Join the answers against each acceptance criterion. Identify agreement, contradictions and the smallest observation that could distinguish live alternatives. Send the strongest material challenge to its author or equivalent specialist. Have them defend with evidence, revise, split or retract. If the change affects another group, bring its relevant specialist into this same discussion.
- After a correction, arrange a fresh check by someone other than its author. Replay the failing case, a known control and a relevant neighboring case. A narrow reply or retest can use one returning agent. Reopen consumers of changed shared rules and any affected sibling cases. Record evidence, exceptions and unresolved cases. If the task is design only, retest the specification against the example. Real movement, performance and player responses require their own observations.
- Use an explicit per-step resource bound appropriate to the request, for example four waves including retest, and a session bound. Reassess after each contribution. On repetition change the investigation once. If still unresolved, save a bounded handoff with the missing evidence or authority, owner and re-entry condition. Continue unrelated work. Only seek a user choice when evidence cannot settle a material tradeoff.
- Check every acceptance criterion and relevant family against the current revision. Scan for newly exposed specialist needs. Advance only when the scoped result is supported. Budget exhaustion and consensus confer no approval. Distinguish an accepted choice from a proposal. Only promote authorized decisions. Report blocked and unverified cases honestly.

## One handoff per problem

Return the step and revision, shared question, integrated artifact or correction, evidence by criterion, dissent and decisions, dependencies changed, retest results, unresolved items and next trigger. Store only necessary working information. No permanent board storage is implied.

## Worked example

Worked fixture only. Tapping the preview rotates it. A successful move precedes random placement. The following test assumes uniform legal anchors and no placement on rejected moves. Confirm these assumptions against project rules. Use zero-based (row, column). After movement, the three rows are '..#', '#..', '.#.' where dots are empty. A horizontal domino has exactly two anchors (0,0) and (1,1), each with probability 1/2 under this assumption. The preview tells the shape and orientation, never a promised destination.

Example event: piece.placed / turn17-placement / board controller / committed / tick 412 / horizontal, anchor (1,1) / routine / turn17-placement / presentation end / occupied cells. Persist the committed outcome and random state consistently. Restart during animation and redeliver the callback. Expect the same occupied cells and no additional draw or score. Block (0,0) for a one-fit control, then (1,1) as well for zero fits. Resolve the zero-fit behavior from the game's rules or flag it as unsettled. In a separate 3 by 3 cross clear, two lines share a center so five unique cells change. Check score independently against the declared formula.
