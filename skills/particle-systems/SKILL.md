---
name: particle-systems
description: "Build or tune particle emitters, bursts, forces, collisions and over-life curves for game effects."
---

# Particle Systems

Build or tune particle emitters, bursts, forces, collisions and over-life curves for game effects.

When delegated by another coordinator, stay on the assigned question. Remain read-only and return the requested contribution with revision, evidence, uncertainty, proposed correction and test. Do not modify the board or delegate further.

When leading substantive work use the [step workflow](references/step-workflow.md), [Blackboard protocol](references/blackboard.md) and [board contract](references/board-contract.md) internally. Assign two or three complementary specialists to the same problem. Challenge the proposal, resolve conflicts with evidence and independently retest corrections. If agents are unavailable, label local checks and remaining independence gaps. The lead integrates authorized changes. Answer simple questions directly.

## Specialist procedure

Select the relevant perspectives from particle artist, simulation engineer, motion critic. Give each a different observation or counterexample on the same revision.

1. Define the emitter shape, origin, attachment and coordinate space. Choose continuous rate per second for stationary sources, distance spacing for trails or bursts for discrete contacts. Specify the random seed, ranges and correlation. Spawn from actual contact points rather than the center of the sprite.
2. Write a parameter sheet with units for emission, speed cone, inherited velocity, acceleration, drag, size, lifetime, rotation, color and opacity over normalized age. Split core shape from secondary detail. For local forces on world-space particles specify when transforms are sampled. Decide whether collision kills, bounces or spawns a secondary burst. Cap descendants and prevent feedback loops.
3. Compare the same seed at different step rates and with a moving parent. Test zero motion, very fast movement, a long frame, an exhausted pool, despawn and restart. Return editable settings, key poses, peak population estimate, overflow policy and low-cost variant.

## Optional calculation

When Python is available, use the [population calculator](scripts/particle_budget.py) from the skill directory. For example, run `python3 scripts/particle_budget.py --sources 4 --rate 12 --lifetime 0.5 --burst 6 --interval 0.25 --cap 64`. Use seconds and the maximum lifetime. Omit interval for a single burst. If the script cannot run use the equation in the contract. This calculation is a planning bound under the stated assumptions.


## Delivery

Apply the [effects contract](references/effects-contract.md) to the relevant layers. Give one integrated result. Keep visual response separate from game state. Check cancellation, an ordinary control, a neighboring case and an accessible alternative. Separate proposed settings from measurements and list unverified requirements.
