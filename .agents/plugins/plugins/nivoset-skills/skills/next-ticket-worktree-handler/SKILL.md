---
name: next-ticket-worktree-handler
description: Use when asked to find the next eligible issue or ticket and start its delivery through an isolated worktree and handler workflow.
---

# Next Ticket → Worktree → Handler

Use this skill to select one verified ticket and deliver it through the handler workflow. When OMP and its commands are available, use `/goal` in the current session to run `/worktree` followed by `/handler`; otherwise keep the goal and handoff in the current assistant session and use repository-native worktree procedures. Use cmux for local workspace visibility when available and authorized, not as a prerequisite. Ticket selection must be evidence-based; speed does not make an ambiguous candidate eligible.

## Workflow

**Default source:** When the user does not specify a ticket source or queue, use the [OAI Support Actionable Tickets Linear view](https://linear.app/g2i-ai/view/oai-support-actionable-tickets-60a6c46dba76). A user-specified source or queue takes precedence. Treat the view’s current membership, filters, and displayed ordering as the discovery and ordering rule; do not add priority, age, status, or team criteria. If the view’s membership, filters, or ordering cannot be accessed or interpreted, ask for the missing rule rather than guessing.

1. **Resolve selection rules.** Use a supplied ticket source or explicit queue rule when present; otherwise use the Default source above. Read repository instructions and the applicable ticket-discovery skill. Identify the authoritative tracker, queue/filter, eligibility conditions, and ordering rule. Do not invent priority, age, status, or team criteria. If the applicable source or rule remains unknown, ask for that missing choice before claiming a ticket is “next.”
2. **Research and discover.** The current assistant session remains coordinator; use the existing OMP session when present, and do not start a separate orchestration runtime. If read-only subagents are available, delegate ticket, repository, worktree, and PR research to one `scout` subagent with the authoritative source and exact selection rules, relevant repository instructions and ticket-discovery skill, a five-minute report-back deadline, and a strict report format. The scout must not create or switch worktrees, edit files, mutate tickets or PRs, comment, or start a goal. If subagents are unavailable, perform the same research in the current session; lack of OMP or subagent support is not a blocker.
   When delegating, require the subagent to return a structured report to the coordinator containing:
   - the authoritative source/view URL, filters and eligibility, displayed ordering, retrieval time and source update time if available, and ranked current candidates with evidence;
   - the proposed next candidate’s canonical ID, URL, title, current status and assignee, description and acceptance criteria verbatim or as a canonical link;
   - repository identity and verified branch/worktree/active PR associations (PR URL, state, and head SHA), or explicit `none found`/`unknown`;
   - evidence links, the exact ordering reason, conflicts, uncertainties, and blockers.
   Review any returned report and independently verify candidate identity, eligibility, and repository associations against authoritative tracker and repository sources before proceeding; a subagent report is research input, not proof. Use existing authorized integrations. Missing tracker/repository access remains a blocker; missing OMP or subagent capability does not. Do not widen permissions.

3. **Verify exactly one candidate.** After research, independently confirm the ticket ID, canonical URL, title, current status, assignee if relevant, eligibility evidence, acceptance criteria, and existing branch/worktree/PR associations directly from tracker and repository sources. A title, stale status, workspace name, or agent-generated summary alone is not proof. If candidates tie, conflict, or lack required information, stop and ask; do not start a worktree or goal for a guess.
   Treat tracker status and eligibility as current only when supported by the authoritative tracker view or source named by the discovery instructions. When sources conflict, re-query the authoritative source and inspect its update time/history if available; unresolved conflict means stop and report the competing evidence.
   Verify worktree ownership from repository identity, branch, registered worktree state, and ticket/PR association—not from a directory or workspace title. Reuse only a verified ticket-owned worktree with no ownership conflict. If a verified ticket-owned branch is checked out elsewhere, route work there; if an unrelated or unknown worktree would overlap, stop. If `/worktree` is available, use its safe creation rules; otherwise follow repository-native worktree procedures without assuming cmux. Never select a branch from a PR title alone.
4. **Vette preflight and handoff.** Before worktree setup, apply the **vette** skill as a read-only preflight when available; otherwise review eligibility evidence, acceptance criteria, and ticket-to-branch/worktree/PR associations directly. Address or report material risks. Vette is risk review, not approval to override ambiguous requirements or ownership.
   If the environment provides `/goal`, start it in the current OMP session with canonical ticket fields and completion target `ready-for-human`. Otherwise, keep the same goal active in the current session and record phase, blocker, and next action in the handoff. If `/worktree` and `/handler` skills are available, follow them; otherwise use repository-native safe worktree procedures and continue the handler gates directly. Use cmux workspaces, surfaces, and status only when cmux is available and authorized; otherwise keep state in the handoff and local scratch files. Include the evidence source and exact reason it is next, any subagent report references, and branch/worktree/PR facts or `none found`. Preserve acceptance criteria verbatim and do not fill gaps by inference. Continue through all delivery gates and PR readiness; do not stop at branch setup, implementation, push, or CI submission.
5. **Keep the goal resumable.** Record the selection evidence, validated research evidence, and goal/session reference (or current-session handoff reference) in the ticket handoff. If the goal blocks on ambiguity, external input, required proof, or CI, leave it active and report the exact awaited input/state.

## Goal handoff shape

Use this as the `/goal` prompt when that command exists; otherwise use it as the current-session handoff record.

```text
Deliver <TICKET-ID> through the handler workflow to ready-for-human.
Verified next-ticket evidence: <authoritative queue/source, applicable selection rule, ordering position, and current status>
Discovery research: <subagent report reference or inline research notes and validated evidence links>
Canonical ticket data:
- ID and URL: <...>
- Title: <...>
- Status and assignee: <...>
- Description/acceptance criteria: <verbatim or canonical tracker link>
- Existing branch/worktree: <verified association or none found>
- Active PR: <URL/state/head SHA or none found>
Use /worktree and /handler when available; otherwise follow their safe procedures directly for branch/worktree setup and all delivery gates. Preserve unrelated work. Stop if ticket identity, eligibility, or repository associations conflict or remain ambiguous. Keep this goal active through exact-SHA checks, accessible scenario proof, review resolution, and PR-ready notification. Never approve or merge.
```

The handoff is a contract, not permission to assume unknown values. If a field is unavailable, state `unknown` and have the goal resolve it before acting.

## Common mistakes

| Temptation | Required response |
|---|---|
| “The manager said immediately; pick the closest-looking ticket.” | Verify the authoritative queue and eligibility first. |
| “The stale status is probably a sync delay.” | Reconcile against the current tracker state; stop if unresolved. |
| “Acceptance detail can be figured out during implementation.” | Do not invent scope; ask when required criteria are missing. |
| “The existing worktree is probably for this ticket.” | Verify ticket, repository, branch, and ownership associations before reuse. |
| “The title and ID are enough; the handler can fetch the rest.” | Pass canonical ticket details and selection evidence into `/goal`. |
| “The agent can infer the correct branch or PR from a title.” | Provide verified associations or explicitly say none were found. |
| “A worktree is reversible, so start while checking.” | Resolve ambiguity before creating or switching worktrees. |
