## Branch And PR Rules

Every child ticket gets exactly one branch and one PR.

Use precise Git terms:

- Source branch: the child ticket branch containing the work.
- Branch base: the branch or commit used to create the source branch.
- PR target: the branch the pull request will merge into.
- Merge base: the computed commit used for diff or review comparisons.

The branch chain is linear:

1. Start the first child branch from the integration branch.
2. Start each later child branch from the previous child branch.
3. Target every PR at the integration branch.

Do not confuse branch base with PR target.

- Branch base changes after each child ticket.
- PR target stays the integration branch for every PR.
- Do not infer PR target from branch base, branch name, or merge-base output.
- Before spawning a subagent or preparing a PR, state the source branch, branch base, PR target, and merge base when available.
- Later PRs are intentionally cumulative until earlier PRs are merged.
- No PR targets the previous child branch.
- The "previous child branch" means the previous implemented source branch in the ordered chain. A skipped blocked or unclear ticket does not become the branch base unless it already has a usable source branch that represents that child ticket's completed work.
- Reuse linked existing source branches and PRs when they are valid for the child ticket; do not create duplicates.

Example with `dev` as the integration branch:

```text
dev
  child-1 branch starts from dev
  child-2 branch starts from child-1
  child-3 branch starts from child-2

PR child-1 -> dev
PR child-2 -> dev
PR child-3 -> dev
```

Expected review shape:

- PR 1 shows child 1.
- PR 2 shows child 1 plus child 2.
- PR 3 shows child 1 plus child 2 plus child 3.
- The final PR shows the full chain.

Valid merge paths:

- Piece-by-piece: merge each PR into the integration branch in child-ticket order.
- Short-circuit: merge a later cumulative PR, then close or supersede earlier PRs already included.

If the repository uses squash merge, downstream PRs may not shrink automatically after an earlier PR merges. After a squash merge, fetch the integration branch and refresh the next branch before continuing review or merge. The refresh must preserve only the current child ticket's intended changes on top of the updated integration branch or confirmed chain state, then verify that the PR diff no longer includes already-merged predecessor work. If the safe refresh path is ambiguous, stop and report the ambiguity instead of rewriting history.

## Branch Naming

For every child ticket, use:

```text
feature/{{lowercase-ticket-id}}-{{slugified-ticket-title}}
```

Example:

```text
DELTA-6144 Add shared revision metadata and lineage fields
feature/delta-6144-add-shared-revision-metadata-and-lineage-fields
```

Branch-name rules:

- Lowercase the ticket ID.
- Slugify the title with lowercase ASCII words separated by hyphens.
- Remove punctuation that is unsafe in branch names.
- Keep the name deterministic; if truncation is needed, preserve the ticket ID and the beginning of the title slug.
- Check local and remote branches before creating a branch.
- If the ticket already links to a valid branch, reuse it.
- If the generated branch name collides with unrelated work, stop and report the collision unless the ticket system clearly links that branch to the same child ticket.
