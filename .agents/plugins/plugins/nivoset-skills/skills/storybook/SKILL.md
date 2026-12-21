---
name: storybook
description: Use only for planning, reviewing, coding, validating, or drafting stories in this repository, using its continuity runner and repo-local story branches.
---

# Storybook

Use the stage the user asked for. For an existing story, open its brief, branch, executable story, and prose as relevant, then resume from the latest author decisions. For a new story, start with the supplied notes and the [repository playbook](references/repository-and-runner.md). The core code lives in this repository. Keep each story in `stories/<slug>/` on the shared `main` branch. Use a branch from `main` when developing a change in isolation.

## Phase 1: Explore the story

Work with the author to explore themes, ideas, the intended reader experience, and inspirations. For each inspiration, record the qualities to draw on and any to avoid. Mark interpretations as provisional until confirmed. Keep author decisions, possibilities, and open questions distinct in the notebook. Review the ideas and intent with the story-review-board before moving to the outline.

Capture the author's material, provisional ideas, approved facts, questions, and decisions. Record audience, genre, point of view, tone, and any creative boundaries the author establishes. Keep a few hooks open and identify which promise leads the book, which elements can become subplots, and what ending would repay the opening. Set up only the domain experts the story depends on. Give each a versioned reference file, a review trigger, and the tools they can use. See the [review and drafting guide](references/review-and-drafting.md).

## Phase 2: Shape a rough outline

Organize the ideas into a provisional arc of plot and story beats, with an intended ending or possible endings. Preserve room for discovery. Use the story-review-board to review the rough arc at the end of this phase.

Map the major turns by choice, consequence, and required setup. Get independent feedback from literary arts, commercial, believability, consequences, and story structure. Use a nonvoting managing editor to reconcile notes and route disagreements. Three of five establishes creative support for the same version. Contradictions with established canon or author boundaries get their own resolution. Explore a bolder alternative where the intended effect warrants it.

Develop the main cast in a separate pass. Track drives, fears, contradictions, formative memories, beliefs, and relationships. Give important POV beats a note about what the character notices, recalls, and tells themselves. Walk the cast through the outline and revise the affected beats and character profiles together. Before autonomous drafting, record what choices the author wants preserved and what changes should pause the run.

## Phase 3: Build scene by scene

For each scene, work out its purpose, participants, knowledge, choices, consequential actions, and intended outcome. Establish relevant characters, places, items, initial state, and supported beats in the executable story, then replay and review them before drafting that scene. Distinguish model assumptions from approved canon and record facts the runner cannot check for editorial review. Revisit earlier scenes and the outline when later decisions affect them.

Use the story-review-board regularly during scene work: after a chapter or group of scenes, at major turns, before the ending, and when a difficult decision or continuity concern warrants it. Match reviews to the current stage and identify provisional ideas. The author decides which suggestions to accept; review alone does not authorize edits.

### Branch and write executable beats

Use the current `storys` checkout or establish authorized access to it. Check the working tree and branch first. Base a new story on the verified shared core branch, normally `main`. Use a standalone file in `stories/<slug>/<slug>.ts`, with chapters in manuscript order and integer `storyDate(period, position)` keys in event order. Keep the prose beside it as `stories/<slug>/<slug>.md` when the author wants both in Git. Keep reusable runner changes on a separate core change, and keep story-specific rules with that story. Follow the [repository playbook](references/repository-and-runner.md) for exact commands, working API calls, and the current limits.

Track consequential movements, observations, custody changes, item use, and other facts the implementation supports. Give each beat an intended outcome. A planned failure is a valid outcome. Use character or domain review for plausibility and facts whose executable checks are still missing. When adding a genuinely shared rule, write its regression first, run it, implement the smallest change, and run the full checks.

### Replay and revise before drafting

Run the standalone story and inspect the output. Resolve a contradiction by checking what was possible at the moment, what the actor believed, and what the beat is meant to accomplish. Consider keeping the attempt and letting it fail, establishing an earlier cause, or revising the present beat. For each serious alternative, replay the proposed edit and identify affected scenes using actual runner output. Keep results from alternate versions clearly labeled. Run type checking and tests when changing shared rules or story code.

### Draft, review, and reconcile

Turn the validated beats into prose in manuscript order. Preserve intentional failures, reveals, and flashback placement. Draft one chapter at a time and use independent audience readers who know only what the manuscript has revealed. Send questionable character actions to that character's reviewer with only their contemporary knowledge and motives. Triage notes, revise, and reconcile any new consequential action with the executable story. Check act-level pacing, unresolved setups, and character arcs before a final whole-story read.

Report the branch, story and prose paths, commands actually run, and any story facts that still depend on editorial review. Keep the checked-out story branch and commit requested work there. A private remote push uses explicit authorization and available repo access.
