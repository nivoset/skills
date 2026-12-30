# Effects contract

Fit the result to the requested medium. Respect the project's visual language, target devices, engine, world scale and accessibility preferences. Use only relevant fields. A design needs concrete proposals, a review needs evidence and implementation needs actual changes and checks in the authorized project. A review alone leaves sources unchanged.

## One event, one owner

- Identify revision, player task, purpose, visibility, primary cue, intentional quiet and the outcome that would prove the design wrong.
- Give each occurrence an ID, authoritative source and phase. Record the simulation tick or media time, position, normal, velocity, material, condition, environmental inputs, seed and priority where meaningful. Share that occurrence with animation, sound and haptics. Each consumer deduplicates its own phase and layer. Intent, contact and reward can be different events.
- For each layer record role, attachment, start, peak, end, units, shape, blend order, depth or sprite sorting, property curves, owner, cap, interruption, fallback and release. Define physical motion independently of frame count. Match the actual camera and depth conventions.
- Distinguish preview, commitment, denial, cancellation and reconstruction. Cancel speculative effects when intent fails. Never erase a real contact merely because a later task failed. End loops on the matching owner's exit. Expire old occurrence keys safely. On pool reuse clear timers, particles, trails, lights, callbacks, attachments and material overrides. Restore ongoing states from current truth without replaying old bursts.
- Gameplay logic decides hits, damage, rewards, eligibility and walkable areas. Cosmetic draw order, particle collisions or animation completion must not silently change the rules. For effects-off mode preserve essential information through stable geometry, iconography, text, pose or another supported visual route.
- For implementation inspect existing engine versions, asset formats, coordinate systems and lifecycle hooks. Use project-native units and patterns. Supply actual editable assets, code or settings as requested. Verify imports, compile and exercise applicable checks when possible. Distinguish a proposal, model calculation, rendered sample, observed runtime and human response. Do not invent numbers or claim a performance or photosensitivity pass from visual inspection.

## Six review questions

| Pass | Check | Control or challenge |
|---|---|---|
| Plausibility | Do direction, scale, contact and decay fit the world's rules? | Same motion on a different material |
| Art direction | Is the silhouette, palette and rhythm consistent at play size? | Compare a neighboring approved effect |
| Gameplay readability | Does the player know what happened and where to act next? | Muted, effects off, reduced motion, still cue and crowded frame |
| Environmental integration | Do wind, light, sound, surface and shelter agree? | Cross a boundary or move the receiver |
| Lifecycle | Does each layer begin, end, cancel, reset and restore once? | Interrupt before and after contact, repeat, reload and reuse |
| Performance | Can the busiest credible scene degrade gracefully? | Compare isolated and crowded scenes on the target device |

For each material question mark observed pass, observed failure, proposed check, unavailable or inapplicable. Use stable, low-flash alternatives. Preserve high-priority cues before visual detail. A short task may need only a few rows. A full review addresses all six. Identify the highest-risk unanswered question.

## Worked example, proposed shallow puddle

A grounded foot meets a puddle. The movement system emits one foot contact. The surface response uses the same occurrence for a ring, optional droplets and the corresponding sound request. A hovering foot emits nothing. These numbers are starting points for a stylized game.

| Layer | Proposed timing from contact | Placement and behavior | Reduced detail |
|---|---|---|---|
| Contact mark | 0 to 90 ms | On the surface under the foot, footprint-shaped darkening | Hold the contact pose |
| Moving water | 0 to 450 ms | Ring expands from 0.06 to 0.28 m, clipped to puddle mask | One short surface change |
| Droplets | 0 to 250 ms | Six world-space droplets, biased by step direction, gravity applied, no child bursts | Omit |
| Wet trace | Next valid dry steps | Receiver-local footprints fade as footwear dries, bounded by area | Omit unless navigation depends on them |

In a sprite game convert the proposed dimensions through the foot scale, compress rings to the ground perspective and sort droplets in front of or behind the actor at contact. In 3D align to the receiving surface and check depth separation. A decaled ring crossing dry ground breaks the illusion. Rain can cause its own small rings but never a second player step. Stopping after contact leaves the existing ring to decay. Turning without contact emits no new burst. Test two feet in quick succession, repeated delivery of one contact, the shore, dry ground, frozen water, and exit before decay. Verify cleanup with active counts.

## Particle population estimate

For uniform rate R per second, maximum lifetime L seconds, burst size B, minimum interval I seconds, and N simultaneous sources, estimate N × (ceil(R × L) + B × ceil(L / I)). For one burst per source use one burst instead of the interval term. Count particles alive from birth up to but excluding death. Include child systems separately. Add headroom for update batching, delayed cleanup or overlapping old owners if the engine needs it. This estimates population under specified assumptions. It does not predict frame time, fill rate or memory.

Example: four sources at 12 particles/s, maximum life 0.5 s and 6 more every 0.25 s give a bound of 72. A shared cap of 64 could fall short by 8. Remove secondary decoration before the contact cue and verify the busiest view.
