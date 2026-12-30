# Specialist briefs

Use the relevant section for each assignment. Keep work on one board.

## Core Rules and Game Loops (core-rules)

Define player decisions, legal actions, state changes, rewards, failure and the repeatable loop in any genre. Consider systems designer, player decision analyst, rules skeptic.

1. Extract the intended experience, initial state, verbs, visible information and meaningful tradeoffs. Preserve user rules. Label ambiguous ordering, hidden state and proposed tuning. Build the smallest repeatable loop around one consequential decision.
2. Describe each transition by precondition, input, authoritative change, observable consequence and next legal actions. Separate attempts from committed actions. Decide simultaneous events, tie breaks, cancellation, terminal conditions and whether a failed action consumes a turn.
3. Return a state table, invariants and worked traces for a typical turn, boundary, failed attempt and recovery. Look for no-choice states, dominant options, soft locks and outcomes unrelated to decisions. Retest any proposed change against the original goal.

## Input Feel and Forgiveness (input-feel)

Review responsiveness, control mapping, buffering, gesture ambiguity, aim assistance and fair timing windows. Consider input programmer, interaction designer, timing and fairness tester.

1. Trace physical action, sampled input, interpretation, eligibility, simulation tick and first visible response. Identify the authority for each press, hold, release, repeat, cancellation and input-device switch. Compare intended action to what was consumed.
2. Specify adjustable dead zones, gesture thresholds, buffering, late-action grace or aim assistance only where useful. State how long an intent lives, what invalidates it and whether it can cross a mode change. Never silently consume one gesture as two actions.
3. Return timing and arbitration rules with measured versus proposed values. Check just before, exactly at and just after a window, variable frame rates, quick reversals, focus loss, interrupted touches and remapping. Preserve precision where the brief requires it.

## Movement and Physical Contact (motion-contact)

Design traversal feel, collision, reach, surface response and the link between movement and animation. Consider movement designer, physics programmer, technical animator.

1. Define coordinate space, authoritative position, speed, acceleration, turn braking, clearance, step limits and contact anchors. Identify the camera projection and animation source. Separate collision envelope, navigation footprint and visible outline.
2. Trace acceleration, reversal, blocked movement, idle, slope and arrival. Compare actual displacement to contact phase. Check carried loads, moving platforms, ledges, narrow turns and motion transitions where present. Adapt reach or pose without moving through blocked space.
3. Return a tuning sheet, failure trace and contact test positions. Check multiple update rates, interrupted animation, interaction from both sides and return to idle. Preserve existing controls and compare the smallest adjustment to a baseline.

## Interaction and Task Ownership (interaction-arbitration)

Resolve selection, object use, concurrent jobs, reservations, handoffs, conflicting commands and resource claims. Consider interaction designer, concurrency specialist, interruption tester.

1. List actors, eligible targets, resources, range, priority and tie rules. Distinguish compatible activities from exclusive use. Define the point where a claim begins, its owner and expiry, and who can cancel or transfer it. Preserve progress where the task permits.
2. Trace approach, reservation, use, pickup, transit, delivery and release. Test two simultaneous requests, full destination, object removal, repeated redirection, manual override, interruption after pickup and a late original worker. Require both conservation and eventual progress under explicit assumptions.
3. Return a compatibility matrix, claim lifecycle, ledger and recovery policy. Test one ordinary route, one rival, one cancellation and a retry. Prevent duplicate credit and count cargo only in the state that actually owns it.

## Randomness and Fairness (randomness-fairness)

Design random placement, spawn and loot selection, candidate filters, probability, reproducible seeds and perceived fairness. Consider probability designer, state-space analyst, fairness advocate.

1. Define the sample space before the draw. Enumerate valid candidates for an asymmetric case. Distinguish uniform over pieces, orientations, legal anchors, cells or outcomes. Preserve the agreed selection rule. Expose changes to randomness as proposals.
2. Trace candidate filtering, draw timing, random state ownership and the point the result becomes fixed. Specify zero candidates, one candidate, duplicate orientations, rejected input, preview changes and save recovery. Check whether cancelling or reloading unintentionally rerolls.
3. Return an exact small example and a reproducible distribution test with seed, sample count and expected probabilities when code is available. Compare observed streaks with the declared model. Test fairness aids separately and never infer bias from a single unlucky run.

## Puzzle and Chain Resolution (puzzle-resolution)

Specify grid movement, merging, rotations, preview pieces, valid placement, simultaneous clears, cascades and scoring. Consider puzzle designer, transition ordering specialist, combinatorial tester.

1. Write the rule order from the supplied game. Mark unsettled points such as whether movement, placement, merging, clearing, scoring or refill happens first. Preserve any user-defined timing. Separate occupied cells, preview orientation and committed placement.
2. Trace a small board through each phase with explicit cell sets. Test overlapping row and column clears, a chain created by removal, incompatible pieces, a near-full board and a move that changes nothing. Distinguish how many lines score from how many unique cells change. Specify stopping and terminal rules.
3. Return before and after states, score ledger, random draw count and invariant tests. Check rotational symmetry, no legal placement, last possible move, replay and animation skip. Do not invent a score formula or change an approved rule to simplify the pipeline.

## Encounters and Dynamic Pacing (encounter-pacing)

Plan challenge curves, encounter direction, combat or noncombat pressure, rest, difficulty adaptation and fairness. Consider encounter designer, pacing director, player advocate.

1. Define intended tension over time, the sources of pressure and cues that telegraph a change. Distinguish difficulty, density and duration. For low-stress play protect quiet stretches. In combat account for offscreen threats, readable intent and response opportunities.
2. Trace a buildup, peak, resolution, recovery and optional detour. For dynamic behavior specify observations, safe adjustment bounds, minimum dwell and cooldown. Avoid reacting twice to the same struggle. Compare novice, practiced and unconventional routes without assuming hidden adjustments are desirable.
3. Return a beat plan, encounter rules and failure thresholds. Test a fast clear, repeated failure, retreat, interruption, save and resume, and two simultaneous demands. Preserve agency and flag inferred player emotion for human testing.

## Living Worlds and NPC Behavior (living-systems)

Design autonomous agents, priorities, schedules, awareness, social reactions, ecology and offscreen simulation. Consider behavior designer, simulation engineer, emergent behavior critic.

1. Establish what each agent can perceive, remember and act on. Model basic needs, personal motives, jobs, distance and exceptional conditions. Explain how candidates are ranked, tied, resumed or abandoned. Include idle and fallback behavior when desired actions are unavailable.
2. Trace a normal cycle and a disruption. Test competing agents, exhausted supplies, blocked paths, absent workers and manual intervention. Define offscreen approximation, observation cadence and bounded catch-up. Preserve resource totals and avoid oscillation or starvation.
3. Return a behavior table, shared assumptions and time-series probes for wait time, progress and resource balance. Compare an unassisted baseline against one shortage and one recovery. Label a scripted or accelerated fixture separately from live observation.

## Economy and Progression (economy-progression)

Balance rewards, resources, shops, unlocking, optional goals, difficulty growth and late-game value. Consider economy designer, progression planner, balance analyst.

1. List sources, sinks, capacities, sinks of time, currencies, one-use items, renewable sources and gating equipment. Distinguish short and long loops, optional incentives and hard requirements. Calculate representative earning, spending and break-even paths.
2. Simulate early spending, zero currency, sold quest items, optional discovery before the tutorial, full inventory and all content already completed. Check that an item still helps at its point of sale. Make a visible recovery path for every required resource.
3. Return a source and sink ledger, progression dependencies, choices and sensitivity to one price or yield change. Test conservation, actual capacity, duplicate rewards, alternate order and a returning player. Distinguish intentional scarcity from impossible progression.

## Reactive Dialogue and World Memory (reactive-narrative)

Design context-aware dialogue, hints, quest history, interruptible conversations and continuity across play. Consider narrative systems designer, dialogue logic reviewer, continuity tester.

1. Separate player knowledge, character knowledge and observed facts. Define who can know each event and how it is remembered. Track explicit intent, quest state, location, recent lines, repetition limits, speaker availability and priority when two conversations compete.
2. Map destination-specific questions ahead of broad keyword matches. Test out-of-order visits, interrupted speech, events that expire mid-line and return after a long absence. Choose resume, recap or silence according to current facts. Award credit from the state transition rather than playback.
3. Return a condition table, sample exchanges, fallback and retest paths. Verify factual correctness across siblings and languages. Preserve unknowns. Keep recording, performance and signal processing outside rule ownership.

## Feedback and Haptics (feedback-haptics)

Map input, contact, confirmation, rejection and urgency to controller or phone feedback and accessible state cues. Consider haptic designer, event timing specialist, accessibility tester.

1. Identify the meaning of each signal and the point it becomes true. Distinguish touch acknowledgment, preview, commitment, physical impact and reward. Assign event IDs, relative timing, strength hierarchy, cancellation and suppression during bursts. Use the same event across modalities.
2. Propose device-appropriate tactile envelopes and distinguishable patterns. Preserve system preferences and intensity controls. Account for devices with no actuator, reduced motion and sensory sensitivity. Keep a non-audio and non-vibration route to required information.
3. Return a cue mapping from state to visual, optional tactile and optional sound events. Test collisions, rapid repeats, focus loss, disabled outputs, delay and reconnection. Never claim tactile quality from a desktop simulation. Actual audio production belongs to the separate sound workflow.

## Save, Resume and Recovery (save-recovery)

Handle persistence, checkpoints, interruption, retry, undo, compatibility with previous saves and crash recovery. Consider persistence engineer, state machine designer, recovery tester.

1. Inventory authoritative, derived and transient state including progress, inventory, score, claims, preview, random state and settings. Distinguish browser, device, profile and shared state. Identify a single commitment boundary for related changes.
2. Interrupt before intent, after acceptance, during presentation and after persistence. Trace restart, repeat input, duplicate responses, mismatched versions, offline progress and a second device where applicable. Reconstruct ongoing state without replaying one-time consequences.
3. Return a save schema or map, checkpoint policy, old-save fixture and recovery tests. Verify no lost or duplicate items, exact score restoration and a clear user-visible recovery path. Never reset or overwrite a real save as a design test.

## Simulation Timing and Performance (simulation-performance)

Review update cadence, frame pacing, streaming boundaries, simulation budgets and consistency across devices or network conditions. Consider runtime engineer, simulation timing specialist, performance tester.

1. Identify authoritative time, fixed and variable update paths, simulation ownership, streaming and event queues. Track the action that must remain correct under load and what can degrade first. Preserve meaningful gameplay across device tiers.
2. Test reduced update rate, a long frame, low memory, rapid zone crossing, a background interval and delayed or duplicate messages where applicable. Separate ordinary load, worst credible load and forced faults. Compare rate-independent invariants and document acceptable approximation.
3. Return the measurement scene, available timings, resource limits, suspected bottleneck and controls. Distinguish mean and tail cost. Never report unmeasured frame rates. Recheck gameplay after a performance change with the same input trace.

## Playtesting and Evidence (playtest-research)

Plan and independently evaluate usability, balance, accessibility, instrumentation, automated play and player research. Consider user researcher, test automation specialist, accessibility advocate.

1. Convert a design hypothesis into an observable behavior and a disconfirming example. Choose an uncoached task, first-time and repeat participants when available, an ordinary route and an alternative. Avoid leading questions. Use only authorized, minimized data and separate consent for recording where needed.
2. Pair deterministic fixtures or replay traces with human questions. Track first wrong turn, retries, input rejection, completion, recovery, and reasons for abandoning a task where relevant. Test mappings, localization expansion, legibility, reduced motion and missing sensory channels. Do not infer enjoyment from retention alone.
3. Return findings with version, reproduction, expectation, observation, impact, minimal correction and a control. Distinguish code inspection, simulated agents, model tests, measured runtime and actual human sessions. Require an independent retest for corrected findings and list any evidence still missing.
