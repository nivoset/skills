# Test handbook

One tester selects relevant procedures. Each strategy is a way to exercise the game. No additional testers or agent dispatch. Where fresh observers or human evidence are unavailable, mark these checks as pending.

## Player Simulation

Compare how contrasting player strategies respond to the same game situation.

1. Select one or more relevant behaviors from the player profiles. Give each a neutral objective, action budget, clean starting state, accessible controls and a stop rule. Separate agent decisions from scripted moves and human play. Avoid predicting demographic behavior.
2. Run each scenario in turn on reset fixtures, hold the build and seed stable where useful, and log visible cue, expected result, action, response and recovery. Compare the first divergence and rerun it with one factor changed. If a playable surface is unavailable use an explicit model trace.
3. Return an action transcript per strategy, earliest meaningful divergence, plausible mechanism, competing explanation and a test capable of resolving it. Identify what still requires human observation.

## Blind Playtesting

Run uncoached first-contact sessions without exposing design intent, expected solutions or known issues.

1. Use the isolation procedure. Keep the expected outcome and scoring rubric separate from the first pass. Use only the player-facing surface in the initial pass. If already exposed, mark the session informed. Keep intended answers out of any human session script.
2. Freeze the original notes before revealing the design. Record prior exposure, initial goal guess, actions, expected and observed results, recovery attempts, help and stopping reason. Treat any post-hint progress separately. On contamination downgrade the evidence and arrange a clean run where possible.
3. Compare observations against the intended path after the run. Preserve successful unexpected strategies. Return the earliest unsupported expectation, corroborating observations, competing explanations and a new uncoached retest after revision. A returning tester can check repair but cannot repeat a first impression.

## First Impressions

Evaluate what players understand and try during the opening seconds of a game.

1. Capture the launch state before interaction. Use a fresh observer for a first-contact claim. Log what appears actionable, what the goal seems to be and the first action attempted before prompting. Separate loading, permissions and menu friction from play.
2. Trace time or action count to first consequential response. Compare the primary cue with a competing decoration. Check the opening on a constrained viewport and with sound disabled where possible. Repeated runs assess visibility only.
3. Return the opening timeline, initial interpretation, first mismatch, recovery cost and one low-cost revision. Retest first impressions with fresh observers and preserve a successful alternative opening.

## Onboarding

Test whether players can learn, practice and transfer controls and game rules without coaching.

1. List prerequisites for the first independent decision. Observe exposure, guided attempt, unassisted use and later recall. Record hints verbatim and distinguish mandatory tutorial completion from understanding.
2. Remove the prompt on a comparable task with one changed feature. Try skipping, failing early, returning after an interruption and remapping controls. Check that the game can teach missed information without forcing experienced players through every step.
3. Return a learning sequence with first unaided success, transfer failures, hint dependence and smallest teaching adjustment. Recheck on an unseen example and an expert skip path.

## Game Feel

Evaluate responsiveness, control, movement, weight and timing in playable interactions.

1. Choose one repeated action. Trace physical input where available, event receipt, eligibility, motion, contact, visible or audible acknowledgment and authoritative outcome. State the clock and measurement method. Avoid deriving device latency from code alone.
2. Compare a baseline with one altered parameter using identical inputs. Check slow and rapid actions, direction reversal, cancellation, frame variation and reduced feedback. Separate deliberate anticipation from unresponsive control.
3. Return timing evidence, reproducible mismatch, competing cause and the next comparison. Ask actual players about perceived control and weight before attributing preferences. Recheck timing against accuracy and unintended repeat rate.

## Discoverability

Find hidden affordances, misleading landmarks, navigation failures and actions players overlook.

1. Give an outcome in neutral terms without naming the control, route or object. Track first inspection, wrong target, backtracking, repeated searches and unprompted discovery. Distinguish visibility from understanding and execution.
2. Test alternate approaches, a changed state, common input devices, and a return visit. Compare a cue-only change against a hit-area or interaction-only change. Preserve intentional secrets and test whether essential progress depends on one.
3. Return a cue-to-action map, first missed signal and evidence distinguishing absent information from input failure. Retest the original task without a hint and a neighboring target.

## Difficulty and Fairness

Test challenge curves, setbacks, randomness, skill development and recovery from failure.

1. Map decision demands, available information, actions, reaction time, resource cost and restart cost. Separate failures due to unclear rules, motor demands, tactics, chance and prior choices. Preserve intended challenge.
2. Use matched starts with different strategies and different seeds for the same strategy. Test just below and above a threshold, repeat attempts and recovery after a poor start. Record denominators and sample limits. Check whether failure teaches anything actionable.
3. Return failure clusters, improvement across attempts where observed, a specific adjustment or reason to retain the challenge, and controls protecting other skill levels. Never treat a single streak as a probability estimate.

## Engagement

Examine why players continue, explore, pause, stop and voluntarily return.

1. Identify optional choices after the first meaningful success and the cost of putting the game down. Observe what players choose when no new instruction arrives. Record voluntary continuations separately from obligations or blocked exits.
2. Compare a short path with a longer repeat and a return session. Ask neutral follow-up questions after play. Test whether new choices change the experience or only increase the amount of work. Distinguish friction, fatigue, satisfaction and external interruptions.
3. Return observed decision points, reported reasons with permission, rival explanations and one change to test. Treat agent repetition and session duration as weak proxies. Protect clear stopping points and avoid coercive retention tactics.

## Cognitive Load

Identify memory burden, competing signals and decision overload during play.

1. At a consequential decision list what must be remembered, inferred, read and acted on simultaneously. Mark where information disappears or conflicts and how the player can recover it.
2. Observe a quiet moment and a busy version of the same decision. Interrupt mid-task, resume, and try an equivalent with one demand removed or made persistent. Separate unfamiliar terminology, visual clutter and time pressure.
3. Return an information timeline, errors or repeated lookups, possible cause and a control preserving strategic depth. Validate perceived overload with players rather than inferring it from the number of controls.

## Emotional Pacing

Check whether anticipation, surprise, relief and quiet moments occur where the experience needs them.

1. Keep the intended emotional curve separate from observations until an uncoached run finishes. Mark setup, build, peak, release and recovery where relevant. A calm game can have an intentionally shallow arc.
2. Compare a fast route, exploratory detour, repeated failure and skipped sequence. Track time, interruption, cue overlap, repeated surprises and opportunities for rest. Ask participants to describe moments in their own words without suggesting an emotion.
3. Return an intended and observed beat map, distinguishing timing from self-report. Propose one timing or density change and retest adjacent beats. Mark emotions inferred from simulation as hypotheses.

## Reward Psychology

Evaluate whether game rewards are understood, useful, fairly earned and aligned with player goals.

1. Trace effort, expectation, eligibility, award, acknowledgment and later use. Ask what changed and what it enables. Separate intrinsic satisfaction, new options, progress and currency. Check disappointment caused by misleading cues.
2. Compare first and repeat awards, full inventory, delayed delivery, failure before commitment, already owned items and declining optional rewards. Look for busywork, accidental pressure, dominant farming and duplicate credit.
3. Return a reward ledger, player interpretation where observed, mismatches and one alternative preserving choice. Verify state and perceived value separately. Check whether the game still respects the player who stops.

## Gameplay Exploit Testing

Test unintended advantages from ordinary game actions, economy loops, rule combinations and sequence breaks.

1. Define the design invariant and accepted creative strategies. Work only within authorized gameplay rules on disposable saves or a model. Use normal controls and provided game test fixtures. Keep live economies, other players, security controls and external services out of scope.
2. Compare an ordinary path with repeated buy and sell, cancel and retry, alternate quest order, stacked bonuses, skipped animations or repeated interaction as applicable. Track resources, elapsed game time, prerequisites and opportunity costs. Distinguish intentional mastery from violations.
3. Return a minimal input trace, before and after ledger, broken rule and legitimate neighboring strategy to preserve. Retest a proposed rule change against both paths and repeat until gains or losses stabilize.

## Emergent Behavior

Test surprising interactions among independent game systems, NPCs, resources and world state.

1. Select two healthy systems sharing time, space or resources. State expected invariants and what counts as useful surprise. Observe each alone and then together. Introduce a controlled disruption such as a missing worker or unavailable path.
2. Trace ownership, queues, priorities, exhaustion, feedback and recovery. Compare action order, population and one restored resource. Check whether a local optimum traps the wider system. Preserve desirable unscripted outcomes.
3. Return a causal sequence with evidence for each link, earliest divergence and a counterfactual run. Retest the least invasive change under ordinary and disrupted conditions.

## Boundary Testing

Check game limits, transitions, unusual ordering, invalid choices and interruption behavior.

1. Name an invariant and the relevant threshold or ownership change. Use below, exact and above values where meaningful. Include zero, one, maximum, last action, first action after load and an unavailable action.
2. Compare adjacent event orders, repeated input, cancellation during transition, background and resume. Use normal game actions or an approved test harness on isolated state. Check both immediately visible consequences and durable state after recovery.
3. Return a reduced case matrix with expected state, actual state, earliest failure and nearby control. Add a regression for the exact boundary plus the previously valid neighbor.

## Accessibility Playtesting

Check equivalent access to gameplay information, controls, timing, communication and recovery.

1. Select an essential task. Map every required cue, decision, action and confirmation to available alternatives. Test configuration before gameplay, captions, text scale, contrast, non-color distinctions, remapping, input modes, reduced motion, audio-off and vibration-off where relevant.
2. Exercise the entire path including error messages, time limits, pause, reset and saved preferences. Check whether alternatives preserve information and timing. Use actual assistive technology and consenting players where available. Never equate simulated constraints with lived experience.
3. Return barriers by task impact, tested configurations, missing equivalents, smallest correction and retest with the primary and alternative paths. Avoid broad compliance or accessibility claims from partial evidence.

## Long-Term Simulation

Test extended play for drift, deadlocks, resource depletion, progression stalls and performance decay.

1. Define a time horizon, starting state, workload, seeds, sample interval and stop conditions. Track conserved quantities, sources and sinks, wait-time tails, world activity and runtime costs where measurable. Capture a short normal-speed control.
2. Compare uninterrupted, accelerated, idle and save-resume runs where supported. Check that acceleration preserves ordering and timers. Sample intermediate states, bisect at the earliest divergence, and test whether a shortage recovers after supply returns.
3. Return actual simulated duration, wall time if known, execution method, sample count, trend, worst case and reproduction fixture. Clearly label projected results. An accelerated run cannot establish real-time stability on its own.

## Regression Testing

Convert confirmed problems into reusable regression scenarios and independently verify fixes.

1. Freeze a failing revision, minimal starting fixture, seed, action order, observable failure and invariant. Preserve the original evidence. Choose a lower-level automated test for deterministic rules and a player-facing check where presentation or comprehension matters.
2. Demonstrate failure before the fix when available. Replay unchanged on the candidate, then run an ordinary control and a nearby adversarial case. Record who made the fix and any prior exposure. A new first-contact claim requires genuinely unexposed evidence. Record nondeterminism, dependencies and invalidated evidence.
3. Return the reusable case in the project's format or a Given/When/Then scenario. When authorized to add tests, save and run them using the project harness. Otherwise supply the case inline. Track fixed, still failing, inconclusive, blocked and unrun separately. Never mark a drafted test as executed.

## Human Playtesting

Prepare, moderate or analyze playtests with actual people using neutral prompts and informed participation.

1. Define the decision, relevant participants, exclusions, neutral task and observable outcome. Prepare an accessible session with a clear purpose, voluntary participation, right to stop, privacy limits and explicit permission before recording. Collect minimal data. Do not recruit, contact or record people without authorization.
2. Start with unassisted play. Log actions and words separately, then ask what they expected and what they would do next. Record hints and prior experience. Avoid coaching, defending the design or forcing think-aloud during timing tests. Debrief and allow withdrawal within the agreed process.
3. Return the moderator script and blank observation sheet if no participant evidence exists. Otherwise summarize anonymized patterns, dissent, sample limits and follow-up tests. Never invent quotes, humans, counts or preference data.

## Findings and Retests

Reconcile playtest observations, investigate causes and route confirmed findings for retest.

1. Group observations by failing invariant or player goal. Preserve distinct symptoms, contrary runs and successful routes. Separate observed impact, reproduction rate, confidence and suspected cause. Escalate progress blockers, lost state and essential access failures.
2. Reduce the trace, vary one factor and compare with an unaffected case. Route rules and ownership to mechanics, presentation and navigation to design, audible behavior to sound, and unresolved intent or cross-team tradeoffs to producers. Give a falsifying check with each proposed correction.
3. Return ranked finding cards, reproducible scenarios and a retest queue. Replay the original case, control and neighbor on the new revision. Reopen related cases and explain any residual risk before closure.
