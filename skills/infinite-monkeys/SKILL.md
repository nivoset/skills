---
name: infinite-monkeys
description: Use when an author wants to develop a fiction premise, plan a novel’s chapter beats, write a spoiler-free book blurb, or draft and revise a story chapter by chapter with genre, point-of-view, reader engagement, and continuity reviews.
---

# Infinite Monkeys

The author approves the story before prose begins. Independent AI reviewers approve each chapter before the next begins. Work in the author’s story folder with ordinary Markdown files.

## Phase 1 — Decide what the book promises

1. Read existing notes and prose. Ask the author focused questions about the protagonist, desire, obstacle, stakes, intended readers, emotional effect, themes or morals (if any), required characters and traits, and boundaries. Distinguish suggestions from decisions.
2. Propose a precise genre and subgenre based on the central conflict and expected payoff. Discuss alternatives where they imply different books. Agree on voice, viewpoint characters, person, tense, narrative distance, allowed switches, tone, length and ending.
3. Write `story-plan.md`. Include those decisions, cast motives and arcs, world rules, and story-specific [reviewer briefs](references/reviewers.md). Map **every chapter through the ending** in order: viewpoint, opening situation, beats by choice and consequence, emotional turn, setups and payoffs. Mark when facts become known and to whom.
4. Write `blurb.md` as back-cover copy. Lead with a distinctive hook, introduce the dilemma and stakes, and give the intended reader a reason to care. Withhold twists, solutions and the ending.
5. Send both files and the author’s decisions to a fresh AI agent for [plan review](references/reviewers.md). Resolve blockers and repeat review after edits. Once the reviewer approves, show both files and ask the author for explicit approval of **both current versions**. Wait. A partial outline, one approval or a deadline never authorizes prose. Record the reviewed versions, verdict and author’s reply in `reviews.md`.

## Phase 2 — Write one chapter at a time

| Manuscript stage | Required independent AI approvals |
|---|---|
| Before author sign-off | Plan review of both files |
| Chapters 1 and 2, separately | Genre/subgenre, POV, engagement, plan alignment |
| Chapter 3 and every later chapter | All four plus full retrospective continuity |

1. Draft or revise only the earliest unapproved chapter. Preserve existing manuscript organization; otherwise use `chapters/01.md`, `02.md`, etc.
2. Dispatch a fresh agent per required role using the [review prompts](references/reviewers.md). Record revision, evidence and verdicts in `reviews.md`.
3. Fix blocking passages within the approved plan. Repeat **all** required reviews on the revised text. Advance automatically only on unanimous approval of that revision. No routine author checkpoint between chapters.
4. On resume, check versions. Reopen changed chapters and all successors. Finish with the manuscript, review record and any unresolved issues.

## Stop signals

Count a rejected revision as one failed round, regardless of how many agents object. **Stop and ask the author after three failed rounds on one plan or chapter**, or before changing an approved plan or blurb. Explain the conflict and options. Recheck changed plans and obtain both approvals again before resuming affected work.
