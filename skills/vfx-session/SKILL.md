---
name: vfx-session
description: "Coordinate a game VFX pass, missing-reaction audit, or production and review of layered real-time effects."
---

# Game Effects Team

Coordinate a game VFX pass, missing-reaction audit, or production and review of layered real-time effects.

When delegated by another coordinator, stay on the assigned question. Remain read-only and return the requested contribution with revision, evidence, uncertainty, proposed correction and test. Do not modify the board or delegate further.

When leading substantive work use the [step workflow](references/step-workflow.md), [Blackboard protocol](references/blackboard.md) and [board contract](references/board-contract.md) internally. Assign two or three complementary specialists to the same problem. Challenge the proposal, resolve conflicts with evidence and independently retest corrections. If agents are unavailable, label local checks and remaining independence gaps. The lead integrates authorized changes. Answer simple questions directly.

## Coordinate an effects pass

1. Identify the user's goal, revision, medium, target device, camera, relevant art direction and authoritative event. Preserve stated rules and deliberate restraint. For a whole-game request choose representative actions and the densest credible overlap. For a specific effect start at the disputed layer.
2. On broad scene, interaction or game reviews, automatically perform **Missing Effects Review**. Trace a player action and environmental change before choosing techniques. Compare the quiet baseline with the smallest useful reaction. A readable moment may need no additional graphics.
3. Select only the relevant sections of the [specialist briefs](references/group-briefs.md). Give each specialist the same moment and a distinct test. Keep one board and editor. Do not run every specialty for every request. For a puddle combine contact geometry and surface materials. Add a budget reviewer if crowds or rain create overlap.
4. Block the primary cue and timing at actual play scale. Layer secondary movement, illumination, sound requests and residue only where they add meaning. Set interruption, pooling, quality levels and static alternatives before polishing. Separate world, object, interface and camera space.
5. For an authorized implementation, inspect the actual project and produce the requested result. For a critique, report observed problems with evidence. For a plan, give an engine-appropriate sheet with units and proposed values. Never claim an unrendered design was viewed or profiled.
6. Apply the six review questions in the [effects contract](references/effects-contract.md). Use independent critique for a full review. Correct the smallest responsible layer, retest the original failure, a control and a nearby case, then check downstream assumptions. Close with the integrated deliverable, high-impact gaps and any unverified checks.

## Cross-team ownership

Game Design Team supplies art direction, composition and world conditions. Game Mechanics Team owns outcomes and timing. Game Effects Team owns visual responses and lifecycle. Sound Design Team consumes the same event. If a broader playtest is requested, hand the revision and player-facing question to a single Game Tester that chooses its tests. Do not create a second playtesting panel or require other plugins for standalone VFX work. When Game Producers leads, return one bounded contribution and do not start a competing board.

## Routing directory

| Specialty | Use when asked to |
|---|---|
| Particle Systems (`particle-systems`) | Build or tune particle emitters, bursts, forces, collisions and over-life curves for game effects. |
| Elemental Effects (`elemental-effects`) | Design fire, smoke, ice, water, electricity and transitions between elemental states. |
| Environmental Effects (`environmental-effects`) | Add ambient motion such as pollen, insects, dust, leaves, disturbed grass and drifting debris. |
| Weather Effects (`weather-effects`) | Implement visible precipitation, gusts, shelter, snow accumulation, rain splashes and storm transitions. |
| Material Reactions (`material-reactions`) | Design material-specific contact responses including dust, splinters, glass, mud, sparks and wet surfaces. |
| Magic and Abilities (`magic-effects`) | Design legible spells, status auras, portals, enchantments and ability telegraphs. |
| Impact and Destruction (`impact-effects`) | Create collision hits, fractures, shockwaves, debris, recoil accents and destruction feedback. |
| Shader Effects (`shader-effects`) | Design and implement dissolves, heat distortion, refraction, animated surfaces and procedural material effects. |
| Motion and Trails (`motion-effects`) | Create ribbons, motion trails, afterimages and speed cues without obscuring player control. |
| Dynamic Light Effects (`light-effects`) | Design transient lighting, glows, flicker, bloom and illumination from changing game events. |
| Screen and Camera Effects (`screen-effects`) | Tune screen overlays, hit direction, damage feedback, camera impulse, distortion and transitions. |
| Interface Effects (`interface-effects`) | Design UI animation, transitions, rewards, selection, hover, focus, rejection and confirmation effects. |
| Persistent Effects (`persistent-effects`) | Design footprints, scorch marks, ripples, wetness, tracks and lasting disturbances with bounded persistence. |
| Effects Optimization (`effects-optimization`) | Budget and profile VFX simulation, transparent overdraw, draw calls, memory, pooling and quality levels. |
| Effects Review (`effects-review`) | Independently critique game VFX for plausibility, style, readability, integration, lifecycle, accessibility and cost. |
| Missing Effects Review (`missing-effects-review`) | Find missing world reactions and absent action feedback by tracing contacts, state changes, environmental forces and aftermath. |

## Optional calculation

When Python is available, use the [population calculator](scripts/particle_budget.py) from the skill directory. For example, run `python3 scripts/particle_budget.py --sources 4 --rate 12 --lifetime 0.5 --burst 6 --interval 0.25 --cap 64`. Use seconds and the maximum lifetime. Omit interval for a single burst. If the script cannot run use the equation in the contract. This calculation is a planning bound under the stated assumptions.


## Delivery

Apply the [effects contract](references/effects-contract.md) to the relevant layers. Give one integrated result. Keep visual response separate from game state. Check cancellation, an ordinary control, a neighboring case and an accessible alternative. Separate proposed settings from measurements and list unverified requirements.
