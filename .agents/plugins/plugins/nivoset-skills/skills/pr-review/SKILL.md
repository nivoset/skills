---
name: pr-review
description: Use when reviewing a pull request or branch against a target, including bug bashes, a scoped Vette risk review, test quality and duplication checks, validated findings, and criticality-ranked comments.
---

# PR Review

## Purpose

Review the source branch against a target branch with bounded, evidence-first lanes. Every PR review includes a Vette risk pass scoped to the diff, a test-quality and duplication pass, local validation of candidate findings, de-duplication, and criticality ranking. Keep `vette` as a standalone workflow for broader plan, codebase, or feature-area reviews that are not PR-scoped.

## When to Use

- Use when the user asks for a PR review, branch review, GitHub review comments, code suggestions, test suggestions, test-name suggestions, or naming suggestions.
- Use when the user names a source branch, or when the active branch should be reviewed.
- Use when the target branch is named, or when the default target should be inferred as `dev` or `develop`.
- Use when a review is broad enough to benefit from separate focused agents.
- Use when findings must be locally verified before comments are drafted or posted.
- Use when the user asks for a bug bash or test-backed PR review; this is a deeper verification mode within this skill.
- Do not use for implementation work after the review; hand verified repair prompts to a coding workflow instead.

## Core Rules

- Review the source branch against the target branch, not the working tree in isolation.
- Default source branch is the active branch unless the user names another branch.
- Default target branch is `dev` if it exists, otherwise `develop` if it exists. If neither exists, use the repository's default branch or ask when the target is ambiguous.
- Prefer `git merge-base <target> <source>` plus diff/log inspection from the merge base so the review covers only source-branch changes.
- Use multiple subagents for non-trivial reviews. Give each subagent one bounded scope.
- Prefer lane-based subagents for cross-cutting risks; use file-based subagents when files are independent or the PR is large.
- Always run a `vette` risk pass over changed behavior and directly connected paths. Use only the Vette lanes relevant to the diff; do not expand to a whole-repository review unless requested.
- Inspect changed and nearby tests for duplicate behavior coverage, weak assertions, mock dishonesty, misleading names, and missing cases. Treat duplication as a finding only when redundant tests add maintenance cost, conflict, or obscure coverage.
- Validate every reported finding locally with the narrowest decisive evidence available. A finding is validated by a focused test or command, a decisive static proof, or a direct mismatch with a cited requirement or contract. Keep unverified leads separate from findings.
- De-duplicate across lanes by underlying cause. Combine evidence and reviewer attribution for duplicates; keep separate findings when impact or repair differs.
- Assign criticality only after validation, using `Critical`, `High`, `Medium`, or `Low` based on user and business impact. Record confidence separately. Do not label an unverified lead with finding criticality.
- Keep subagents read-only by default. Subagents are writable only in an isolated worktree or when the parent serializes the write.
- Any writable subagent gets exactly one writable path scope and returns an artifact manifest listing every file it created or changed.
- Do not let two active agents share mutable state: databases, ports, caches, browser profiles, fixtures, or write scopes.
- Do not post externally visible GitHub comments unless the user asked you to post them or approves the final drafts.
- Every actionable finding must have local evidence: a passing/failing focused test or reproduced command, decisive static proof from code/contracts, or a documented verification limit. Report exact commands and results.
- Apply the `naming` skill to test names: describe expected user behavior, not implementation details or vague assertions.
- Do not edit production code. By default, use existing tests, commands, and static proof without creating files. In the user's explicitly requested test-backed or bug-bash mode, create a minimal temporary regression test only when it materially improves proof, isolate it, verify it fails for the expected reason, capture the exact test and command, then remove it. Never stage or commit review tests or stash/remove unrelated user changes.

## Workflow

### 1. Intake

1. Identify the source branch: the active branch unless the user names another branch.
2. Identify the target branch: user-provided branch, otherwise `dev`, then `develop`, then the repository default branch if neither exists.
3. Identify PR number if one exists, linked issue, stated requirements, and changed files between merge base and source branch.
4. Capture pre-existing local state with `git status --short`.
5. If the worktree is dirty before checkout, do not stash, reset, or overwrite it. Prefer a new git worktree for the source branch. If a worktree is not possible, ask before changing branches.
6. Fetch and check out the source branch if needed.
7. Compute the merge base and inspect `target...source` diff, changed files, and branch-only commits.
8. Gather the stated requirements from the PR title/body, linked issue or ticket, branch context, local acceptance criteria, schemas, contracts, and product documentation when available. Record conflicting intent as an open question, not a defect.
9. Read changed files and nearby tests, schemas, and contracts.
10. Start a cleanup ledger for any temporary artifact: path, baseline status, owning agent, creation time, and intended cleanup action. Store temporary artifacts under the repository's git-ignored `.tmp/` directory (create it when needed); use another git-ignored temporary directory or a global system temp directory such as `/tmp`; never use a repository path that could appear in Git status or be accidentally committed.
11. Run the smallest baseline check that establishes the branch is reviewable.

### 2. Choose Review Slices

Use lane-based slices unless the branch diff is mostly isolated files. Read [review-lanes.md](references/review-lanes.md) when assigning lanes.

Default lanes:

- Requirements and product behavior
- Security, privacy, permissions, and tenant isolation
- Data integrity, migrations, persistence, and transactions
- Concurrency, idempotency, caching, and resource leaks
- Error handling, validation, and external integrations
- Tests, test names, mock honesty, and coverage gaps
- Frontend state, UX, accessibility, and performance when applicable
- Maintainability and architecture fit
- `vette` risk sweep on every PR, restricted to changed behavior and connected paths
- Test quality and duplication review on changed tests and directly related existing tests

File-based slicing is acceptable when:

- each file has a clear owner or behavior boundary,
- the change is too large for one lane to inspect well,
- or verification can be isolated per file without shared fixtures.

The Vette pass is mandatory and read-only. Use the Vette skill and its applicable review briefs, scoped to the source-vs-target diff and directly connected paths; return only findings relevant to changed behavior. Do not let it expand into a whole-repository review unless requested. Parent Verification below owns validation and temporary tests.

### 3. Dispatch Subagents

Each subagent prompt must include:

- Branch or PR intent and assigned scope only.
- Source branch, target branch, merge base, and changed files relevant to that scope.
- Files, tests, commands, and contracts relevant to that scope.
- Whether the agent is read-only or may create one temporary verification test.
- Isolation constraints: no shared ports, DBs, caches, browser state, or overlapping write scope.
- Output contract: findings only if evidence-backed; include file/line, failure mode, user impact, verification command/result, and suggested fix boundary.
- Return candidate findings separately from validated findings. Include exact changed file/line, impact, evidence, test or static verification, confidence, and the smallest repair boundary.
- Suggested test names only when the finding needs a new or renamed test. If no test is appropriate, state the verification method instead.

Subagents must not post GitHub comments. They return candidate findings to the parent.

### 4. Parent Verification

For each candidate finding:

1. Re-read the relevant code path yourself.
2. Confirm it is in source-vs-target branch scope.
3. Verify locally with the narrowest command or static proof.
4. Use existing focused tests and checks first. In explicit test-backed or bug-bash mode, create a minimal temporary regression test for a high-impact defect when it materially improves proof; verify the failure is for the expected reason and remove the test afterward.
5. Reject findings that are speculative, duplicate, outside scope, or not user-impacting. Keep material but unverified leads separate and do not assign them finding criticality.
6. Merge duplicate findings by root cause while retaining all supporting evidence and reviewer attribution.
7. For each validated finding, assign criticality based on business/user impact: `Critical`, `High`, `Medium`, or `Low`. Record confidence separately; do not lower criticality merely because a high-impact finding has limited confidence—instead label the uncertainty and state what verification is missing.
8. Record exact commands and results.

### 5. Comment Preparation

Use [comment-contract.md](references/comment-contract.md) for review comment formats.

Every actionable comment must include:

- priority: blocker, suggestion, nit, or strong test callout,
- criticality: Critical, High, Medium, or Low, assigned only to a validated finding,
- confidence: confirmed, high confidence, likely, or needs external research,
- concrete user-visible failure or maintenance risk,
- exact code location or changed hunk,
- local verification evidence,
- code suggestion when the smallest safe patch is clear,
- test-name or naming suggestion when coverage or naming is the issue,
- fix boundary: what to change and what not to change.

Prefer one complete comment per root cause. Group related lines instead of comment spam.

Before posting externally visible comments, show the exact final comments and review disposition unless the user explicitly said to post without another approval step. Do not submit approve/request-changes/comment-only reviews until the intended disposition is explicit.

If posting is approved, use the repository's established GitHub workflow or `gh` command after the comments pass the quality gate. Otherwise, return drafts only.

### 6. Cleanup

Before finalizing:

1. Run `git status --short`.
2. Compare against the cleanup ledger and the pre-review `git status --short`.
3. Remove temporary verification files/edits you created, or stash only those paths with a message like `review verification artifacts for PR <number>`.
4. Do not touch pre-existing user changes or paths missing from the cleanup ledger.
5. Re-run `git status --short` and report any remaining local changes.
6. If temporary changes were stashed, report the stash name and why it was kept.

### 7. Final Report

Return:

- review status: request changes, comment only, approve, or needs clarification,
- exact commands run and results,
- findings grouped by criticality, with confidence kept separate,
- test duplication and coverage review notes,
- any material unverified leads, clearly separated from validated findings,
- comments drafted or posted,
- rejected candidate findings and why, if relevant,
- cleanup result, including whether artifacts were removed or stashed.

## References

- [review-lanes.md](references/review-lanes.md): lane checklist and subagent assignment guidance.
- [comment-contract.md](references/comment-contract.md): GitHub review comment templates and suggestion formats.
- [verified-test-comment.md](references/verified-test-comment.md): format for a finding proven with an authorized temporary regression test.
