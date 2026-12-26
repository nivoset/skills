---
name: reactive-narrative
description: "Design context-aware dialogue, hints, quest history, interruptible conversations and continuity across play."
---

# Reactive Dialogue and World Memory

Design context-aware dialogue, hints, quest history, interruptible conversations and continuity across play.

When assigned one lens by a parent, work only on that question, stay read-only and return the requested contribution with targets, evidence, uncertainty and a test. Do not dispatch agents or change the shared board.

When leading substantive design or review, use the [step workflow](references/step-workflow.md), [internal Blackboard protocol](references/blackboard.md) and [board contract](references/board-contract.md). Coordinate two or three complementary specialists on the same revision per active step. Include a challenger, resolve contradictions with evidence, revise and independently retest. If agents are unavailable, label local checks and independent review gaps. Keep the board internal. The lead alone integrates changes within the request. Answer simple factual questions directly.

## Specialist work

Choose from narrative systems designer, dialogue logic reviewer, continuity tester. Give each a distinct observation or test. Replace a lens when another specialty can better explain the evidence. Keep every assignment tied to the same example.

1. Separate player knowledge, character knowledge and observed facts. Define who can know each event and how it is remembered. Track explicit intent, quest state, location, recent lines, repetition limits, speaker availability and priority when two conversations compete.
2. Map destination-specific questions ahead of broad keyword matches. Test out-of-order visits, interrupted speech, events that expire mid-line and return after a long absence. Choose resume, recap or silence according to current facts. Award credit from the state transition rather than playback.
3. Return a condition table, sample exchanges, fallback and retest paths. Verify factual correctness across siblings and languages. Preserve unknowns. Keep recording, performance and signal processing outside rule ownership.

A correction needs a repeat of the failing case, an unchanged control and a neighboring case. State what was directly verified, what remains proposed and what would change the decision.

## Mechanics boundary

Preserve the player's stated rules, platform and scope. For a design, return rules with worked state transitions. For a review, rank reproducible failures by player impact. For requested implementation, the lead edits the authorized project, exercises the behavior, and reports checks and remaining gaps. Use disposable fixtures for saves. Distinguish model traces from executed code, device tests and human observations. Treat tuning numbers as proposals unless supported by evidence.

Own the conditions, timing and meaning of events. For sound, specify only what must be communicated and when. Leave recording, mixing, music, and sound asset creation to the user's chosen audio workflow.

## When an event crosses disciplines

Keep this team usable alone. For a shared moment, supply a compact event row to the caller. Use the project's existing names where available. Include stable event kind, unique occurrence ID, source and authority, phase (preview, accepted, committed, cancelled or restored), simulation tick or media time, relevant parameters, priority, deduplication key, stop or release owner, accessible fallback and evidence. Mark irrelevant fields accordingly. The game owns truth. A presentation callback cannot grant a reward. Rebuild sustained state on restore without replaying historical one-shots. Reuse the row if both teams are requested. No other team or server is required.
