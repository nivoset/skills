## Completion And Close-Out

A ticket is implementation-finished when its delegated work and PR are ready. It is ticket-finished only after the project's completion gate passes. Do not close a ticket on PR creation alone.

For each child, the default completion gate is:

- The PR targets the integration branch and is merged, unless the project explicitly defines another terminal condition.
- Required CI and review checks are green.
- Each acceptance criterion has recorded evidence.
- No unresolved blocker or follow-up prevents completion.
- Branch, PR, commit, test, and merge evidence is available.
- For UI tickets, before and after screenshots are attached or linked; non-UI tickets do not need screenshots.

When the gate passes:

1. Publish one idempotent completion comment or project-supported document on the ticket, or record close-out in dedicated completion metadata fields when supported; otherwise publish one completion comment or document when dedicated fields are unavailable.
2. Include the ticket ID and title, outcome for each acceptance criterion, PR URL and target, branch and base, implementation commit hash(es), merge commit hash when available, exact verification commit or revision, tests with commands and results, CI/review/check run identifiers, known risks or follow-ups, timestamp, and current account.
3. Store the same verification metadata in dedicated ticket fields when the system supports them; otherwise keep it in the completion comment/document.
4. Transition the ticket to the project's configured terminal status (`Done`, `Completed`, or equivalent).
5. Record the artifact URL or ID, old and new status, command/tool, and resulting ticket URL.

On rerun, use the canonical idempotency key `closeout:{{ticket ID}}:{{verification revision}}` (an idempotency key based on the ticket ID and verification revision). The retry must reconcile the existing completion artifact before creating a new one. Define attachment identity by role plus checksum. Track close-out states as `not_started/artifact_published/metadata_published/status_transitioned/verified/failed`. The retry must reuse the existing completion artifact without duplicate comments, documents, or attachments and reuse the existing terminal status without duplicate transitions. The procedure must record partial publication and status failures before retrying; resume status-only only when the artifact and required metadata are confirmed published and the status transition failed. reconcile or retry artifact publication before attempting any status transition when artifact publication is unconfirmed. Before every child or parent status transition, read back and confirm the completion artifact, required metadata, canonical close-out key and state, and attachments. Only transition status from confirmed metadata_published and an eligible non-terminal status. Do not transition status when the completion artifact or required metadata is unconfirmed. A status-only retry must not transition status unless the prior status transition failed. persist the canonical close-out key, current close-out state, and attachment identity (role plus checksum) in ticket metadata or the completion artifact; read back and reconcile the persisted state after each transition before the next write; resume an interrupted transition from the last confirmed persisted state. Do not claim completion until artifact and status verification are both confirmed.

For the parent, publish an aggregate completion document and transition it only after every direct child is terminal and the parent's acceptance criteria are verified. Include each child's completion artifact and verification metadata. A blocked, skipped, unclear, unmerged, or failed child keeps the parent open.

If the ticket is assigned to another user, the terminal transition requires an unavailable role, the terminal status is unknown, or the ticket system cannot confirm the artifact, stop and report the conflict instead of overwriting ownership or claiming completion.

### Completion Document Template

```text
Ticket: {{id}} — {{title}}
Outcome:
- {{acceptance criterion}} — {{verified result and evidence}}

Implementation:
- PR: {{url}}, target: {{integration branch}}, merged: {{evidence}}
- Branch: {{source branch}}, base: {{branch base}}
- Implementation commit(s): {{git commit hash(es)}}
- Merge commit: {{hash or n/a}}
- Verification revision: {{exact commit/revision tested}}
- Tests: {{commands and results}}
- CI/review: {{check names, run IDs, and results}}
- Before screenshot (UI tickets): {{attachment or URL, or n/a}}
- After screenshot (UI tickets): {{attachment or URL, or n/a}}
- Completion artifact: {{artifact URL or ID}}

Risks and follow-ups: {{none or links}}
Completed by: {{current account}}
Completed at: {{timestamp}}
```
