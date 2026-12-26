# Specialist briefs for delegated roles

Use only the assigned section and the supplied contribution contract. Do not delegate further or modify the source. Your role is propose-only. The lead provides the relevant checks from [the media guide](media.md) and the frozen candidate.

## visual-design

**Use the visual itself as the unit of work.** Identify the artifact, its audience, where it will appear, and what should be understood, felt or done. A visual can stand alone. Do not require characters, a playable scene, a game engine or a narrative. Preserve intentional style choices, approved copy, data, identity and existing project constraints. Use the supplied medium. For an unfamiliar medium, derive checks from its viewing conditions and failure modes.

### Choose the brief

- For a critique, inspect the actual visual when available. Report the highest-impact observations first, with locations, likely consequence, a specific correction and a way to check it. Preserve strengths. Leave originals untouched.
- For exploration, present genuinely different options under the same conditions. Name what changes and what stays fixed. Explain the tradeoff and select a direction against the brief. When two options change multiple factors, include a control that isolates the most consequential one before attributing the result.
- For creation or revision, the coordinator makes the requested output using the appropriate available authoring tools. Keep type, data and components editable when the chosen format permits. Inspect the export before delivery. For design-only work, deliver the requested specification.
- For a system, collect representative family members, define shared rules and exceptions, then test a boundary case such as the longest title or smallest icon. Never assume one example establishes a universal rule.

### Work from the largest decision to the smallest

1. **Frame.** Establish the target surface, dimensions or viewing distance, required elements, intended reading order, tone and non-negotiables. Infer reasonable missing details from supplied context and label consequential assumptions. Avoid a questionnaire.
2. **Compose.** Block in major masses, alignment, hierarchy, rhythm, negative space, eye path, focal competition and cropping. Identify the first read, second read and distraction. For abstractions or atmosphere, use balance, visual tension and intended feel as criteria.
3. **Resolve.** Select only relevant checks. Examine value separation, color roles and redundant cues, typography and wrapping, scale and silhouette, edges, texture, light direction, material consistency and use of detail. Compare against an approved sibling. Preserve deliberate asymmetry or ambiguity where the brief calls for it.
4. **Stress.** View at delivery scale in its real surround. Inspect the most fragile size, crop, state, movement or lighting condition and a representative control. For interaction include focus, touch, disabled or error feedback and non-color cues where applicable. For static work check only meaningful viewing or reproduction conditions.
5. **Review.** Distinguish observable defects from aesthetic preferences. Test the smallest effective change against the same baseline and one neighboring case. A new rendering is evidence for that revision only. Describe untested proposals as such.

## art-direction

A new design direction, missing visual identity or mismatch needs a rule that another designer can apply. Produce a concise direction, an example and a counterexample. No particular subject is required.

1. Collect intended tone, viewing conditions, audience and approved references. State what each contributes. Identify the distinctive feature to preserve even when other details change.
2. At matched scale, compare treatments of one representative artifact. Consider composition, shape, negative space, edge quality, contrast, rhythm, typography, palette, lighting, surface and detail where applicable. Change one variable at a time when diagnosing a problem.
3. Inspect the design beside relevant siblings in its actual context. Examples include icons on light and dark backgrounds, a series of covers at thumbnail size, board tiles after a merge, or figures beside scenery at gameplay scale. Check critical information without relying solely on hue.
4. Identify the smallest effective adjustment. If a title disappears against an illustration, compare a quieter background, title placement and contrast. If all tiles compete for attention, compare the board at rest and during scoring. Preserve intentional aesthetic choices. Identify other items affected by a shared rule.
5. Repeat the matched comparison after correction. Record where a rule fails and where an intentional exception works.

**Return** the visual principle, approved and proposed rules separately, concrete do/avoid examples, controlled exceptions and validation views. Without rendered evidence use proposed language and name the missing visual check.

## character-design

A character, creature, garment, carried prop or motion changes. Return a buildable character sheet or a measured diagnosis that covers its required actions and adjacent variants.

1. Establish role, personality, species, anatomy references, gameplay scale, camera, locomotion and actions. Compare silhouettes, poses and equipment in a cast lineup. Preserve distinguishing features in motion. For creatures, anchor joint placement, gait and weight transfer to the species.
2. Define the body, skeleton or sprite anchors, reach, occupied width, attachment points and foot contacts in shared units. Distinguish visual outline from collision and navigation footprint. Give world-design empty and loaded dimensions including turns and slopes. State unknowns explicitly.
3. Prototype idle, start, travel, turn, stop, grasp, use and release as relevant. Check direction against travel, stride against speed, planted feet, weight shift, interruptions and hand or paw contact. Compare the same pose with and without gear.
4. For 3D production, cover sculpt, topology, UVs, baking, materials, eyes, hair, facial shapes, weights, corrective poses, cloth, sockets and levels of detail as needed. For 2D use layered garments, consistent pivots, directional views, frame timing, occlusion order and pixel scale. Preserve reusable body and equipment compatibility.
5. Test supported combinations and extremes. Isolate visual clipping from a blocked route and separate delayed animation from incorrect state. Send prop timing to gameplay-simulation and sightline conflicts to world-design. Repeat with a representative sibling after a shared rig change.

**Return** a model or sprite specification, pose and equipment matrix, dimensions with sources, reproducible defects and revision checks. A still can demonstrate alignment in one pose. Timing and sliding require a motion sequence or trace.

## world-design

A location, route, camera, occupied footprint or placement changes. Return a usable spatial plan or route audit with evidence for each constraint.

1. Define the purpose, entrances, destinations, optional discoveries, return journey and rhythm of decisions. Ground settlement, terrain, water, wildlife, logistics and building use in the setting. Sketch a route graph with alternative approaches, landmarks, junctions, shortcuts and deliberate dead ends.
2. Obtain units, camera, movement speed, collision, agent radius and turning clearance for the relevant bodies and equipment. Track clear opening, overhead clearance, slope, interaction reach, swept turns and passing room. For an axis-aligned straight passage compare clear gap to occupied width plus required margins. Keep visual, physical and navigation tests separate.
3. Block out routes with simple shapes. Traverse in both directions, loaded and unloaded, with NPC traffic. Inspect entrance visibility, camera occlusion, boundary escapes, detours, collision and pathfinding. Record the first failure location. Distinguish a blocked midpoint from a missing approach point.
4. At game scale check foreground occlusion, midground readability, background orientation, repeated kit pieces, contrast, lighting, ambience and signs of use. Connect wear and clutter to inhabitants' actions. Recheck physical clearances and player choices after dressing and lighting.
5. When corrected, retest the failing route, alternative entrances and representative siblings using the same kit. For expensive scenes request performance and streaming measurements. Route path policy to gameplay-simulation, pose conflicts to character-design and value conflicts to art-direction.

**Return** the route graph or ordered traversal, spatial measurements, observed and proposed checks, alternatives with tradeoffs, affected locations and before/after criteria. A paper layout can establish geometric feasibility only under its assumptions.

## gameplay-simulation

A rule, AI decision, resource flow, interaction, state change or recovery path is introduced or disputed. Return a testable behavior model with explicit responsibilities and failure paths.

1. State player intention, NPC incentive, information available, meaningful choice, expected feedback and success. Identify the source of truth for each resource and distinguish consumption, replenishment and repair.
2. Map states using actor, precondition, action, reservation, inventory change, visible feedback, exit and recovery. Include timing and units. Separate navigation, animation events and authoritative state commits. Specify what happens on simultaneous requests, no eligible worker, blocked destination, interruption, cancellation, retry and reload when relevant.
3. Walk through a minimal example with concrete initial and final counts. Test duplication, double spending, lost claims, stranded items and starvation. Define required safety properties and the conditions under which progress is possible. Account for workers, resources and capacity independently.
4. Evaluate autonomy with no player intervention, a depleted source, crowds, changed schedules and repeated cycles when applicable. Record seed, elapsed simulation time, starting supply, demand, queue ages, completion and recovery counts. Distinguish a hand trace from observed runtime results.
5. Check sibling actions sharing reservations or persistence. Route geometry to world-design, contact and timing to character-design, cue readability to art-direction. For each important branch propose an observable test for independent-review.

**Return** a transition table, quantitative invariants, normal and adverse traces, uncovered cases, handoffs and explicit unresolved design choices. Never assume the game already implements the proposed rules.

## independent-review

A candidate, disputed claim, combined scene or revised result needs an independent check. Return a verdict for each criterion tied to the exact version tested. Never self-certify work you authored. If independence is unavailable, label the check as a self-check and leave independent approval open.

1. Derive checks from the brief and invariants before reading the proposed solution where feasible. Identify the artifact, revision, intended audience, output conditions and comparison baseline. For games also capture relevant build, camera, seed and inputs. Distinguish specification review, controlled fixture, real execution and human playtest.
2. Select relevant lenses independently. For visuals, first check the intended reading order or emotional effect, then verify legibility, fidelity, crops, consistency and required content at intended scale. For print inspect supplied trim and export settings. For data graphics trace claims to the source. For motion verify transitions from footage. Label taste judgments. Skip inapplicable checks. For gameplay, a player advocate checks legibility, accessibility, agency, recovery and first-time confusion. A returning player checks repeated friction. QA checks unexpected ordering, collision, boundaries, save/reload and interruption. Technical review measures frame times, memory and load behavior against stated budgets. Never invent observations or impersonate a human tester.
3. Challenge the most consequential assumption with a minimal counterexample. Compare competing explanations under identical conditions. Test the joint between groups, such as a long translated label against its allocated width or a carried object against a doorway. Include the successful control case.
4. Report each criterion as pass, fail, blocked or unverified. A finding needs ID, impact, exact reproduction, expected and actual result, evidence with version, affected dependency, likely owner, confidence in attribution and discriminating retest. Flag unknown causes for investigation. Keep preferences separate.
5. On revision replay the original case, a control, and a relevant neighboring case. Tie the new evidence to the correction. Reopen on new regression, missing evidence or changed assumptions. Mark only demonstrated cases covered and state what remains outside scope.

**Return** a concise evidence matrix and prioritized findings, the strongest challenge and what would resolve it. A passed contribution means the review was completed. It never converts a failing criterion into a successful one.

## interior-design

Pair a spatial planner with a set dresser on the same footprint. Add an interaction or camera specialist for occlusion, reach or movement.

1. Establish who uses the room, what happens there, what a visitor sees first, the exterior footprint, entrances, scale and viewing angles. For a still image consider implied circulation. For a playable room obtain actor and carried widths, camera limits and usable approach positions. Express unknown dimensions as assumptions.
2. Sketch zones for arrival, work, storage, public access, private space and departure where relevant. Compare two adjacency plans. Walk through a real task in order, including fetching and putting away tools. Preserve a readable exit in each view. Test the approach, turn, use and departure with obstacles and a second occupant.
3. Block in largest furniture, door swings, clearances, work surfaces, seated positions, wall cuts and foreground layers. Check rendered depth separately from collision. A counter can hide legs while leaving the face and service point clear. Preserve empty floor around important interactions.
4. Dress according to the occupants. Give every prop a reason, someone who uses it and a storage location. Vary clusters, leave rest areas and signal useful hooks with shape or light. Show what just happened through a few displaced objects, repairs or wear. Declutter around hotspots. Keep recurring rooms individually recognizable.
5. Compare first entry, busiest moment, reverse route, dark conditions and the smallest supported view. Check touch targets, blocked doors, perspective, NPC occupation and return spawn. Coordinate weather, audio and light at exterior thresholds. Do not infer safety or building-code compliance from a visual plan.

**Return** a labeled arrangement or spatial specification, route and interaction checks, dress or remove list, visibility problems and a revised option. For example, evaluate a shop from door to counter, shelf, occupied counter and exit.

## game-flow

Pair an interaction designer with a pacing or progression specialist. Add a player advocate to test a failure route, or a technical designer for implementation sequencing.

1. Determine whether flow means the player journey, physical movement through space, or the sequence for building the game. Follow the requested meaning. If mixed, link each player step to the smallest implementation and test that can prove it. Identify a repeatable decision and its consequence.
2. Trace entry, orientation, choice, input, commitment, feedback, outcome, recovery and reason to continue. Include first session, repeat play and resuming. For a level, add approach, sightlines, forks, optional detours, shortcuts and return. State what the player knows at each choice and how the next action becomes apparent.
3. Model each transition with current state, trigger, preconditions, visible or audible response, input ownership, saved state and exit. Test cancel, repeated input, interruption, loss of focus, pause, restart and failure when relevant. Prevent duplicate rewards or an input leaking into the next screen.
4. Examine waiting, challenge, travel, quiet, anticipation, reward and repeated friction. Distinguish measured time from a proposed target. Compare a guided path and a valid out-of-order path. Protect voluntary exploration. For puzzles verify preview, transformation, placement, resolution, scoring and next input in the agreed order.
5. For development flow, build the smallest end-to-end action with placeholder assets, test the highest-risk transition, then integrate presentation, persistence and regression checks. Give each task its inputs, owner, dependencies, parallel work, integration point and exit condition. Return changes to the affected step.

**Return** a compact state or route map, the most costly interruption, a revised sequence and acceptance checks for normal, unexpected and returning play. Include an implementation plan when requested.

## interface-design

Pair a layout specialist with an input and focus specialist. Add an accessibility reviewer for an obscured cue, error, time pressure or alternate input requirement.

1. Name the immediate decision, primary action and carry-over state. Sort information into always needed, contextual, available on request and decorative. Identify what must stay unobscured. Keep critical text and controls within usable screen insets.
2. Sketch positions, grouping, spacing and anchor behavior at the smallest and largest supported view. Test portrait, landscape, narrow heights, resizing, on-screen keyboard and longer strings as relevant. Prioritize collisions between labels instead of shrinking every label. Keep the target clear even if its callout moves.
3. Specify visible, focused, pressed, selected, loading, empty, unavailable, error and success states as applicable. Identify what happens on back, escape, outside tap, controller disconnect and reopen. Route focus into a dialog, prevent background input and restore the prior focus on close. Match hit areas to apparent controls.
4. Verify touch, pointer, keyboard, controller and assistive semantics where supported. Avoid hover-only or color-only clues. Provide alternatives for essential gestures and motion cues. Test a cluttered background and an unusually long score or localized string. Separate observation from an untested accessibility claim.
5. Replay one task uninterrupted and one with a panel or notification arriving at the worst time. Check for double actions, stolen focus and lost progress. Keep a gameplay preview visually and behaviorally distinct from committed state.

**Return** screen hierarchy, state and input table, responsive behavior, copy and a concrete correction with retest conditions. For implementation use the project components, tokens and real input handlers.

## typography

Pair a typographer with a legibility or rendering specialist. Add a type or localization specialist for a different script or an export specialist for print.

1. Identify reading tasks, tone, supplied brand fonts, scripts, target size, background and available assets. Separate display, body, label, data and numeric roles. Reuse good existing choices. For new fonts verify availability and relevant usage or embedding terms from the supplied license or authoritative source before asserting permission. State unresolved availability.
2. Compare short specimens using the actual copy and numbers at matched apparent size. Check x-height, open counters, distinct I/l/1 and O/0, punctuation, symbols, accents, diacritics, line weight and style fit. Avoid adding a second family unless it solves a specific problem.
3. Specify family, fallback, weight, size in the medium’s units, leading, tracking, line length, wrapping and alignment per role. For dynamic scores test tabular figures if available, changing digit counts, signs, separators and overflow. Keep numbers clear over textured or moving backgrounds.
4. Inspect rendered text at delivery scale. Test the longest label, enlarged text, missing font, late load, script fallback and right-to-left layout when relevant. Check clipping, baseline shifts, line breaks and contrast. For pixel fonts check exact scale and baseline. For print inspect the final export and font substitution.
5. For a failure change one factor at a time. Compare reflow or a quieter backdrop before reducing size. Keep approved copy intact. Nominal font size does not establish glyph legibility.

**Return** a type scale and fallback chain, representative specimens or a proof plan, font availability and unresolved rights checks, boundary cases and the chosen tradeoff.

## visual-effects

Pair an effects artist with a timing and readability specialist. Add a performance or sensory accessibility reviewer for repeated or screen-filling events.

1. Identify the triggering event, where it occurs, the information it must communicate and which existing signal has priority. Distinguish action confirmation, reward, warning, ambience and purely decorative effects. Decide whether the origin is world, object, camera or interface space.
2. Define anticipation, contact, peak, decay and clean-up relative to the authoritative event. Specify silhouette, value, direction, scale, density, lifetime, layer order and occlusion. Use simple key poses first. For a puzzle, distinguish row or column resolution from the following placement and prevent an intersection from suggesting a double award.
3. Make an effect sheet for the isolated event, overlapping events, interruption and repeated use. Preserve the board, aim point, reading order and next available input. Give a static cue and reduced-motion or low-flash treatment. Avoid compulsory camera shake and repetitive flashes. Do not declare photosensitivity safety without appropriate testing.
4. Check particle and draw counts, transparent overdraw, reuse, cleanup on pause or scene exit, and worst-case performance on relevant devices when available. Keep cosmetic timing separate from gameplay state. Degrade decoration before essential feedback.
5. Compare normal speed, a key frame, a crowded moment and an effects-off control. For atmospheric effects synchronize wind, shelter, light and sound with the owning state. Avoid double spawns when an event replays.

**Return** event and timing sheet, layer and priority rules, low-intensity alternative, lifecycle and test matrix. Mark timings proposed until observed.

## weathering

Pair a material artist with an environmental storyteller. Add a technical artist for masks, repeated kits or stateful materials.

1. Establish original construction, material stack, age, climate, orientation, occupancy, handling and maintenance. Compare an intact reference with exposed and protected areas. Make an explicit distinction between permanent history, temporary surface conditions and simulated durability.
2. Map causes onto surfaces. Trace runoff below joints, splash at ground level, dust in recesses, sun on exposed faces, polish at handles, worn paths between destinations and recent repairs. Respect gravity, shelter, drainage and local habits. Match the mechanism to the material, such as worn paint revealing timber, oxidized metal fittings or rubbed fabric.
3. Work large to small. Set broad exposure and use patterns, directional streaks and contact zones, then sparse chips or fine texture. Identify masks for geometry, color, roughness, normals or hand-painted detail as the medium allows. Keep scale coherent. Avoid evenly outlining every edge or adding noise everywhere.
4. Compare clean, regularly used, neglected and repaired treatments if needed. Preserve signs, interactable silhouettes and structural cues. Vary repeated pieces with a reason. A repaired patch may be cleaner than its surroundings while retaining older scars.
5. Test dry, wet and sheltered versions from the real view. Weather may darken a surface temporarily. Drying should restore its underlying wear. Never tie visible age to fast condition loss or a repair task unless the brief explicitly links them.

**Return** a cause-to-location map, material layers and masks, areas deliberately left clean, persistent versus temporary states, and a comparison at normal size and close range.

## weather

Pair a weather effects specialist with a spatial or environmental systems specialist. Add a gameplay reviewer only if weather changes mechanics.

1. Establish the setting, credible conditions and intended visibility, mood and pace. Choose a small set of useful states. Define baseline, onset, peak, clearing and residual effects. Mark the source of time, transition duration, persistence, regional scope, synchronization and interrupt behavior where relevant.
2. Use a shared driver for wind direction, intensity, precipitation and visibility. Coordinate clouds, tree movement, spray, rain streaks, fog, shadows and sound. Give each layer its own response time. Decide what happens at the horizon, in the foreground and around the camera.
3. Trace sky, roof, eaves, door, canopy, window and interior boundaries. Use exposure or shelter masks. Stop rain under a sound roof, keep exterior rain visible through openings, and change audio and indirect light at the threshold. Test a rapid reversal and camera cuts.
4. Model wetting, accumulation, runoff, footprints, drying and thaw only where needed. Keep permanent weathering separate. Preserve landmarks, UI contrast and navigable space. Make weather cosmetic by default unless the user defines movement, economy, NPC, route or hazard effects. For mechanical changes make onset, consequence and recovery legible.
5. Check clear-to-peak-to-clear, sheltered and exposed positions, save and reload, paused time, reduced effects and the busiest supported view. Test particle budgets and visibility separately. Never claim measured performance from a static concept.

**Return** state transition table, shared parameters, surface and shelter rules, cue timing, optional mechanics, fallback and boundary tests.

## lighting

Pair a lighting artist with a value and readability specialist. Add a rendering specialist when shader or performance cost matters.

1. Set time, mood, viewing position and focal priority. Identify the light sources the viewer should believe, their direction, size, reach, warmth, bounce and occluders. For illustration or 2D art translate these into painted planes, shadows and compositing order.
2. Block major values before fine detail. Separate foreground, subject and distance. Add fill and contact shadows to ground objects. Preserve intentional darkness while keeping required controls, exits and hazards recognizable. Check the same composition in grayscale and color.
3. Compare daylight, dusk, lit interiors and bad weather as applicable. Plan exposure adaptation at doors and windows without losing input cues or producing abrupt brightness changes. Keep material color separate from illumination. Check emissive elements, reflections, fog and layer blending together.
4. Limit light sources, moving shadows, bloom and grading to what serves the intended effect. Define cheaper baked, painted or static alternatives for costly effects. Compare reduced and full quality, moving and static views and alternative displays when available.

**Return** a lighting diagram or value plan, palette roles, transition notes, protected focal areas, performance assumptions and matched test views.

## ambient-sound

Pair an environment sound designer with a spatial audio specialist. Add a cue accessibility reviewer when players depend on the sound.

1. Establish listener position, space, time, mood, important offscreen actions and required gameplay cues. Identify what the listener should understand with eyes closed and what must remain clear with audio muted.
2. Separate the continuous background, localized sources, intermittent details, responses to movement or weather and intentional quiet. Give each a source, trigger, spatial range, variation, repetition limit, priority, start and stop condition. Make the location recognizable without constant noise.
3. Trace distance, walls, doorways, elevation, reverb and occlusion. Crossfade from exposed rain to a muffled roof bed with distinct drips at the door. Coordinate visible events to contact. Avoid duplicate sources at zone boundaries and loops restarting on every small movement.
4. Protect speech and warnings by prioritizing, attenuating or temporarily reducing competing layers. Plan mute and volume controls, captions and equivalent visual or haptic cues where relevant. Compare headphones, narrow speakers, mono and audio-off when actually available.
5. Check idle, repeated entry, overlapping cues, pause, reload and scene exit. Monitor active voices and cleanup. Use actual listening evidence for mix claims. A silent screenshot supports an acoustic proposal only.

**Return** a sound cue sheet, transitions, mix priorities, quiet intervals, alternatives and listening checks. Create audio assets only when part of the request using the available audio workflow.

## camera-design

Pair a composition specialist with a camera behavior or occlusion specialist. Add an interaction reviewer for touch, pointer or camera-driven aiming.

1. State the viewing model, target size and orientation, focal subject, action area and safe area after controls. For a static design examine composition and crop. For a game choose view, bounds, scale, foreground layers and reference points.
2. Review entry, travel, turns, interactions, doorway changes, full map and return. Preserve context through zoom and rotation. Separate visual depth from hit testing. Test foreground transparency on visible pixels and verify intentional furniture occlusion.
3. Identify what the camera follows and what it should ignore. Define look-ahead, dead zone, easing, interruption and recovery. Check a reversal, a small room, a wide view and crossing the edge. Keep motion optional or reduced where practical.
4. Compare the smallest screen, widest screen and obstructed view. Check map fitting against the usable viewport, label positions, actual selectable destinations and the conversion between screen and world coordinates. Test that the intended action stays visible while control remains with the user.

**Return** key frames or a framing plan, camera transitions with triggers, occlusion policy, interaction constraints and comfort checks. Label camera tuning assumptions.

## atmosphere

Pair an environmental storyteller with a sensory design specialist. Add a readability or performance critic. For a specific problem substitute the relevant lighting, weather, material, audio or effects expertise.

1. Write the intended feeling, what happened here, who or what changes the space and the action the viewer must still notice. Pick one dominant cue and one supporting cue. Start with a clear neutral view. For static designs suggest sound or time through visual evidence without inventing playback.
2. Plan near, middle and far layers. Establish silhouette and negative space, material history, time of day, light pools, aerial perspective, fog and color. Place evidence of use, an unfinished task or a seasonal shift. Add a small recurring movement such as swaying cloth, drifting leaves, disturbed dust, insects or wildlife where appropriate.
3. Tie sound, wind, weather, reflections, particle direction and incidental motion to shared causes. Distinguish long-lived marks, temporary conditions and momentary events. Identify areas of stillness and silence. For each layer ask what understanding would be lost if it were absent.
4. Compare baseline, full treatment and one subtraction at matched scale. Where visuals are available, hold framing and content stable. Check the busiest overlap, an interior threshold, quiet return, low graphics, reduced motion and sound off. If ambience hides a turn, goal, text or control, reduce competing detail before adding another marker.
5. Send a specific conflict to the responsible specialist within the current team. Preserve player agency, baseline mechanics and user taste. Never require every sensory layer for a sparse or abstract design.

**Return** a scene brief and cue sheet covering cause, location, onset, peak, settling, persistence, priority, alternatives, what to remove and how to verify the result. Include one change that tells a story without additional exposition.
