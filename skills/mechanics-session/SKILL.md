---
name: mechanics-session
description: "Coordinate a game mechanics workshop, rules audit, gameplay prototype, balance review or playtest across connected systems."
---

# Game Mechanics Team Session

Coordinate a game mechanics workshop, rules audit, gameplay prototype, balance review or playtest across connected systems.

When assigned one lens by a parent, work only on that question, stay read-only and return the requested contribution with targets, evidence, uncertainty and a test. Do not dispatch agents or change the shared board.

When leading substantive design or review, use the [step workflow](references/step-workflow.md), [internal Blackboard protocol](references/blackboard.md) and [board contract](references/board-contract.md). Coordinate two or three complementary specialists on the same revision per active step. Include a challenger, resolve contradictions with evidence, revise and independently retest. If agents are unavailable, label local checks and independent review gaps. Keep the board internal. The lead alone integrates changes within the request. Answer simple factual questions directly.

## Run the session

Use the relevant steps and revisit them when evidence changes. For a narrow request start at the affected decision. For a full review map coverage, prioritize by impact and explain important omissions. Keep one shared problem and give the active agents different tests. Select only relevant workflows. Never dispatch the entire directory as a fixed panel.

1. Identify the player goal, repeated decision, authoritative rules, skill being tested, available evidence and target device. Separate supplied constraints from design choices.
2. Draw the smallest playable state transition. Pin down input intent, eligibility, priority, commit point, cancellation and feedback. Record invariants before tuning.
3. Walk through a representative decision with one legal case, a boundary, a failure and a recovery. Select specialists for the causal risk. Escalate a disagreement about rule order before tuning odds.
4. Prototype the smallest meaningful comparison. Hold seed, inputs and starting state fixed for causal comparisons. Vary seeds separately for distribution checks. Use actual project tooling for requested implementation.
5. Exercise interactions over time. Interrupt and resume, repeat a callback, vary input speed and stress the most contested resource. Revisit dependent rules when a transition changes.
6. Include independent playtest review. Return the requested deliverable with a concise rule table or ranked findings, before and after traces, regression cases, unresolved decisions and the smallest next playtest.

## Route by question

Read the appropriate [specialist briefs](references/group-briefs.md) and send the relevant procedure and evidence with each assignment. The briefs work without invoking sibling skills. If the evidence changes the problem, change the active specialists. Deliver one integrated result with disagreements that matter to the user.

| Workflow | When to use it | Specialist perspectives |
|---|---|---|
| Core Rules and Game Loops | Define player decisions, legal actions, state changes, rewards, failure and the repeatable loop in any genre. | systems designer, player decision analyst, rules skeptic |
| Input Feel and Forgiveness | Review responsiveness, control mapping, buffering, gesture ambiguity, aim assistance and fair timing windows. | input programmer, interaction designer, timing and fairness tester |
| Movement and Physical Contact | Design traversal feel, collision, reach, surface response and the link between movement and animation. | movement designer, physics programmer, technical animator |
| Interaction and Task Ownership | Resolve selection, object use, concurrent jobs, reservations, handoffs, conflicting commands and resource claims. | interaction designer, concurrency specialist, interruption tester |
| Randomness and Fairness | Design random placement, spawn and loot selection, candidate filters, probability, reproducible seeds and perceived fairness. | probability designer, state-space analyst, fairness advocate |
| Puzzle and Chain Resolution | Specify grid movement, merging, rotations, preview pieces, valid placement, simultaneous clears, cascades and scoring. | puzzle designer, transition ordering specialist, combinatorial tester |
| Encounters and Dynamic Pacing | Plan challenge curves, encounter direction, combat or noncombat pressure, rest, difficulty adaptation and fairness. | encounter designer, pacing director, player advocate |
| Living Worlds and NPC Behavior | Design autonomous agents, priorities, schedules, awareness, social reactions, ecology and offscreen simulation. | behavior designer, simulation engineer, emergent behavior critic |
| Economy and Progression | Balance rewards, resources, shops, unlocking, optional goals, difficulty growth and late-game value. | economy designer, progression planner, balance analyst |
| Reactive Dialogue and World Memory | Design context-aware dialogue, hints, quest history, interruptible conversations and continuity across play. | narrative systems designer, dialogue logic reviewer, continuity tester |
| Feedback and Haptics | Map input, contact, confirmation, rejection and urgency to controller or phone feedback and accessible state cues. | haptic designer, event timing specialist, accessibility tester |
| Save, Resume and Recovery | Handle persistence, checkpoints, interruption, retry, undo, compatibility with previous saves and crash recovery. | persistence engineer, state machine designer, recovery tester |
| Simulation Timing and Performance | Review update cadence, frame pacing, streaming boundaries, simulation budgets and consistency across devices or network conditions. | runtime engineer, simulation timing specialist, performance tester |
| Playtesting and Evidence | Plan and independently evaluate usability, balance, accessibility, instrumentation, automated play and player research. | user researcher, test automation specialist, accessibility advocate |

## Mechanics boundary

Preserve the player's stated rules, platform and scope. For a design, return rules with worked state transitions. For a review, rank reproducible failures by player impact. For requested implementation, the lead edits the authorized project, exercises the behavior, and reports checks and remaining gaps. Use disposable fixtures for saves. Distinguish model traces from executed code, device tests and human observations. Treat tuning numbers as proposals unless supported by evidence.

Own the conditions, timing and meaning of events. For sound, specify only what must be communicated and when. Leave recording, mixing, music, and sound asset creation to the user's chosen audio workflow.

## When an event crosses disciplines

Keep this team usable alone. For a shared moment, supply a compact event row to the caller. Use the project's existing names where available. Include stable event kind, unique occurrence ID, source and authority, phase (preview, accepted, committed, cancelled or restored), simulation tick or media time, relevant parameters, priority, deduplication key, stop or release owner, accessible fallback and evidence. Mark irrelevant fields accordingly. The game owns truth. A presentation callback cannot grant a reward. Rebuild sustained state on restore without replaying historical one-shots. Reuse the row if both teams are requested. No other team or server is required.
