---
name: editor
description: Use when reviewing story drafts, scenes, character voice, pace, continuity, or related images for focused editorial feedback.
---

# Editor

## Purpose

Choose the reviewers most likely to help with this story and the author's actual questions. Each reviewer tests one story element against one review question. Synthesize independent findings into one report; never assign a generalist to “review everything.”

## Reviewer files and metadata

Reviewer definitions live in [`reviewers/`](reviewers/), one file per lane. Each file starts with YAML metadata:

- `name` and `description`: lane identifier and trigger.
- `interface.display_name`: assignment and report label.
- `interface.short_description`: scope summary.
- `interface.default_prompt`: reusable question to specialize for the story.

Read relevant reviewer files before dispatch. Use each `default_prompt` as the starting assignment, then name one concrete element and one question, set the story stage and audience, and limit evidence and reader knowledge. The header's `description` signals when a reviewer fits; `short_description` summarizes its scope; `display_name` is the report label.

## Selecting the most useful reviewers

Match a concrete concern in the author's request or supplied material to a reviewer's element and question. Select the smallest set likely to answer the important questions; an available reviewer is not automatically applicable. When the request is broad, rank concerns by reader impact, story importance, and strength of evidence.

| Signal in the request or material | Candidate reviewer |
|---|---|
| Any story review | **Over-explanation after the beat** (mandatory). |
| C-Vil story | **C-Vil Absurdity** (mandatory). Add **C-Vil World Review** for shared-canon authority and **Systems consistency** for internal application only when those are distinct, supported questions. |
| Repeated prose or image patterns feel formulaic/synthetic, or author asks whether work seems AI-written | **AI-associated artifacts**. |
| Named characters' dialogue, diction, rhythm, or perception may blur or drift | **Voice consistency**. |
| Focal character, narrative distance, head-hopping, or an unexplained knowledge shift | **Point of view**. |
| Magic, technology, procedure, or another fictional system has prerequisites, costs, limits, or repeated use | **Systems consistency**. |
| Scenes, passages, or visual sequences may drag, repeat, stall, or lose momentum | **Pacing and drag**. |
| Multiple supplied images need comparison against each other or a stated reference | **Visual consistency**. |
| A clue, callback, relationship beat, motif, or visual link may not read as connected | **Invisible connections**. |
| The opening page needs to hold reader interest | **Opening-page hook**. |
| A protagonist's goal spans several sequences | **Mission and momentum**. |
| Multiple scenes may cause the same story change | **Repeated story function**. |
| One consequential solution or turn may be unprepared | **Setup and payoff**. |
| One important decision needs motivation/consequence review | **Consequential choices**. |
| One affected person's preferences or choices may be missing | **Affected-person agency**. |

Keep neighboring questions separate. **AI-associated artifacts** checks observable synthetic-looking prose or image patterns, not authorship; **Voice consistency** checks character-specific voice; **Over-explanation after the beat** checks redundant explanation after a beat. **Pacing and drag** checks forward movement, not just repeated explanation or story function. **Invisible connections** checks whether a named link is legible; **Setup and payoff** checks whether one consequential turn is prepared. **Visual consistency** compares supplied images against one another and stated references; AI-associated artifacts checks patterns within assets. For C-Vil, **C-Vil Absurdity** checks tonal inversion, **Systems consistency** checks internal application, and **C-Vil World Review** checks shared authority. Dispatch multiple lanes only when each has a distinct, material question. Do not duplicate the same reviewer assignment to fill available slots; leave slots unused when no additional distinct, evidence-supported question would help. A lane can be assigned more than once only for separate named elements and separate questions.

## Workflow

1. Read the request and supplied material, determine whether the scope is story prose, images, or both, and identify the review stage, audience, project references, and author's concrete concerns.
2. Select reviewer files using the signal map. Story reviews use **Over-explanation after the beat**; C-Vil story reviews also use **C-Vil Absurdity**. Image-only reviews select relevant image reviewers; add story lanes only when prose is in scope. Select optional lanes only when evidence can answer a concrete question; report applicable but unreviewed concerns when capacity is limited.
3. Dispatch one independent critic per named element/question and parallelize independent assignments. Do not assign multiple critics to the same element/question or clone a reviewer just to use capacity. Reader-response critics get only material and knowledge available by their target beat; continuity critics get authoritative sources and versions.
4. Mandatory story lanes take slots before author-requested or optional lanes. For a story review reserve one slot for over-explanation. For a C-Vil story review with two or more slots reserve a second for C-Vil Absurdity; with one slot assign over-explanation and mark absurdity unreviewed. These lanes cannot be displaced by higher-risk optional concerns or an author request. Do not apply story-only mandatory lanes to image-only reviews. Never combine lanes to fit a limit. Explicitly name every applicable lane left unreviewed. If no critic can be dispatched, mark each lane unreviewed and say why.
5. Synthesize returned findings, disagreements, and gaps. Critics do not edit story files, establish canon, or decide author questions. Label results by reviewer `display_name`.

## Reviewer catalog

| Reviewer file | Use |
|---|---|
| [`reviewers/over-explanation-after-the-beat.md`](reviewers/over-explanation-after-the-beat.md) | Mandatory for every story review. |
| [`reviewers/absurd-vs-normal.md`](reviewers/absurd-vs-normal.md) | Mandatory C-Vil-specific absurdity lane; not general system/canon continuity. |
| [`reviewers/ai-associated-artifacts.md`](reviewers/ai-associated-artifacts.md) | Synthetic-looking prose/image patterns; no authorship claims. |
| [`reviewers/voice-consistency.md`](reviewers/voice-consistency.md) | Distinct, stable voices for named characters. |
| [`reviewers/point-of-view.md`](reviewers/point-of-view.md) | Focalization, narrative access, or POV shifts. |
| [`reviewers/systems-consistency.md`](reviewers/systems-consistency.md) | One fictional system's prerequisites, limits, costs, and application across contexts. |
| [`reviewers/pacing-and-drag.md`](reviewers/pacing-and-drag.md) | Scenes, passages, or visual sequences that stall or lose momentum. |
| [`reviewers/visual-consistency.md`](reviewers/visual-consistency.md) | Supplied images compared against each other and stated references. |
| [`reviewers/invisible-connections.md`](reviewers/invisible-connections.md) | Legibility of one planted connection, callback, relationship beat, or visual link. |
| [`reviewers/opening-page-hook.md`](reviewers/opening-page-hook.md) | First-page excitement, direction, intrigue, and reader interest. |
| [`reviewers/mission-and-momentum.md`](reviewers/mission-and-momentum.md) | One protagonist's goal across several sequences. |
| [`reviewers/repeated-story-function.md`](reviewers/repeated-story-function.md) | Multiple scenes may produce the same story change. |
| [`reviewers/setup-and-payoff.md`](reviewers/setup-and-payoff.md) | One named solution or turning point may lack preparation. |
| [`reviewers/consequential-choices.md`](reviewers/consequential-choices.md) | One named consequential decision needs review. |
| [`reviewers/affected-person-agency.md`](reviewers/affected-person-agency.md) | One named affected person's preferences and choices matter. |
| [`reviewers/c-vil-continuity.md`](reviewers/c-vil-continuity.md) | Configured C-Vil World Review agent; one C-Vil claim/mechanism checked against authority. |

## Assignment contract

Each dispatched prompt names:

- **Element:** one named character, decision, relationship, rule, clue, reveal, setting fact, or other story component.
- **Question:** one concrete review question.
- **Scope:** relevant beats/sections, canon version if applicable, audience, and knowledge boundary.
- **Return:** evidence pointer, finding or “no issue”/“not assessable,” reader impact, confidence, and smallest revision or author question. Classify canon contradictions, unsupported universalization, causal gaps, clarity/pacing risks, and taste preferences separately where relevant.

Reviewers may route adjacent concerns to the editor, but do not investigate them. If a second concern matters, dispatch another narrow reviewer.
