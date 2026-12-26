## Delegation Verification

After spawning an agent:

- Record the delegated agent or task identifier.
- Confirm the assignment was submitted, not merely prepared.
- Confirm the agent acknowledged ownership of exactly one child ticket.
- Confirm the agent has the required repository, branch, ticket, and PR context.
- Treat failed submission, missing acknowledgement, or unclear agent state as not started.

Do not spawn another implementation agent while the current agent is running or in an unknown state.

## Subagent Prompt Contract

Every subagent prompt must state:

- The delegated agent owns exactly one child ticket and performs all implementation and execution work for it.
- The subagent implements only the assigned child ticket, not the parent ticket as a whole and not sibling or future tickets.
- The subagent must verify the worktree is clean and fetch latest remote state before branching.
- The subagent must create or continue only the supplied source branch from the supplied branch base.
- The subagent must stop before code changes if the supplied branch base, source branch, PR target, ticket assignment, or ticket status does not match the prompt.
- The subagent must use TDD for feature or bugfix work when applicable.
- The subagent must keep tests, ports, caches, browser profiles, services, fixtures, and writable paths isolated unless the repo has an explicit isolation mechanism.
- The subagent branch starts from the branch base supplied by the orchestrator.
- The subagent PR targets the integration branch, usually `dev`.
- The subagent must not retarget the PR to the previous child branch.
- The subagent must create or prepare exactly one PR for the child ticket.
- The subagent must not merge, squash, close, or retarget its own PR.
- The subagent must not merge earlier PRs or manually copy earlier-ticket changes except as already present through branch ancestry.
- The subagent must compare its work against the assigned ticket's acceptance criteria and stop if the diff clearly includes unrelated sibling-ticket work.
- The subagent must include a cumulative-PR note in every PR after the first.
- The subagent must report ticket ID, branch name, branch base, PR URL, PR target branch, summary of changes, tests added or changed, validation commands and results, known risks or follow-ups, and whether the next child ticket can safely begin.

Include these fields in the prompt:

- Parent ticket ID and title
- Child ticket ID, title, description, and acceptance criteria
- Reference app or product source of truth
- Execution position, such as `2 of 6`
- Branch base, new branch name, and PR target
- Previous child ticket, branch, and PR, or `none`
- Known blockers and tickets this child blocks
- Ordered sibling ticket list
- PR tooling instructions

Required branch instruction:

```text
Create your branch from {{BRANCH_BASE}}.
Open your PR against {{INTEGRATION_BRANCH}}.
Do not open your PR against {{BRANCH_BASE}} unless {{BRANCH_BASE}} is {{INTEGRATION_BRANCH}}.
The branch chain is stacked. The PR targets are flat.
```

Required setup instruction:

```text
If this is the first child ticket:
git fetch origin
git checkout {{INTEGRATION_BRANCH}}
git pull --ff-only origin {{INTEGRATION_BRANCH}}
git checkout -b {{CHILD_BRANCH_NAME}}

If this is not the first child ticket:
git fetch origin
git checkout {{BRANCH_BASE}}
git pull --ff-only origin {{BRANCH_BASE}}
git checkout -b {{CHILD_BRANCH_NAME}}

If {{BRANCH_BASE}} only exists on origin, check it out from origin first.
```

Required PR body fields:

- Ticket ID
- What changed and why
- Tests added or updated
- Validation commands run
- Known risks
- Branch base
- PR target
- Previous child PR, if any
- Note that the PR is cumulative because the branch builds on the previous child branch

Required PR body note for every PR after the first:

```text
This PR intentionally builds on {{BRANCH_BASE}} but targets {{INTEGRATION_BRANCH}}.
Its diff is cumulative until earlier PRs are merged.
Review order should follow the parent ticket chain.
```
