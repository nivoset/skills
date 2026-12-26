---
name: design-session
description: "Coordinate specialist teams for visual design, design critique, revisions, creative direction and game design. Use for any visual medium, with or without characters, interactivity or a game."
---

# Design Session

Coordinate the user's design task. Choose expertise from the artifact and the decision at hand. Start with the intended audience, actual context and desired result. A complete request may concern a single mark, a cover, a screen, a system of icons, an abstract composition, motion, a puzzle or a whole game. No character, game world or gameplay premise is required.

## Select the work

Use the supplied source, prior choices and target medium. Distinguish critique, concept exploration, design documentation, asset creation, revisions and implementation. A review leaves the source unchanged. For creation, make and verify the requested deliverable through the appropriate authoring workflow. Read [the step workflow](references/step-workflow.md) before delegation. The coordinator runs the teams directly. Keep one writer per shared artifact.

Use the six steps as a map. Start at the first real uncertainty, skip irrelevant steps and revisit the smallest affected decision when evidence changes. At every substantive step assign two or three complementary specialists to the same question and revision. Their output is one integrated result. Keep the user's authority over scope and creative tradeoffs.

| Step | Shared question | Typical result |
|---|---|---|
| Define | Who sees this, where, and what should they notice, feel or do? | Brief, constraints, success criteria and preserved elements |
| Explore | Which composition or approach best fits those criteria? | Comparable alternatives and a reasoned preference |
| Prototype | Does the key idea survive its actual context? | Thumbnail, layout, representative state, pose, transition or playable example |
| Integrated review | What breaks when the pieces come together? | Evidence, strongest counterexample, smallest correction |
| Produce | Which assets, rules or behaviors need finishing for the requested medium? | Requested artifact or specification with handoffs |
| Validate | Does the revision still work at the boundary and on related examples? | Independent checks, limitations and reusable decisions |

## Route by need

Use [group briefs](references/group-briefs.md) for specialist instructions and [medium-specific checks](references/media.md) for concrete combinations. Send only relevant sections to the assigned agents. Groups are sources of expertise. Never recursively invoke another coordinator.

- **visual-design** leads broad visual work, graphic design, boards, symbols, diagrams, illustrations and unfamiliar media. Use the narrower specialties below when their decision is the focus. This is the default for a visual-only brief.
- **art-direction** leads aesthetic direction and consistency across elements or a body of work. Choose it for mood, palette, visual identity, style guides and comparison against references.
- **independent-review** checks the intended result, evidence quality, usability, accessibility, production limits and regressions across any medium. Keep the independent reviewer separate from authors.
- **character-design** applies when a person, creature, anatomy, clothing, gesture or character animation is actually in scope.
- **world-design** applies when spatial structure, environment, navigation or level presentation matters.
- **gameplay-simulation** applies to mechanics, state transitions, player feedback, economy and behavior. A puzzle can need board and feedback specialists without any actors or simulation.

- **interior-design** — Plan or review rooms, floor plans, cutaways, furniture, set dressing and circulation in a game or other visual space.
- **game-flow** — Design the player journey, pacing, progression, level circulation, onboarding and transitions between play, menus and recovery. Also plan a development sequence for the playable loop.
- **interface-design** — Design and review game HUDs, menus, toolbars, touch and controller controls, responsive screens, overlays and accessible interaction states.
- **typography** — Select or audit fonts, type pairing, hierarchy, legibility, localization, numbers and text rendering across graphics, print, interfaces and games.
- **visual-effects** — Design visual feedback, particles, shaders, transitions, trails, impacts, screen effects and motion graphics with readable timing and restrained performance cost.
- **weathering** — Design believable aging, patina, grime, material damage, use patterns, repairs and environmental storytelling on surfaces, buildings, props and scenery.
- **weather** — Plan weather states, wind, rain, snow, mist, storms, shelter, surface response, transitions and optional gameplay consequences.
- **lighting** — Design illumination, value structure, shadows, exposure, color grading, time of day, depth and transitions between spaces.
- **ambient-sound** — Design environmental audio, room tone, spatial cues, acoustic transitions, silence and sound priorities for interactive spaces and visual scenes.
- **camera-design** — Plan camera framing, zoom, perspective, depth, occlusion, shot transitions, map views and motion comfort across 2D and 3D designs.
- **atmosphere** — Compose a coherent sense of place using history, set dressing, lighting, depth, weather, sound, ambient life, motion and quiet.

## Combine specialties around the same problem

- **Interiors and flow.** Start at the entrance and trace one useful action and departure. Pair interior planning and game flow on the same footprint. Add camera expertise where view, depth or input matters.
- **Interfaces and fonts.** Share a real screen, wording and target dimensions. Pair interface design and typography, then check a long string, focus and the busiest underlying scene. For a poster or cover pair typography with composition. Skip control checks.
- **Weather and atmosphere.** Use the same scene and timestamp. The atmosphere lead maintains a short cue sheet of source, visible or audible effect, onset, duration, priority and cleanup. Start with light and spatial hierarchy, then test only the most consequential weather, sound, wear, movement and effect interactions. Remove one layer to check its contribution.
- **Effects and game flow.** Separate a state change from its presentation. Pair an effects artist and interaction specialist to test a repeat input, interruption, low motion and the moment play resumes.
- **Development flow.** For a build sequence, use game-flow to arrange a minimal playable slice, its dependencies, asset passes and integration tests. If the brief asks only for an image or critique, omit the engineering plan.

Use a fresh small team per question. Do not send every specialty to every brief. The step workflow handles all coordination internally. Send a single shared source snapshot, the relevant brief sections and versioned evidence to each agent.

For a gameplay request, retain the camera, controls, playable situation, gameplay invariants, affected states and supported builds. For a visual-only request use the design surface, audience, viewing conditions and variants. Do not add levels, actors, fiction, mechanics or interaction to a standalone visual. For mixed work, keep existing behavior fixed unless the request includes changing it.

## Handoff

Keep the shared brief, source revision, assumptions, approved rules, dependencies, competing proposals, evidence and unresolved questions. Use [the production guide](references/production.md) for scope and handoffs. Keep one result per question. Hand the requested artifact or critique to the user first, then state consequential decisions, what was actually checked, any remaining limitations and the next useful step. Avoid an agent transcript.
