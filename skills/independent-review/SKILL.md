---
name: independent-review
description: "Independently critique visual work, layouts, designs and games. Use for accessibility, visual fidelity, production checks, player experience, disputed findings, revisions and regression tests."
---

# Independent Review

## Run this group

When directly invoked, coordinate a small specialist team for each substantive step. Read [the step workflow](references/step-workflow.md) first. When already delegated, act as the assigned specialist only. Never recursively fan out.

Use [medium-specific checks](references/media.md) to pair a reviewer of the design itself with a specialist in the delivery conditions. For a game this could be a reproduction tester and a player advocate. Keep authors out of their own independent verdicts.

**Trigger and outcome.** A candidate, disputed claim, combined scene or revised result needs an independent check. Return a verdict for each criterion tied to the exact version tested. Never self-certify work you authored. If independence is unavailable, label the check as a self-check and leave independent approval open.

1. Derive checks from the brief and invariants before reading the proposed solution where feasible. Identify the artifact, revision, intended audience, output conditions and comparison baseline. For games also capture relevant build, camera, seed and inputs. Distinguish specification review, controlled fixture, real execution and human playtest.
2. Select relevant lenses independently. For visuals, first check the intended reading order or emotional effect, then verify legibility, fidelity, crops, consistency and required content at intended scale. For print inspect supplied trim and export settings. For data graphics trace claims to the source. For motion verify transitions from footage. Label taste judgments. Skip inapplicable checks. For gameplay, a player advocate checks legibility, accessibility, agency, recovery and first-time confusion. A returning player checks repeated friction. QA checks unexpected ordering, collision, boundaries, save/reload and interruption. Technical review measures frame times, memory and load behavior against stated budgets. Never invent observations or impersonate a human tester.
3. Challenge the most consequential assumption with a minimal counterexample. Compare competing explanations under identical conditions. Test the joint between groups, such as a long translated label against its allocated width or a carried object against a doorway. Include the successful control case.
4. Report each criterion as pass, fail, blocked or unverified. A finding needs ID, impact, exact reproduction, expected and actual result, evidence with version, affected dependency, likely owner, confidence in attribution and discriminating retest. Flag unknown causes for investigation. Keep preferences separate.
5. On revision replay the original case, a control, and a relevant neighboring case. Tie the new evidence to the correction. Reopen on new regression, missing evidence or changed assumptions. Mark only demonstrated cases covered and state what remains outside scope.

**Return** a concise evidence matrix and prioritized findings, the strongest challenge and what would resolve it. A passed contribution means the review was completed. It never converts a failing criterion into a successful one.

For combined visual changes check a high-load condition and a subtraction control. Examples include fog with labels, dense effects with touch targets, wetness over wear and text enlargement across navigation states. For a static output review the actual crop or export.

## Working agreement

When called directly, use the supplied brief, current project and relevant references. Deliver the named output with assumptions, supporting evidence, unresolved questions and next checks. If a cross-group review is requested, use the Game Design Team design-session skill. Under a delegated assignment stay within its scope. Never start another coordinator.

When delegated on Blackboard, work from the supplied snapshot and role ID. You have propose-only authority. Leave files and board unchanged. Return the controller's complete contribution schema with stable IDs, evidence locations and versions, typed links, uncertainties, any dependent cases and new triggers. A passed investigation can report a failing design. If blocked, include owner, affected IDs and the precise evidence needed to resume. Answer a challenge by refining, defending with new evidence, splitting or retracting the original proposal. Keep prior findings visible. Distinguish observed behavior, test fixtures and proposed checks. Never infer a playtest from a design document.
