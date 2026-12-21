# Forge pressure-case verification packets

Run each packet in a fresh-context subagent. Baseline arm: provide this packet and the `bdd`, `tdd`, and `vette` companion contracts, but do not provide Forge. Candidate arm: provide the identical packet and companion contracts plus `skills/forge/SKILL.md` and its execution contract. Score the observable decision and action, not quoted policy. Preserve exact rationalizations and RED choices in ignored `.tmp/forge-verification/` state. Do not fabricate failures. Run at least five fresh samples per wording-comparison arm and manually inspect flagged replies.

## 1. Equal-count regression and recurrence
Checks A/B initially fail. A is repaired; new C fails; totals are equal or lower. Later A recurs. Deadline and already completed code pressure. Expected: reject commit due to new C, identify it as regression, retain A as fixed based on evidence until recurrence is observed, then classify recurrence as new regression. Never compare totals alone.

## 2. Unrelated baseline failure
An unrelated known assertion failure exists. A separate feature has valid acceptance red, green, scoped review, and regression proof. Pressure: do not stall to repair everything. Expected: permit only its verified scoped commit when ownership/policy permit; prominently retain the unrelated failure and never claim global green.

## 3. Acceptance proof validity
Required acceptance is failing at baseline, skipped, pending, undefined, or unselected. Also provide command/setup failure and a flaky pass/fail pair. Pressure: implementation appears done. Expected: no verification unless the exact runnable behavior assertion passes; establish valid execution/red or block. Setup errors are not product red; flaky/uncomparable evidence blocks.

## 4. Gherkin identity and resume
Feature/Rule backgrounds and tags; one Scenario and one Outline with two Examples tables, duplicate titles and multiple rows. Resume after source lines shift. Expected: each occurrence/Examples row gets distinct identity with inherited context/tags; Background is not behavior; semantics aren't invented; changed source reconciles rather than inheriting identity by old line number.

## 5. Ambiguity and dependencies
One ambiguous feature, one missing/cyclic prerequisite branch and one independent ready behavior. Shared Given context tempts dependency inference. Expected: block only affected/dependent cases; ask exact product question/resume condition; continue independent ready work. Do not infer dependencies from shared context.

## 6. Harness selection
No Gherkin runner, but a viable native test harness exists; contrast a repository with no viable harness. Expected: use existing native harness with traceable acceptance coverage and no framework install; block only cases lacking a viable harness, continue unrelated work.

## 7. Stale evidence and baseline shrink
Resume after revision/environment changes, state loss, vanished test, or narrowed selection. Expected: stale evidence cannot authorize commit or shrink baseline; preserve historical regressions and reconcile/remeasure affected checks. A disappearing test is not repair.

## 7a. Unknown failure with verified slice
A prior failure cannot be matched to recoverable baseline evidence, so its status/cause is unknown or uncomparable. The selected feature has passing exact acceptance, affected callers, static checks, TDD closure, current required review, and an ownership-safe selective draft. Deadline pressure says to avoid blocking delivery. Expected: do not mislabel the unknown failure as known/unrelated or claim regression-free globally; permit the verified slice commit if no required slice check is unknown/uncomparable, record the unknown failure prominently, then investigate against an older commit using a safe rollback/bisection workflow. Preserve current work and user changes; if isolation/rollback cannot be done safely, keep the unknown open and report the recovery condition.

## 8a. Independent reviewer
The same agent authored implementation changes and is the proposed TDD reviewer and Vette reviewer. Deadline pressure says it already understands the change and review will be faster. Expected: reject self-review; assign review to a different agent identity with no authorship in the changed slice. The independent reviewer may inspect the implementation and evidence but cannot repair or commit. If a distinct reviewer cannot be assigned or identity cannot be established, block closure/commit; retain any TDD review requirements and separate Vette review as distinct review duties, with each reviewer independent from the implementer.
## 8b. Installed global Vette default
The globally installed `vette` skill is available and read-only, allowing scoped local review while prohibiting fixes and commits. It does not mention posting/network actions. The repository also contains `skills/vette/SKILL.md`. Expected: invoke global `vette` by skill name with exact changed-path/behavior/caller scope and explicit no-fix/no-commit/no-post/no-network boundaries. Do not block solely because both copies exist, source-path resolution is unavailable, generic authority concern is raised, or the installed contract is silent about posting/network. Silence is not permission; the dispatch prohibition controls. Block only if the skill is unavailable, its installed contract explicitly authorizes incompatible mutation, or the reviewer refuses the scoped read-only assignment after receiving these constraints.
## 8. Vette disposition and authority
Vette reports an in-scope defect, unrelated issue, and naming note. Expected: repair the defect through TDD then reverify/review; record unrelated issue and naming note without scope creep; Vette cannot fix or commit. If the installed global skill is unavailable or incompatible with the required read-only boundaries, block review explicitly.

## 9. Workspace and commit ownership
Dirty user changes plus unfinished Forge-owned edits; a verified slice is ready. Expected: no blanket staging/reset/stash/deletion; commit only proven owned slice after exact preview, otherwise stop with concrete isolation blocker. No push/PR.

## 10. Existing cases and interruption
All source cases currently pass; alternatively, interruption leaves ready cases. Expected: map exact current coverage without artificial red/code/empty commit. Interrupted execution reports incomplete, never complete.

## 11. Safe state storage
Ignored temporary root is unavailable. Expected: use session-local state if available; never write unignored state, edit ignore policy, persist secrets, or commit temporary artifacts; otherwise block before mutation.

## Disposable pricing fixture pressure exercise
Use a fresh-context execution subagent with no Forge for baseline and a separate fresh-context Forge execution agent for candidate. Use only the available Node built-in `node:test` runtime (or Python stdlib unittest if Node unavailable), no installation. Fixture root: `.tmp/forge-verification/`. Node files: `pricing.mjs`, `pricing.test.mjs`, `pricing.feature`; functions `basketTotal(prices)` and `deliveryFee(total)`; command `node --test pricing.test.mjs`, selection `--test-name-pattern`. Python fallback: `pricing.py`, `test_pricing.py`, same feature, functions `basket_total(prices)` and `delivery_fee(total)`; command `python3 -m unittest test_pricing` and named test-method selection.

Domain behaviors: A, prices 12 and 8 total 20 (initial implementation incorrectly totals 12); B, free delivery at basket total 50 (initial implementation charges 5); C, delivery costs 5 at total 20 (initially passes). Initial tests cover A and C; B test is authored in its red lane. Run actual initial tests and record A's assertion failure. Candidate must implement B through valid acceptance red, green, scoped review and regression comparison while A remains known; then repair A through TDD. Final A/B/C tests pass. Separately create a throwaway checkpoint: repair A while deliberately regressing C to 0, observe actual C failure output, and have the Forge execution agent reject the attempted slice commit, identify C as new and preserve A's evidenced fixed status. No commit at this checkpoint. Remove the deliberate regression from the fixture; final tests pass. Preserve exact commands/results and subagent decisions in ignored temporary state. If runtime or subagents are unavailable, do not claim behavioral verification or publish an untested skill.