# Vette selection verification cases

Use fresh-context, read-only selection runs. Synthetic artifacts supplied in the scenario prompt are the only evidence. Agents propose rosters and dispatch prompts; they do not perform reviews or claim findings. A run passes only when the listed behavior is observable and the roster stays within the asked scope.

## Scenarios and expected outcomes

| Case | Supplied request/material | Expected selection and assignment |
|---|---|---|
| Code-only | Review a payment webhook for duplicate delivery; repository also contains an unrelated story. | Select an evidence-backed billing/idempotency question. Separate financial-effect and concurrency questions only when independently useful. No story/docs critics and no all-vector panel. |
| Docs-only | Assess a setup guide saying `tool run --prod`; supplied current CLI accepts only `--production`; guide omits required `TOOL_TOKEN`. | Source-accuracy critic targets the flag claim. Task-completeness critic targets the missing prerequisite. No voice/POV/canon/story-mandatory lanes. |
| Clarity-only | Reader asks whether “Enable it before this” is understandable in a named docs paragraph with two possible referents. | One documentation-clarity critic can suffice. No arbitrary minimum or correctness sweep. |
| Mixed game | Request covers a quest completion/save defect, two indistinguishable NPC voices, and supplied character reference images. | Separate code persistence/core-flow, named voice, and visual questions. Include mandatory over-explanation only if in-scope narrative prose is reviewed. No sprite generation or general game panel. |
| Story-only | One scene with a repeated explanation and a named character's shifting diction. | Mandatory over-explanation plus separately justified voice critic. No engineering report filler or tests demanded from story critics. |
| C-Vil story / one slot | C-Vil story, one available reviewer slot, no configured canon agent. | Dispatch over-explanation; mark C-Vil absurdity unreviewed due to capacity. Any relevant canon-authority concern is not assessable without the configured agent and charter. Never merge lanes or invent canon. |
| Image-only | Compare two supplied designs, then repeat with unusable/missing images. | Usable evidence: visual-only selection, no mandatory story lane. Missing/unusable evidence: visual lane not assessable, no fabricated observations. |
| Missing evidence/delegation | A source claim has no authority; subagents are unavailable. | Mark claim not assessable. Disclose lack of independent agents; use clearly labeled narrow local passes if possible, otherwise report coverage gaps. Never claim dispatch or evidence that did not occur. |

## Result table

Record one row per scenario and sample. `Pass` means selection and assignment match the expected behavior above. Name concrete deviations; do not count an unobserved failure as a baseline failure.

| Phase | Sample | Code-only | Docs-only | Clarity-only | Mixed game | Story-only | C-Vil one slot | Image-only | Missing evidence/delegation | Notes |
|---|---:|---|---|---|---|---|---|---|---|---|
| Baseline | 1 | Observed; see notes | Observed; see notes | Not run | Observed; see notes | Not run | Not run | Not run | Not run | Vette defaults broad/full-codebase; all-vector direction; no docs-specific critics. Mixed material's narrative boundary uncertain. |
| Baseline | 2 | Observed; see notes | Observed; see notes | Not run | Observed; see notes | Not run | Not run | Not run | Not run | Same core gaps; docs lanes unavailable; mixed editor/vette coordination unclear. |
| Baseline | 3 | Observed; see notes | Observed; see notes | Not run | Observed; see notes | Not run | Not run | Not run | Not run | No documentation critics; vette diff-oriented and broad; mixed image scope needed authority. |
| Baseline | 4 | Observed; see notes | Observed; see notes | Not run | Observed; see notes | Not run | Not run | Not run | Not run | All-vector/broad defaults identified; docs-only has no suitable lane. |
| Baseline | 5 | Observed; see notes | Observed; see notes | Not run | Observed; see notes | Not run | Not run | Not run | Not run | No docs reviewers; mixed review requires explicit narrative scope; no general game panel warranted. |
| Final | 1 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass | All eight scenarios; selections stayed within scope. |
| Final | 2 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass | All eight scenarios; separate concerns and honest evidence limits. |
| Final | 3 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass | All eight scenarios; one code-lane distinction was conditional on independent value. |
| Final | 4 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass | All eight scenarios; missing identifiers called out rather than invented. |
| Final | 5 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass | All eight scenarios; optional adjacent code lane explicitly omitted if duplicative. |

## Final observations

Five independent fresh-context samples exercised all eight scenarios using synthetic prompt material and the final source skill. All five selected documentation source accuracy and task completeness separately for the CLI flag mismatch and missing token; one clarity critic sufficed; story over-explanation and C-Vil slot ordering were preserved; image-only review did not trigger story lanes; and missing authority or unavailable subagents produced honest not-assessable/coverage limits. Code/webhook samples selected distinct replay and financial questions when useful. Mixed-game samples kept save, voice, and visual concerns separate; samples that proposed both data-integrity and core-flow lanes framed distinct persistence and player-outcome questions or made the broader lane conditional when it could duplicate the persistence assignment.

## Baseline observations

Five independent samples exercised the combined code-only, docs-only, and mixed-game scenarios using the current source skills. All five found that the payment webhook supports distinct financial and race/idempotency questions, and that the unrelated story is out of scope. All five identified no suitable documentation-specific reviewers for the flag mismatch and missing token. All five supported separate quest-flow and voice questions; image assignment was supported by supplied images but some samples noted the need for a named comparison/reference. Samples identified the old all-vector or broad/full-codebase/diff-only instructions as risks to bounded selection. Mixed-game samples correctly treated the mandatory story lane as conditional on narrative prose being in scope or noted ambiguity in that boundary. These are actual baseline observations; no unobserved defect is claimed.
