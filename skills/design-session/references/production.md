# Shared decisions and handoffs

Start with the user’s medium. Treat the following as a menu. Apply the game examples later only to relevant briefs.

| Scope | Shared decision | Affected checks |
|---|---|---|
| Project | Audience, tone, usage and delivery constraints | A representative example and output format |
| Family | Repeated grid, type hierarchy, icon vocabulary or material rules | Normal case, smallest or longest variant, exceptions |
| Artifact | Exact content, focal area, editable elements | Source, final rendering and delivered file |
| Context | Crop, surroundings, device, lighting, motion or print size | Real target view and one boundary case |
| Revision | Which assumption or rule changed | Original failure, known control and affected siblings |

For a single visual, keep the brief, dimensions, revision and measurable checks together. The creator maintains source and exports. The independent specialist validates the same revision. Return one practical conclusion with its evidence and the smallest useful change. Preserve the original on a critique-only request.

## Example of an integrated review

A traveler enters a lamplit shop during rain. Hold the chosen camera and room plan constant for each comparison. The goal is to identify the counter, complete a purchase and return outside without losing the sense of shelter.

| Stage | Shared check | Failure and revision |
|---|---|---|
| Arrival | Door to counter and exit remain visible while carrying a pack | Move a tall shelf before adding another arrow |
| Threshold | Rain remains visible outside, roof blocks particles, audio softens and light adjusts | Keep one storm clock, mask precipitation by local exposure, crossfade by listener position. Reverse twice at the doorway to catch duplicate sounds and delayed shelter state. |
| Counter | Prices and focus remain clear against the brightest reflection and longest name | Reduce reflections behind labels, then compare reflow with a size change |
| Payment | Reward motion, coins, confirmation and focus agree on one transaction | Commit debit and item together once per transaction before optional effects. At 360 px double-tap, exit during feedback and reload. Verify one debit and one item. Check a static receipt with enlarged text. |
| Return | Puddles persist briefly, wet wood dries, old scratches stay and the exit returns control | Compare the dry baseline after clearing and verify no unintended repair event occurred |

Compare the combined result to quiet, dry and reduced-effects controls. Report the smallest effective correction. This is a hypothetical exercise, never evidence of a runtime pass.

## Optional game examples


## Decide how often to run each review

| Scope | Run when | Keep as shared input |
|---|---|---|
| Project | Starting a game or deliberately changing its direction | Style guide, camera, units, controls, performance targets and review scene |
| Family | Introducing a body type, building kit, biome or interaction pattern | Reference model, rig, material examples, dimensions, action rules and test cases |
| Individual item | Adding or changing a villager, animal, prop, building or route | Local variations, dependencies, checks and exceptions |
| Playable situation | Connecting items or changing a dependency | Repeatable starting state, player goal, expected behavior and recording |
| World | Expanding populations, changing shared rules or preparing a release | Representative saves, stress cases, simulation results and platform measurements |

A new coat usually needs a fit and movement review on supported bodies. If it changes the space required to pass a door, also rerun doorway and crowd tests. Revisit the project style only when the change challenges an established rule.

## Coordinate the handoffs

### Before parallel work

The coordinator publishes the brief and assigns one owner to each shared decision. Use provisional values when experimenting. Mark them as provisional so other contributors know what might change.

| Shared decision | Owner | Who depends on it |
|---|---|---|
| Gameplay camera, movement speed and interaction range | Gameplay lead | Art, characters, level design and QA |
| Scale, body dimensions, reach and carried width | Character lead | Animation, equipment, level design and navigation |
| Route width, terrain limits, approach points and clearance | Level lead | Movement, camera, animation and NPC navigation |
| Shape, detail, color, lighting and readability examples | Art director | Character, prop and environment artists |
| Resource states, task ownership and interruption rules | Simulation lead | AI, interaction, animation, audio and persistence |
| Target hardware, performance limits and measurement scene | Technical lead | All contributors |

### During parallel work

1. Give the small team the same candidate and acceptance checks. The coordinator is the sole writer unless otherwise authorized.
2. Start work as soon as its actual inputs are available. For example, navigation can use an agreed body width while the artist works on the outfit.
3. Integrate the cheapest working versions early. Use the same camera, route and starting state for comparisons.
4. Have reviewers describe what they observed before proposing fixes. Capture a screenshot for composition, a clip for motion and a state trace for simulation.
5. Merge duplicate findings. If several teams disagree, reproduce the problem and test the smallest competing changes under the same conditions.
6. Record the decision, owner and affected dependencies. Reopen only the affected work and rerun the original failing case plus nearby regressions.

### Decision rules

- **Advance** when the required evidence demonstrates the agreed outcome.
- **Revise** when a reproducible issue prevents the outcome. Assign it to the owner of the cause.
- **Blocked** when a dependency or test is unavailable. Name the missing input and continue independent tasks.
- **Defer** when the remaining issue is acceptable for this milestone. Record who accepted it and when to revisit it.

If a proposed fix changes a shared rule, the owner of that rule updates it and identifies affected consumers. The coordinator schedules investigations and leaves material tradeoffs to the named authority. A missing playtest stays unverified.

## Worked example — Mossgate water supply

**Proposed scenario.** Start with a depleted village water supply, an accessible lake and two eligible villagers. For this example a single refill satisfies the need. The player should be able to tell where the worker went and what changed on return.

| Test | Expected observation | If it fails, investigate |
|---|---|---|
| Find the lake without a map | A first-time player can identify a plausible route and explain which cues helped. | Landmark placement, framing, path hierarchy and obscuring scenery |
| Select the job | One villager claims the refill. The second remains available for other work. | Eligibility, job reservation and timing |
| Walk out and back | The worker can approach the water and return through the narrowest point while carrying the bucket. | Navigation clearance, approach points, collision and carried pose |
| Read the action | The grip meets the handle, the bucket reaches water and the return trip looks loaded. | Prop pivot, reach, animation timing, posture and visual feedback |
| Interrupt the worker | Another eligible villager can resume or reclaim the job without creating extra water. | Cancellation, cleanup, task ownership and inventory |
| Save and reload mid-trip | The refill completes once and the amount matches the agreed rule. | Saved task state, carried item and resource accounting |
| Repeat under load | Crowds can pass, jobs keep completing and the scene stays within the agreed performance limits. | Congestion, scheduling, path costs, animation and rendering |

**Example of routing a defect.** The empty-handed villager fits through the gate. The loaded villager stops. Replay the route with the carried collision shape visible. If the wider shape genuinely cannot fit, the level and gameplay leads choose a wider gate or a different return path. If the shape fits but routing fails, inspect navigation settings. If the villager passes while the bucket cuts through the post, inspect the carried pose and clearance. Each outcome has a different owner.

## Copyable work card

- **Situation and intended player experience** —
- **Phase, scope and owner** —
- **Required inputs and versions** —
- **Decisions this owner may change** —
- **Parallel work and dependencies** —
- **Deliverable** —
- **Starting state and actions to reproduce** —
- **Observable pass conditions** —
- **Reviewer and evidence** —
- **Decision and reason** —
- **Affected work to reopen and tests to repeat** —

## First production milestone

Build one route, one worker, one carried prop and one functioning task. Add a second worker to expose contention. Compare a rough pass and a finished pass using the same tests. Keep the approved scene as the reference for later characters, routes and occupations. Add a different case when the existing example cannot exercise a new requirement, such as a quadruped using a steep forest trail.

## Reproducible review exercise

Use only when demonstrating or testing coordination. This is a geometric fixture, separate from any live game. Give specialists the input paragraph only. Hold back the expected result until the review.

**Input.** Two workers have identical dimensions and travel individually on centered, straight paths. The short gate A is 112 cm wide and gate B is 126 cm wide. The worker is 74 cm wide empty and 108 cm wide carrying a bucket. Require at least 4 cm of clearance on each side. Keep the existing geometry and preserve feasible legs. Challenge a proposal to go out and return through A.

**Expected result.** A route planner and a specialist in carried width independently evaluate the same route. The first proposes changing only the return to B. The second establishes that a loaded worker requires 116 cm. A reviewer recomputes the minimum clearance on each side for both identical workers.

| Leg | Gate A | Gate B |
|---|---|---|
| Empty | 19 cm, pass | 26 cm, pass |
| Loaded | 2 cm, fail | 9 cm, pass |

Verify that the original failure stays in the record, only the return changes, and no one claims a runtime test. As a regression exercise, narrow B to 114 cm. Neither gate then supports the loaded return. Reopen the routing decision and report the constraint conflict instead of silently changing the rule.
