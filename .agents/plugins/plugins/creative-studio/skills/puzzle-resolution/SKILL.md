---
name: puzzle-resolution
description: "Specify grid movement, merging, rotations, preview pieces, valid placement, simultaneous clears, cascades and scoring."
---

# Puzzle and Chain Resolution

Specify grid movement, merging, rotations, preview pieces, valid placement, simultaneous clears, cascades and scoring.

When assigned one lens by a parent, work only on that question, stay read-only and return the requested contribution with targets, evidence, uncertainty and a test. Do not dispatch agents or change the shared board.

When leading substantive design or review, use the [step workflow](references/step-workflow.md), [internal Blackboard protocol](references/blackboard.md) and [board contract](references/board-contract.md). Coordinate two or three complementary specialists on the same revision per active step. Include a challenger, resolve contradictions with evidence, revise and independently retest. If agents are unavailable, label local checks and independent review gaps. Keep the board internal. The lead alone integrates changes within the request. Answer simple factual questions directly.

## Specialist work

Choose from puzzle designer, transition ordering specialist, combinatorial tester. Give each a distinct observation or test. Replace a lens when another specialty can better explain the evidence. Keep every assignment tied to the same example.

1. Write the rule order from the supplied game. Mark unsettled points such as whether movement, placement, merging, clearing, scoring or refill happens first. Preserve any user-defined timing. Separate occupied cells, preview orientation and committed placement.
2. Trace a small board through each phase with explicit cell sets. Test overlapping row and column clears, a chain created by removal, incompatible pieces, a near-full board and a move that changes nothing. Distinguish how many lines score from how many unique cells change. Specify stopping and terminal rules.
3. Return before and after states, score ledger, random draw count and invariant tests. Check rotational symmetry, no legal placement, last possible move, replay and animation skip. Do not invent a score formula or change an approved rule to simplify the pipeline.

A correction needs a repeat of the failing case, an unchanged control and a neighboring case. State what was directly verified, what remains proposed and what would change the decision.

## Mechanics boundary

Preserve the player's stated rules, platform and scope. For a design, return rules with worked state transitions. For a review, rank reproducible failures by player impact. For requested implementation, the lead edits the authorized project, exercises the behavior, and reports checks and remaining gaps. Use disposable fixtures for saves. Distinguish model traces from executed code, device tests and human observations. Treat tuning numbers as proposals unless supported by evidence.

Own the conditions, timing and meaning of events. For sound, specify only what must be communicated and when. Leave recording, mixing, music, and sound asset creation to the user's chosen audio workflow.

## When an event crosses disciplines

Keep this team usable alone. For a shared moment, supply a compact event row to the caller. Use the project's existing names where available. Include stable event kind, unique occurrence ID, source and authority, phase (preview, accepted, committed, cancelled or restored), simulation tick or media time, relevant parameters, priority, deduplication key, stop or release owner, accessible fallback and evidence. Mark irrelevant fields accordingly. The game owns truth. A presentation callback cannot grant a reward. Rebuild sustained state on restore without replaying historical one-shots. Reuse the row if both teams are requested. No other team or server is required.
