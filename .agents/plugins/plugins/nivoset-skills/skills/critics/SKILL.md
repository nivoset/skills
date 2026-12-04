---
name: critics
description: Build evidence-grounded critical reviews from the user's request and available artifacts using at least three specialists, each assigned one distinct review focus. Use for multidisciplinary critique across documents, tickets, images, proposals, plans, research, creative work, and other outputs.
---

# Critics

Build a useful critical review by coordinating independent specialists around a clearly defined review target. Reviewers identify weaknesses, gaps, unsupported claims, and risks within their assigned focus; the coordinator verifies and combines their findings into one actionable review.

Use this skill for broad or multidisciplinary critique. For implementation and code risk reviews, use `vette`; for presentations, use `deck-vette`; for prompt and instruction quality, use `prompt-review` when those specialized skills are available. Do not rewrite the target unless the user asks for revision.

## Establish the review target

1. Infer the review target, intended result, audience, and criteria from the original request and surrounding context. The brief may be a ticket, specification, image, draft, data set, link, or another artifact; do not require a special input format.
2. Inspect relevant supplied artifacts and available workspace or connected sources for specifications, requirements, evidence, and data. Use the original ask and artifacts as the working brief; do not ask whether more sources exist by default.
3. Ask a focused clarification only when the task is complex and a material uncertainty cannot be resolved from the request, artifacts, or available sources. For simpler or non-blocking gaps, state a reasonable assumption and proceed. Mark claims that cannot be checked as unverified.
4. State the review boundary, inferred purpose, and material evidence gaps before dispatching specialists.

If the request and available artifacts provide enough context, proceed without an intake pause.

## Staff the critics

Create at least three independent specialist reviewers for every review. Give each reviewer a concrete role based on the target and assign exactly one primary focus in the output. Examples include factual support, reasoning and internal consistency, completeness against requirements, audience comprehension, feasibility, user impact, safety, or ethical implications. Adapt the roles to the subject rather than using a fixed panel for every task.

Choose reviewers to cover distinct questions that matter to the review. State each role's objective, focus, evidence to inspect, exclusions, and expected finding format. Avoid overlapping assignments. A reviewer may mention an issue outside their focus only when it materially blocks their work; label it as a handoff rather than expanding their review.

Add reviewers when the output spans additional independent domains, audiences, deliverables, or high-impact risks that the initial panel cannot cover. Do not add reviewers merely to increase headcount. At least one reviewer should check the output against its intended audience and purpose when those are relevant; at least one should challenge assumptions or look for important omissions.

Use available subagents for independent reviews. If delegation is unavailable, say so and conduct three clearly separated specialist passes yourself; do not describe those passes as independent reviewers.

## Review through a shared board

Keep a lightweight review board in the conversation or working notes. For work that must persist across sessions or reviewers, use a durable board only when the user or repository workflow calls for one. Track:

- review target, intended output, audience, and scope;
- available sources and evidence gaps;
- reviewer roles and their single assigned focus;
- proposed findings, evidence, confidence, impact, and open challenges;
- duplicate, disputed, unsupported, or resolved findings;
- review status and remaining blockers.

Give each reviewer the same target, brief, and source set, plus their narrow role contract. Ask for findings grounded in the supplied evidence. Each finding should state the location or claim at issue, what is wrong or missing, why it matters to the intended output, and a practical question or recommendation that could address it. Separate observed facts from interpretation. Mark claims `unverified` when the available evidence cannot establish them; do not invent sources or treat reviewer agreement as proof.

## Integrate and challenge findings

The coordinator owns the board and final review. Check each proposed finding against the target and available sources. Merge findings that identify the same underlying problem, even when reviewers describe it differently; combine their evidence and keep all relevant reviewer attributions. Keep separate findings when they require different remedies or have materially different impact. Remove unsupported claims, and retain material disagreement with each position's reasoning. Ask a reviewer for a focused follow-up when a finding is ambiguous, challenged by another reviewer, or depends on a checkable claim that has not been verified.

After de-duplication, rank the unique findings by priority. Judge priority by impact on the stated purpose and audience, likelihood or strength of evidence, breadth of affected material, and urgency or reversibility. Keep confidence separate from impact: a potentially severe but uncertain issue should be ranked and labeled as uncertain, not silently discarded or presented as confirmed. Use clear priority bands such as critical, high, medium, and low; explain the reason for the ranking when it is not obvious.

Use another review round only to resolve a material disagreement, verify a claim, or cover a concrete gap. Stop when all assigned focuses have reported, actionable findings have adequate support or clear uncertainty labels, and further review is unlikely to change the result. Do not manufacture criticism to fill a quota.

## Report

Return one consolidated review with:

1. **Review target and brief** — what was reviewed, for whom, and against which inferred purpose or criteria.
2. **Evidence reviewed and limits** — sources inspected, material assumptions, and claims that remain unverified.
3. **Top priorities** — the highest-priority unique findings first, with a short reason each needs attention.
4. **De-duplicated findings** — all unique findings in priority order, each with reviewer focus, location or claim, evidence, impact, confidence, and recommendation or question.
5. **Disagreements and open questions** — preserve meaningful differences rather than forcing consensus.
6. **Coverage and status** — list each specialist focus as complete, blocked, or not applicable, and state what would improve confidence.

If no actionable findings are supported, say that explicitly and summarize the coverage and evidence limits. A clean review means no issue was established within the stated scope; it does not prove the output is correct or complete.
