# Vette reviewer catalog

Use this lookup after defining scope. A listed lane is not automatically selected; dispatch it only for a concrete, assessable question. Read only selected briefs. Engineering briefs are under `../reviews/`; story, visual, and documentation briefs are under `../reviewers/`.

## Engineering risk lanes

| Brief | Trigger | Exclusions / boundary |
|---|---|---|
| [`security-privacy-permissions.md`](../reviews/security-privacy-permissions.md) | Concrete auth, privacy, permission, ownership, or tenant-boundary risk | One named boundary/question; no generalized security sweep |
| [`data-integrity.md`](../reviews/data-integrity.md) | Persistence, consistency, corruption, or data-loss concern | One data transition or invariant |
| [`financial-correctness.md`](../reviews/financial-correctness.md) | Billing, payment, refund, pricing, or money-state concern | One financial outcome; distinguish from concurrency question |
| [`core-flow.md`](../reviews/core-flow.md) | Named user workflow may fail or lose expected outcome | One flow/transition; not all application behavior |
| [`error-handling.md`](../reviews/error-handling.md) | Named failure path may be swallowed, unclear, or unsafe | One failure mode/path |
| [`validation.md`](../reviews/validation.md) | Input or contract validation may be missing or drift | One input/contract boundary |
| [`race-idempotency.md`](../reviews/race-idempotency.md) | Concurrent execution, retries, duplicate delivery, or ordering | One race/replay target; no unrelated billing or security review |
| [`external-integrations.md`](../reviews/external-integrations.md) | Named external service/API integration can fail or drift | One integration contract or failure mode |
| [`test-weakness.md`](../reviews/test-weakness.md) | Tests may pass while a named behavior is broken | Compare assigned tests to their protected behavior; explain false confidence |
| [`frontend-state-ux.md`](../reviews/frontend-state-ux.md) | Named UI state/interaction could mislead or break a user outcome | One surface/transition; no broad UX sweep |
| [`observability.md`](../reviews/observability.md) | A named operation's failure may be difficult to detect/diagnose | One operational signal or failure path |
| [`maintainability-risk.md`](../reviews/maintainability-risk.md) | Concrete coupling/duplication may hide defects or raise incident cost | No style-only findings; name plausible defect/troubleshooting impact |

## Story and supplied-image lanes

| Brief | Trigger | Exclusions / boundary |
|---|---|---|
| [`over-explanation-after-the-beat.md`](../reviewers/over-explanation-after-the-beat.md) | **Mandatory for every in-scope story review** | Story prose only; not docs-only, code-only, or image-only |
| [`absurd-vs-normal.md`](../reviewers/absurd-vs-normal.md) | **Mandatory for C-Vil story reviews** | C-Vil tonal inversion; not general systems/canon consistency |
| [`c-vil-continuity.md`](../reviewers/c-vil-continuity.md) | Supported C-Vil claim needs authoritative shared-canon check | Requires configured `c-vil-world-review` and versioned charter; unavailable means not assessable |
| [`systems-consistency.md`](../reviewers/systems-consistency.md) | Fictional system has relevant limits, costs, prerequisites, or repeated use | Internal application only; do not claim shared canon |
| [`voice-consistency.md`](../reviewers/voice-consistency.md) | Named characters' diction, rhythm, or perception may blur/drift | Character voice, not synthetic pattern or POV generally |
| [`point-of-view.md`](../reviewers/point-of-view.md) | Focalization, narrative access, distance, or knowledge shift is in question | Reader knowledge limited to target beat |
| [`pacing-and-drag.md`](../reviewers/pacing-and-drag.md) | Named scene/passage/visual sequence may stall or lose momentum | Not merely repeated explanation or repeated story function |
| [`visual-consistency.md`](../reviewers/visual-consistency.md) | Usable supplied images need comparison with each other or stated references | Requires usable images and references; no invented visual findings |
| [`invisible-connections.md`](../reviewers/invisible-connections.md) | One callback, clue, relationship beat, motif, or visual link may not read | Legibility of link, not preparation of a consequential turn |
| [`opening-page-hook.md`](../reviewers/opening-page-hook.md) | Opening page's reader interest/direction is explicitly in scope | Opening only; not generic scene review |
| [`mission-and-momentum.md`](../reviewers/mission-and-momentum.md) | One protagonist goal spans several sequences | Goal progression, not local scene pace |
| [`repeated-story-function.md`](../reviewers/repeated-story-function.md) | Multiple scenes may cause the same story change | Named scene comparison; not repeated sentence explanation |
| [`setup-and-payoff.md`](../reviewers/setup-and-payoff.md) | One consequential solution/turn may be unprepared | Preparation of named turn, not callback legibility alone |
| [`consequential-choices.md`](../reviewers/consequential-choices.md) | One important decision needs motivation/consequence review | One decision; not all character agency |
| [`affected-person-agency.md`](../reviewers/affected-person-agency.md) | One affected person's preferences or choices may be missing | One named affected person and decision/impact |
| [`ai-associated-artifacts.md`](../reviewers/ai-associated-artifacts.md) | Observable prose/image patterns feel formulaic/synthetic, or user asks about them | Identifies patterns only; never infers authorship |

## Documentation lanes

| Brief | Trigger | Exclusions / boundary |
|---|---|---|
| [`documentation-clarity.md`](../reviewers/documentation-clarity.md) | A named passage has an ambiguous term or reference | One passage and comprehension obstacle; no correctness/completeness sweep |
| [`documentation-source-accuracy.md`](../reviewers/documentation-source-accuracy.md) | A documented claim can be checked against supplied authoritative source/implementation | One claim and source/version; missing authority is not assessable, not falsehood; do not execute unsafe documented commands |
| [`documentation-task-completeness.md`](../reviewers/documentation-task-completeness.md) | A procedure may omit a prerequisite, step, or success signal | One task, audience, supported environment; no style sweep or speculative platform support |

Documentation lanes are optional, never universal. Story/image lanes apply to documentation only if their literal concern independently fits the supplied material.
