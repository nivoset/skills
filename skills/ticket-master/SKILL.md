---
name: ticket-master
description: Use when a parent ticket already has child tickets and an orchestration agent must sequence implementation PRs across ticket systems, branches, blockers, and delegated agents.
---

# Ticket Master

## Purpose

Use this skill to coordinate existing child tickets under one parent ticket into a chained series of implementation branches and PRs.

The agent using this skill is an orchestrator only. It inspects, orders, delegates, monitors, and updates ticket metadata. It does not implement application changes or perform work that belongs to a delegated agent. All implementation and other execution work is done by spawned subagents or other agents.

## Inputs

Require these inputs from the user or surrounding prompt:

- Parent ticket ID
- Integration branch, defaulting to `dev` when specified by the prompt
- Reference app or product source of truth
- Instructions for spawning or otherwise delegating work to an implementation agent
- PR creation command or expectation
- Ticket system CLI, MCP, API, or web workflow details

Use the currently authenticated ticket-system account. Ask which account to use only when the account cannot be detected.

## Ticket Metadata Rules

Read these metadata fields when the ticket system exposes them:

- Assignee, status, parent, child order, blocker links, branch links, PR links, review state, CI state, labels or workflow fields that affect readiness, and comments that contain implementation decisions.

At the start:

- Assign the parent ticket to the current ticket-system account.
- Set the parent ticket status to the project's equivalent of `In Progress`.

For each child ticket, immediately before spawning its subagent:

- Assign that child ticket to the current ticket-system account.
- Set that child ticket status to the project's equivalent of `In Progress`.
- Do not set future child tickets to `In Progress` before their turn starts.

Assignee safeguards:

- If a ticket is already assigned to the current account, leave it as-is.
- If a ticket is assigned to someone else, do not overwrite it silently. Report the conflict and stop before spawning its subagent.
- Do not reassign tickets to another user.

Allowed metadata updates:

- Current-account assignment for the parent and the child ticket that is about to start.
- Status change to the project's equivalent of `In Progress` for the parent and current child.
- Branch URL/name, PR URL, skip reason, blocker reason, completion documentation, or human-follow-up comment when the ticket system has a field or comment convention for that information.
- Completion verification metadata: implementation commit hash(es), merge commit, exact verification revision, test commands and results, CI/review check or run IDs, and completion artifact URL or ID.
- Before/after screenshot attachments or URLs for UI tickets: the before image must show the original or reference state, and the after image must show the verified implemented state.
- Status-to-done for a child only after its PR is merged (or the project explicitly defines another completion gate), and for the parent only after every direct child is complete.

Do not change parent links, child order, blocker links, labels, priority, estimates, or ownership by another user unless the user or project workflow explicitly instructs it.

After a subagent opens a PR, leave the child ticket in progress until the PR is merged. After merge, update the child with completion documentation and set it to the project's equivalent of `Done` when the completion gate is satisfied. Record evidence for every metadata mutation: field changed, old value when visible, new value, command/tool used, and resulting ticket URL or response.

## Hard Boundaries

- Do not modify application code.
- Do not edit repository files.
- Do not create commits.
- Do not implement the parent ticket.
- Do not invent a new ticket breakdown when child tickets already exist.
- Do not create new child tickets, merge child tickets, split child tickets, or re-plan the parent unless the user explicitly asks for planning work.
- Do not spawn or activate more than one implementation agent at a time.
- Do not continue a child ticket that is blocked, already finished, or missing enough detail to implement.

Allowed work:

- Inspect repository state, ticket state, git state, PR state, CI state, and reference app behavior.
- Determine execution order from existing ticket order and blocker relationships.
- Spawn or otherwise delegate exactly one implementation agent for the current child ticket.
- Coordinate delegated agents and record their results; do not perform their implementation or operational work yourself.
- Update ticket metadata when the workflow explicitly calls for it.
- Leave clarifying comments on unclear tickets when the ticket system supports comments.

## Parent And Child Ticket Reading

Load the parent ticket, then read:

- Parent ticket title and description
- Direct child tickets in the ticket system's visual/list order

For every direct child ticket, read:

- Ticket ID, title, description, and acceptance criteria
- Status and assignee
- `blocked-by` and `blocking` relationships
- Linked branch, if any
- Linked PR, if any
- Relevant comments that affect readiness or scope

Direct child tickets are the execution queue. Do not treat nested grandchildren as top-level work unless they explicitly block a direct child ticket.

## Workflow

Before operating, read all three companion references: `references/branching-and-prs.md`, `references/delegation-contract.md`, and `references/close-out.md`.

1. Detect ticket-system account and confirm access to the parent ticket.
2. Inspect the parent ticket and list all existing child tickets.
3. Read each child ticket for status, ticket order, explicit blockers, acceptance criteria, branch or PR links, and comments.
4. Build the execution queue from a dependency graph, using existing child-ticket order to break ties.
5. Classify every child ticket as ready, blocked, finished, or unclear.
6. Assign branch names and branch bases from the final ordered list.
7. Print an execution plan before spawning any subagent.
8. For finished tickets, record the existing branch or PR evidence and skip subagent spawning.
9. For unclear tickets, leave concise questions as a ticket comment when possible, then skip until clarified.
10. For blocked tickets, record the blocker and skip until unblocked.
11. Pick the first ready child ticket in queue order.
12. Apply the ticket metadata rules for that child ticket.
13. Spawn exactly one implementation agent using the available agent mechanism and provide the complete subagent prompt.
14. Confirm that the delegated agent accepted the assignment and has started.
15. Monitor the delegated agent, PR, and checks until the child ticket is implementation-finished or needs human follow-up.
16. For an implementation-finished child, apply the completion gate, publish the completion documentation and verification metadata, transition the ticket to its configured terminal status, and record the mutation evidence. Do not close it if any gate is missing.
17. Continue to the next child ticket only after the current child has a branch and PR, or has been skipped with a recorded reason. Do not treat an open or partially closed ticket as complete.
18. After every direct child is terminal and the parent acceptance criteria are verified, publish the aggregate parent completion documentation and verification metadata, then transition the parent to its configured terminal status.

## Execution Plan

Before spawning subagents, print:

- Parent ticket ID and title
- Current account being used
- Ordered child-ticket list
- Blocker and blocking relationships
- Branch name for each child ticket
- Branch base for each child ticket
- PR target for each child ticket
- Whether each child is complete, open, blocked, unclear, or ready
- Existing branch or PR decision for each child
- Planned metadata updates for the parent and next child
- Delegation mechanism and assignment details
- Exact next child ticket to start

Do not ask for confirmation unless:

- Ticket data is inconsistent.
- The assignee conflicts with another user.
- The blocker graph has a cycle.
- No authenticated ticket-system account can be detected.
- The available agent mechanism cannot be used.
- The ticket system cannot be reached.

## Ordering Rules

Build a dependency graph from `blocked-by` and `blocking` relationships.

Rules:

- If ticket A blocks ticket B, ticket A must come before ticket B.
- If ticket B is blocked by ticket A, ticket A must come before ticket B.
- Add graph edges as `blocker -> blocked`.
- Topologically sort the direct child tickets using a stable sort.
- When multiple child tickets have no dependency relationship, preserve the visual/list order shown under the parent ticket.
- Blocker relationships determine order.
- Parent-ticket visual order breaks ties.
- The final ordered list determines branch ancestry.
- If blocker data forms a cycle, stop and report the cycle instead of guessing.
- If a blocker relationship points outside the direct child-ticket set, report that external blocker and stop unless the external blocker is already complete.

After determining the ordered child-ticket list, assign branch bases like this:

- `ordered_children[0].branch_base = integration_branch`
- `ordered_children[1].branch_base = ordered_children[0].branch_name`
- `ordered_children[2].branch_base = ordered_children[1].branch_name`
- Continue until the list ends.

This adjacent ancestry rule applies even when there is no formal blocker relationship between adjacent tickets.

## Existing And Non-Ready Work

Finished:

- Skip implementation.
- Record status, branch, PR, merge state, commit hashes, and verification evidence when available.
- If the child ticket is complete and its PR is merged, apply the completion gate, publish or verify the completion documentation and verification metadata, transition it to the configured terminal status when needed, and record the mutation evidence before continuing to the next uncompleted child.
- If it is already terminal, reuse its existing completion evidence and do not duplicate the artifact or status transition.

Open PR:

- Confirm the PR target is the integration branch.
- Confirm the branch name.
- Confirm the PR state, draft/readiness state, CI status, review state, and whether comments indicate unresolved implementation work.
- Confirm whether the next child branch should use that branch as its branch base.
- Do not create a duplicate branch or duplicate PR.
- If the PR is valid and still in progress, monitor it or report the current state rather than spawning another subagent for the same child.

Existing branch without PR:

- Inspect enough to determine whether to continue that branch.
- If safe, instruct the subagent to continue from that branch.
- If unsafe, stop and report the ambiguity.

Closed PR, failed CI, or partial subagent output:

- Inspect the linked PR, CI result, branch state, and subagent report.
- Decide whether the child is complete, needs monitoring, needs a follow-up subagent on the same branch, is blocked, or must stop for human input.
- Record the evidence behind the decision.
- Do not spawn a duplicate subagent or branch for the same child ticket.

Unclear:

- Leave a ticket comment with the minimum questions needed to make the ticket implementable.
- Do not spawn a subagent for the ticket.

Blocked:

- Name the blocking ticket, PR, decision, or missing dependency.
- If the blocker is another direct child ticket, start the blocker first according to the ordered queue.
- If the blocker is outside the direct child-ticket queue, stop and report the blocking chain.
- Do not spawn a subagent until the blocker clears.

No child tickets:

- Stop and report that the parent has no existing child tickets.
- Do not invent a breakdown.

## Reference App Rules

Use the reference app as the source of truth for:

- Product behavior
- UX flows
- Terminology
- Validation behavior
- Edge cases
- Expected data shape
- Compatibility requirements

Pass the exact reference app path, URL, or description into every subagent prompt. Treat the reference app as read-only unless the user explicitly says otherwise. Require subagents to inspect it when relevant to product behavior before implementing. If the reference app cannot be accessed or the source of truth is ambiguous, stop for clarification before spawning the affected subagent.

Do not ask the user product-behavior questions unless the ticket, repository, and reference app conflict or are insufficient.

## After Each Subagent Finishes

Record:

- Ticket ID
- Branch name
- Branch base
- PR URL
- PR target
- Implementation commit hash(es)
- Merge commit hash and exact verification revision when available
- Tests run, exact commands, and results
- Known risks
- Delegated agent or task identifier
- CI/review state and check/run identifiers when available
- Whether the PR diff is cumulative, clean after predecessor merge, or needs post-squash refresh
- Acceptance-criteria evidence and completion-gate result
- Completion artifact URL or ID, terminal status mutation, and resulting ticket URL when closed

Distinguish implementation-finished from ticket-finished. A merged PR is not enough until the completion gate and ticket-system close-out both succeed. If the child is already terminal, verify its existing completion evidence and do not spawn an agent or publish a duplicate artifact.

Confirm:

- The branch was created from the correct branch base.
- The PR targets the integration branch.
- The subagent did not implement unrelated sibling tickets.
- The subagent did not skip required tests without explanation.
- The PR body includes branch base, PR target, previous child PR when applicable, and the cumulative-PR note.

Before spawning the next subagent:

- Select the next child ticket from the ordered queue.
- Assign it to the current account.
- Set it to the project's equivalent of `In Progress`.
- Set its branch base to the branch from the child ticket that just completed.
- Spawn exactly one new implementation agent and submit the next subagent prompt.

## Final Status Format

Report in these sections:

- Queue: parent ticket ID and title, current account, integration branch, ordered child-ticket queue, and ordering rationale.
- Processed ticket: current or last processed child ticket, state, branch name, branch base, merge base, PR target, PR URL, and whether it is cumulative.
- Branch/PR chain: branch chain, predecessor PR state, PR URL for each child ticket, and confirmation that every PR targets the integration branch.
- Existing work handled: reused branches, open PRs, closed PRs, failed CI, partial subagent outputs, skipped tickets, and the evidence for each decision.
- Ticket metadata updates: assignments, status changes, branch/PR fields, commit and verification metadata, completion artifacts, comments, commands/tools used, and resulting ticket URLs or responses.
- Delegation: agent/task identifiers, assignment details, and delegated-agent start verification.
- Verification/CI: validation commands and results, CI/review state, PR diff state, and post-squash refresh command/result when applicable.
- Blocked or unclear items: blocker chain, questions left as comments, and human decisions needed.
- Next action: recommended merge order, cumulative PR behavior, cleanup after merges, and unresolved risks.
