# VFX specialist briefs

Use only the sections relevant to the active question. Assign one observable test per lens.

## Particle Systems (particle-systems)

Build or tune particle emitters, bursts, forces, collisions and over-life curves for game effects. Suggested expertise includes particle artist, simulation engineer, motion critic.

1. Define the emitter shape, origin, attachment and coordinate space. Choose continuous rate per second for stationary sources, distance spacing for trails or bursts for discrete contacts. Specify the random seed, ranges and correlation. Spawn from actual contact points rather than the center of the sprite.
2. Write a parameter sheet with units for emission, speed cone, inherited velocity, acceleration, drag, size, lifetime, rotation, color and opacity over normalized age. Split core shape from secondary detail. For local forces on world-space particles specify when transforms are sampled. Decide whether collision kills, bounces or spawns a secondary burst. Cap descendants and prevent feedback loops.
3. Compare the same seed at different step rates and with a moving parent. Test zero motion, very fast movement, a long frame, an exhausted pool, despawn and restart. Return editable settings, key poses, peak population estimate, overflow policy and low-cost variant.

## Elemental Effects (elemental-effects)

Design fire, smoke, ice, water, electricity and transitions between elemental states. Suggested expertise includes elemental artist, fluid motion specialist, silhouette reviewer.

1. Identify the source, supply, direction, scale and environmental forces. Observe whether the intended motion should rise, fall, branch, curl, cling or fragment. For fire separate fuel, bright core, smoke and sparse embers. For water separate body, edge, spray and wet residue. For lightning design a readable primary path before adding branches.
2. Stage ignition or onset, sustained behavior, loss of supply and residual state. Drive variation from shared inputs such as flow, fuel and wind. Route extinguishing, freezing or evaporation through gameplay state when it affects rules. Avoid stacked full-bright layers erasing the silhouette.
3. Return a state diagram or table, layer recipes and shutoff rules. Check a short pulse, repeated start and stop, source removal, opposing elements, an occluded source and a dark or bright background. Include low-flash alternatives.

## Environmental Effects (environmental-effects)

Add ambient motion such as pollen, insects, dust, leaves, disturbed grass and drifting debris. Suggested expertise includes environment artist, ecology observer, attention reviewer.

1. Map visible sources and destinations, prevailing flow, time of day, shelter and activity. Divide a scene into quiet, inhabited and focal regions. Choose a density and cadence appropriate to the camera scale. Preserve deliberate stillness and empty space.
2. Separate continuous movement from local disturbances. Anchor drifting objects in world space when the camera moves. Vary phases and velocities within related families. Use local triggers for footfall dust, bending vegetation and startled insects. Stop spawning on inactive sources and fade crossed boundaries.
3. Return a zone map and reaction table. Test an idle camera, fast pan, pause, sudden entry, two nearby disturbances and a zone reload. Check false navigation signals, visible repetition, excessive motion and entities appearing through solid surfaces.

## Weather Effects (weather-effects)

Implement visible precipitation, gusts, shelter, snow accumulation, rain splashes and storm transitions. Suggested expertise includes weather artist, shelter and collision specialist, continuity reviewer.

1. Read the authoritative weather, wind, temperature and wetness state. Separate sky and distant sheets, visible nearby streaks, ground contacts and accumulated residue. Match motion to camera projection. Identify roofs, windows, openings and runoff sources.
2. Use shelter and receiving surface data to gate precipitation and select puddle rings, porous darkening or snow deposits. Keep distant rain visible through openings without spawning indoors. Keep rain direction consistent with wind-driven foliage and audible weather. Decay wetness and accumulation on their own clocks.
3. Return weather-to-layer bindings, masks and transition curves. Check the roof edge from both sides, sudden camera cuts, stationary shelter, moving platforms, storm start and end, and scene restoration. Preserve essential visibility in the busiest weather.

## Material Reactions (material-reactions)

Design material-specific contact responses including dust, splinters, glass, mud, sparks and wet surfaces. Suggested expertise includes materials artist, contact engineer, response consistency reviewer.

1. Construct a matrix of contacting object, receiving surface, condition, action and relative speed. Distinguish scraping from normal impact and loose from solid surfaces. Use the collision point, normal and tangent. Where material data is missing choose a quiet fallback.
2. Design a signature response per material pair with an intensity curve and upper bound. A dry plank can shed fibers while wet wood may throw droplets. Reserve persistent damage for a confirmed change. Share contact identity with sound and limit repeat contacts without suppressing separate steps.
3. Return an editable reaction matrix and fallback. Compare one action across dry, wet and unknown surfaces, then vary speed on one surface. Test seam crossing, grazing, reversed direction, moving receivers and repeated contact at rest.

## Magic and Abilities (magic-effects)

Design legible spells, status auras, portals, enchantments and ability telegraphs. Suggested expertise includes ability artist, combat readability specialist, accessibility reviewer.

1. Define the visual language for source, allegiance, shape, threat, area, time and result. Give targeting, windup, active interval, release and recovery distinct silhouettes. Use more than color for critical distinctions. Bind area and duration to the actual rule or explicitly mark speculative boundaries.
2. Create a primary readable shape, then motion, accents and optional residue. Separate a harmless preview from activation. Cover cast interruption, resource failure, stacking, immunity, expiration and disappearance of the caster. Hide no gameplay information behind spectacle.
3. Return a phase sheet with event bindings and priority. Compare simultaneous friendly and hostile effects against actual hit boundaries. Test color-independent reading, cancelled casts, multiple stacks and low settings with particles disabled.

## Impact and Destruction (impact-effects)

Create collision hits, fractures, shockwaves, debris, recoil accents and destruction feedback. Suggested expertise includes impact artist, timing designer, physics liaison.

1. Pin the exact contact frame, normal, relative velocity and confirmed outcome. Distinguish a glance, blocked hit, damaging strike and structural break. Determine whether a shockwave carries gameplay or represents an already resolved event.
2. Block the initial shape, directional fragments, dust body, settling debris and lasting mark. Vary impulse and count with energy while capping secondary fragment chains. Keep cosmetic fragments out of authoritative collisions. Coordinate optional light, sound and haptics by occurrence.
3. Return a contact timeline and outcome variants. Check simultaneous impacts, late callbacks, a cancelled hit, very light contact, repeated wall strikes and a disappearing receiver. Verify important follow-up actions stay visible at the peak.

## Shader Effects (shader-effects)

Design and implement dissolves, heat distortion, refraction, animated surfaces and procedural material effects. Suggested expertise includes technical artist, shader engineer, rendering reviewer.

1. Identify the actual engine, rendering path, passes, color space and supported hardware. Define source textures, coordinate space, masks, time source and per-instance parameters. Confirm scene color, depth, normals or motion buffers are available before depending on them.
2. Sketch the operation order, from coordinates and noise to threshold, edge, lighting, alpha and compositing. For a dissolve test both endpoints and edge width. For distortion bound offsets near depth edges and the viewport. Decide alpha convention, depth writes, sorting, shadows and fallback when buffers are unavailable.
3. Return a parameter contract and engine-appropriate graph, pseudocode or requested implementation. Compare hard edges, transparencies, moving camera, low precision, multiple instances, time reset and fallback materials. Claim compilation only after running the target compiler.

## Motion and Trails (motion-effects)

Create ribbons, motion trails, afterimages and speed cues without obscuring player control. Suggested expertise includes motion designer, geometry programmer, animation reviewer.

1. Choose the tracked attachment or sample path, world or local space, and the action interval. Decide whether samples depend on time, distance or curvature. Define width, taper, facing, opacity, texture coordinates and maximum trail length.
2. Carry unused distance between updates. Interpolate enough samples to avoid gaps but clamp catch-up after a hitch. Break the strip on teleport, respawn, camera cut or a changed attachment. Prevent twisting at direction changes and fading ghosts from resembling active targets.
3. Return sampling rules and a trail profile. Test idle, sharp turn, sudden stop, animation cancel, velocity change, low frame rate and teleport. Check both ends of the path and a reduced-motion version.

## Dynamic Light Effects (light-effects)

Design transient lighting, glows, flicker, bloom and illumination from changing game events. Suggested expertise includes lighting artist, exposure specialist, rendering budget reviewer.

1. Identify the emissive source, affected surfaces, occluders, light range and scene exposure. Separate self-emission, illumination and post-process bloom. Establish the bright and dark reference scenes before tuning an effect.
2. Bind intensity and color to a shared envelope or source state. Set shadow priority, falloff, occlusion, pooled light ownership and overlap limits. Prefer a stable glow or surface response when a transient light is too expensive. Avoid repeated high-contrast modulation.
3. Return an intensity timeline and fallback. Test bright daylight, darkness, automatic exposure recovery, many simultaneous events, shadow loss and source removal. Confirm no light remains after pool reuse or a room transition.

## Screen and Camera Effects (screen-effects)

Tune screen overlays, hit direction, damage feedback, camera impulse, distortion and transitions. Suggested expertise includes camera designer, compositing artist, sensory accessibility reviewer.

1. Identify affected viewers, viewport, camera owner, foreground UI and which elements must stay steady. Separate persistent condition from momentary impact. Consider an object-local solution first when only one object matters.
2. Define attack, hold, decay, blend order, maximum combined intensity and rules for new events. Bound shake, zoom, blur and brightness. Preserve aim, captions, focus indicators and menus. Provide camera-stable, reduced-flash and reduced-motion alternatives without losing directional information.
3. Return per-view timing, composition order and reset rules. Check overlapping hits, cutscene skip, pause, death and respawn, split views and scene exit. Verify the camera returns to its current intended pose even if the underlying target moved.

## Interface Effects (interface-effects)

Design UI animation, transitions, rewards, selection, hover, focus, rejection and confirmation effects. Suggested expertise includes UI motion designer, input specialist, accessibility reviewer.

1. Map the interaction to focus, press, preview, pending, accepted, denied, cancelled and restored states. Separate tactile response to input from confirmation of success. Preserve hit areas, focus, text contrast, localization and reading order.
2. Build interruption and reversal from the current pose. Never let decoration own input eligibility. Group reward bursts by transaction. Keep numbers accurate during a skip or fast-forward. Use static icons, outlines and labels as alternatives to movement.
3. Return a transition table, animation priorities and static equivalents. Test rapid taps, long labels, keyboard or controller focus, delayed failure, stacked rewards, a modal opening mid-animation, low frame rate and disabled animation.

## Persistent Effects (persistent-effects)

Design footprints, scorch marks, ripples, wetness, tracks and lasting disturbances with bounded persistence. Suggested expertise includes decal artist, world state engineer, persistence tester.

1. Define receiver, surface coordinates, cause, lifetime, overlap policy, disappearance rule and what remains meaningful after reload. Distinguish transient ripples, fading footprints, persistent damage and gameplay evidence. If a track is a clue, preserve its meaning at all quality levels.
2. Choose decals, masks, mesh changes or a state-driven representation. Attach moving marks to their receiver. Prevent bleeding across corners and unrelated objects. Bound density by region, merge compatible marks and evict expendable detail first. Drive drying or covering from world conditions.
3. Return a residency and cleanup policy with a timeline. Test moving geometry, deep overlap, rain after dust, zone unload, time skip, save and restore, and a saturated pool. Verify that old cosmetic events do not replay on load.

## Effects Optimization (effects-optimization)

Budget and profile VFX simulation, transparent overdraw, draw calls, memory, pooling and quality levels. Suggested expertise includes rendering engineer, runtime profiler, visual quality reviewer.

1. Establish the target device, resolution, frame budget, baseline scene and worst credible overlap. Capture effects off, one effect, repeated effects and peak combinations with a fixed path and seed. Separate CPU simulation and submission, GPU fill and shading, allocations, memory and hitching.
2. Estimate simultaneous particles per source, burst overlap and instance count. Compare with measured active counts when possible. Isolate transparent coverage, material switches, collisions, dynamic lights and simulation cost one variable at a time. Prefer a measured bottleneck over raw particle count.
3. Return a cost table and degradation ladder. Cap secondary bursts, scale emission, simplify shaded area and lights, pool with full reset and preserve key silhouettes. Test low settings, offscreen culling and reentry, a long idle and rapid scene changes. Report device timings only when captured.

## Effects Review (effects-review)

Independently critique game VFX for plausibility, style, readability, integration, lifecycle, accessibility and cost. Suggested expertise includes independent VFX critic, gameplay readability reviewer, performance skeptic.

1. Freeze a revision and score the six review questions in the effects contract with evidence. View at gameplay scale and normal speed first. Compare the onset, key frame, decay, crowded state, low setting and effects-off control when available. A still supports composition claims only.
2. Try to disprove the strongest interpretation. Does a spark imply a hit that never happened? Does a decorative ring resemble a hazard? Does a bright impact conceal the next target? Identify what survives muting and motion reduction. Separate stylistic preference from a blocked decision.
3. Return ranked findings with event, frame or location, observed result, consequence, smallest correction and retest. Preserve successful features. Use a non-author for independent review. Record missing tests if independent, device, playback or human evidence is unavailable.

## Missing Effects Review (missing-effects-review)

Find missing world reactions and absent action feedback by tracing contacts, state changes, environmental forces and aftermath. Suggested expertise includes interaction observer, environmental continuity artist, skeptical editor.

1. Start from the player's actions and changes in the world, including quiet events. Enumerate a representative successful action, failed attempt, interruption, repeated action and return. For each trace source, receiver, contact, immediate response, propagation, residue and recovery. Inspect relevant evidence before examining the proposed effect list.
2. Classify each link as present, intentionally quiet, missing, misleading, redundant or unobservable. Look for contact without displacement, rain under roofs, light without a source, vegetation unaffected by nearby movement, damage with no state cue and marks that survive an impossible reset. Test if a pose, shadow or material adjustment solves it without adding particles.
3. Return the highest-impact gaps with causal evidence, owner, minimal response, intensity, fallback and verification. Prioritize false gameplay information over decoration. Explicitly recommend no change where silence or restraint serves the brief. Repeat the causal trace and check a sibling action after repair.
