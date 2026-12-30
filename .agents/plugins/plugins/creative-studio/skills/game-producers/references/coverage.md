# Find gaps before building more

Trace the promises that matter to the current milestone. Each trace should identify a starting state, cue, possible action, player choice, authoritative transition, perceived consequence, next decision and recovery. Where a link is absent, specify the resulting player problem. A deliberately omitted feature is not a gap.

| Area | Questions that expose missing decisions |
|---|---|
| Identity and audience | What would still feel distinctive on a gray board? What need or mood is at risk? What should never be added? |
| Loop and learning | What can a player do without instruction? What changes, what can they learn, what makes a repeat worthwhile? |
| Rules and world | What if two actions compete, a required resource runs out or the player refuses the intended route? |
| Presentation | Can the camera, UI, animation, visual effects, audio and feedback agree about what happened? Can a player tell without sound, color or vibration alone? |
| Difficulty and motivation | Are failure, recovery, pacing, optional rewards and stopping consistent with the promise? |
| Continuity | What survives a pause, quit, save, duplicate callback or return after a long absence? |
| Production | What content scales with states, equipment, locales, devices or players? Which prototype shortcut would invalidate the test? |
| Evidence | Which decisions are only guesses? Which require an actual device, a longer simulation, a human observer or a working build? |

For relevant gaps record ID, claim and source, scenario, effect, evidence quality, owner, minimal decision, test, status and dependencies. Prioritize threats to the core promise, progress and feasibility. Keep unrelated possibilities out of the milestone. On revision trace downstream evidence back to each changed assumption.

## Worked example

Seed: "A quiet game about guiding lost moths with lanterns." Preserve quiet exploration. A timer or mandatory score is out of scope unless requested.

Proposed moment: Light one lantern to attract a moth, dim it near a second lantern, then watch which light the moth chooses. The player can change the route without a penalty. An alternative is painting a continuous trail. Try the two-lantern version first because it exposes the handoff rule with fewer controls.

| Gap | Owner and decision | Check |
|---|---|---|
| Two lights are equally attractive | Mechanics proposes keeping the current target until a meaningful change | Hold equal brightness, then reverse brightness once. Look for oscillation. |
| The player cannot see which light is active | Design marks the moth's orientation. Sound can reinforce the turn. | Repeat with sound off and confirm a visible distinction. |
| A soothing mood is assumed | Game Tester observes and plans a neutral human session | Separate unprompted behavior from reported feelings. |

Smallest slice: one moth, two lamps, a destination and reset. Defer weather, upgrades and a map. Support the concept if a player can intentionally redirect the moth and recover from a mistaken choice. If the turn is visible but unexplained, compare a clearer cue with a simpler attraction rule before adding content. These are proposals and planned checks. No playtest has occurred.
