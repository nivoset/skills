"""Contract tests for ticket-master close-out proof guidance."""

from pathlib import Path
import unittest


SKILL_PATH = Path(__file__).resolve().parents[1] / "SKILL.md"
CLOSE_OUT_PATH = Path(__file__).resolve().parents[1] / "references" / "close-out.md"
CLI_SKILL_PATH = Path(__file__).resolve().parents[2] / "linear-cli" / "SKILL.md"

class CloseOutProofAdapterContractTest(unittest.TestCase):
    def test_completion_document_declares_completion_artifact_proof(self) -> None:
        """The close-out adapter must expose the artifact used to prove completion."""
        skill_text = CLOSE_OUT_PATH.read_text(encoding="utf-8")
        entry_text = SKILL_PATH.read_text(encoding="utf-8")
        for reference in ("references/branching-and-prs.md", "references/delegation-contract.md", "references/close-out.md"):
            self.assertIn(f"`{reference}`", entry_text, f"missing companion reference {reference} in {SKILL_PATH}")
        template_start = skill_text.index("### Completion Document Template")
        fence_start = skill_text.index("```", template_start)
        fence_end = skill_text.index("```", fence_start + 3)
        template = skill_text[fence_start + 3 : fence_end]

        self.assertIn(
            "- Completion artifact: {{artifact URL or ID}}",
            template,
            f"missing close-out proof contract in {CLOSE_OUT_PATH}",
        )

    def test_close_out_retry_reuses_artifact_with_ticket_revision_key_and_records_partial_failures(self) -> None:
        """Retries reuse one close-out artifact and preserve partial publication state."""
        skill_text = CLOSE_OUT_PATH.read_text(encoding="utf-8")

        self.assertIn(
            "idempotency key based on the ticket ID and verification revision",
            skill_text,
            f"missing ticket-plus-verification-revision idempotency contract in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "reuse the existing completion artifact without duplicate comments, documents, or attachments",
            skill_text,
            f"missing duplicate-free artifact reuse contract in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "record partial publication and status failures before retrying",
            skill_text,
            f"missing partial close-out failure recording contract in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "reuse the existing terminal status without duplicate transitions",
            skill_text,
            f"missing duplicate-free terminal status retry contract in {CLOSE_OUT_PATH}",
        )

    def test_close_out_records_supported_metadata_or_one_fallback_and_verifies_attached_evidence(self) -> None:
        """Close-out preserves evidence through supported fields or one visible artifact."""
        skill_text = CLOSE_OUT_PATH.read_text(encoding="utf-8").split("When the gate passes:", 1)[1].split("On rerun,", 1)[0]
        cli_skill_text = CLI_SKILL_PATH.read_text(encoding="utf-8").split("### Comment on an issue", 1)[1].split("### Create a PR from a Linear issue", 1)[0]

        self.assertIn(
            "dedicated completion metadata fields when supported",
            skill_text,
            f"missing supported-field close-out contract in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "one completion comment or document when dedicated fields are unavailable",
            skill_text,
            f"missing fallback close-out contract in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "attach evidence files",
            cli_skill_text,
            f"missing ticket CLI evidence attachment guidance in {CLI_SKILL_PATH}",
        )
        self.assertIn(
            "--attach",
            cli_skill_text,
            f"missing ticket CLI attachment flag guidance in {CLI_SKILL_PATH}",
        )
        self.assertIn(
            "Verify visible writes afterward",
            cli_skill_text,
            f"missing ticket CLI visible-write verification guidance in {CLI_SKILL_PATH}",
        )

    def test_close_out_retry_protocol_has_canonical_identity_states_and_resume_rules(self) -> None:
        """Retries reconcile proof artifacts, track explicit states, and resume safely."""
        skill_text = CLOSE_OUT_PATH.read_text(encoding="utf-8").split("On rerun,", 1)[1].split("For the parent,", 1)[0]

        self.assertIn(
            "closeout:{{ticket ID}}:{{verification revision}}",
            skill_text,
            f"missing canonical close-out idempotency key in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "reconcile the existing completion artifact before creating a new one",
            skill_text,
            f"missing artifact reconciliation-before-create rule in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "attachment identity by role plus checksum",
            skill_text,
            f"missing role-and-checksum attachment identity rule in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "not_started/artifact_published/metadata_published/status_transitioned/verified/failed",
            skill_text,
            f"missing explicit close-out states in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "resume status-only only when the artifact and required metadata are confirmed published and the status transition failed",
            skill_text,
            f"missing safe status-only retry preconditions in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "reconcile or retry artifact publication before attempting any status transition when artifact publication is unconfirmed",
            skill_text,
            f"missing artifact-publication recovery ordering rule in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "Do not claim completion until artifact and status verification are both confirmed",
            skill_text,
            f"missing completion verification gate in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "A status-only retry must not transition status unless the prior status transition failed.",
            skill_text,
            f"missing status-only retry failure condition in {CLOSE_OUT_PATH}",
        )
        self.assertEqual(skill_text.count("status-only"), 2, f"conflicting status-only directive in {CLOSE_OUT_PATH}")
        ordered_clauses = (
            "reconcile the existing completion artifact before creating a new one",
            "reuse the existing terminal status without duplicate transitions",
            "resume status-only only when the artifact and required metadata are confirmed published and the status transition failed",
            "Before every child or parent status transition, read back and confirm the completion artifact, required metadata, canonical close-out key and state, and attachments.",
            "Only transition status from confirmed metadata_published and an eligible non-terminal status.",
            "Do not transition status when the completion artifact or required metadata is unconfirmed.",
        )
        positions = [skill_text.index(clause) for clause in ordered_clauses]
        for earlier, later in zip(positions, positions[1:]):
            self.assertLess(earlier, later, f"retry status clauses out of order in {CLOSE_OUT_PATH}")
    def test_child_and_parent_status_transitions_require_confirmed_close_out_proof(self) -> None:
        """Child and parent status changes require confirmed proof and safe retry gates."""
        skill_text = CLOSE_OUT_PATH.read_text(encoding="utf-8").split("On rerun,", 1)[1].split("For the parent,", 1)[0]

        required_contract = (
            "Before every child or parent status transition, read back and confirm the completion artifact, "
            "required metadata, canonical close-out key and state, and attachments.",
            "Only transition status from confirmed metadata_published and an eligible non-terminal status.",
            "Do not transition status when the completion artifact or required metadata is unconfirmed.",
            "A status-only retry must not transition status unless the prior status transition failed.",
        )
        for contract in required_contract:
            self.assertIn(
                contract,
                skill_text,
                f"missing status-transition proof gate in {CLOSE_OUT_PATH}: {contract}",
            )


    def test_close_out_persists_proof_identity_and_reconciles_each_transition(self) -> None:
        """Close-out retries must persist identity and confirm every state transition."""
        skill_text = CLOSE_OUT_PATH.read_text(encoding="utf-8").split("On rerun,", 1)[1].split("For the parent,", 1)[0]

        self.assertIn(
            "persist the canonical close-out key, current close-out state, and attachment identity (role plus checksum) in ticket metadata or the completion artifact",
            skill_text,
            f"missing durable close-out proof identity contract in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "read back and reconcile the persisted state after each transition before the next write",
            skill_text,
            f"missing read-back reconciliation ordering contract in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "resume an interrupted transition from the last confirmed persisted state",
            skill_text,
            f"missing interrupted-transition resume contract in {CLOSE_OUT_PATH}",
        )

    def test_parent_close_out_waits_for_all_direct_children_and_verified_acceptance_criteria(self) -> None:
        """A parent remains open until every direct child and parent criterion passes."""
        skill_text = SKILL_PATH.read_text(encoding="utf-8").split("## Workflow", 1)[1].split("## Execution Plan", 1)[0]
        close_out_text = CLOSE_OUT_PATH.read_text(encoding="utf-8").split("For the parent,", 1)[1].split("If the ticket is assigned", 1)[0]

        self.assertIn(
            "After every direct child is terminal and the parent acceptance criteria are verified",
            skill_text,
            f"missing parent completion ordering gate in {SKILL_PATH}",
        )
        self.assertIn(
            "A blocked, skipped, unclear, unmerged, or failed child keeps the parent open.",
            close_out_text,
            f"missing parent-open child failure gate in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "transition it only after every direct child is terminal and the parent's acceptance criteria are verified",
            close_out_text,
            f"missing parent acceptance verification gate in {CLOSE_OUT_PATH}",
        )

    def test_conflicting_assignment_stops_before_child_spawn_or_ownership_overwrite(self) -> None:
        """Another user's assignment blocks delegation until explicitly resolved."""
        skill_text = SKILL_PATH.read_text(encoding="utf-8").split("Assignee safeguards:", 1)[1].split("Allowed metadata updates:", 1)[0]

        self.assertIn(
            "If a ticket is assigned to someone else, do not overwrite it silently. Report the conflict and stop before spawning its subagent.",
            skill_text,
            f"missing assignment-conflict stop-before-spawn contract in {SKILL_PATH}",
        )
        self.assertIn(
            "Do not reassign tickets to another user.",
            skill_text,
            f"missing ownership preservation contract in {SKILL_PATH}",
        )

    def test_close_out_conflicts_stop_without_claiming_completion(self) -> None:
        """Unresolved close-out role, status, or artifact proof stops terminal updates."""
        close_out_text = CLOSE_OUT_PATH.read_text(encoding="utf-8").split("If the ticket is assigned", 1)[1].split("### Completion Document Template", 1)[0]

        self.assertIn(
            "the terminal transition requires an unavailable role",
            close_out_text,
            f"missing unavailable-role close-out stop case in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "the terminal status is unknown",
            close_out_text,
            f"missing unknown-terminal-status close-out stop case in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "the ticket system cannot confirm the artifact",
            close_out_text,
            f"missing unconfirmed-artifact close-out stop case in {CLOSE_OUT_PATH}",
        )
        self.assertIn(
            "stop and report the conflict instead of overwriting ownership or claiming completion.",
            close_out_text,
            f"missing conflict stop-and-report behavior in {CLOSE_OUT_PATH}",
        )

    def test_child_completion_gate_requires_merged_green_evidenced_work(self) -> None:
        """Children close only after every documented completion gate passes."""
        close_out_text = CLOSE_OUT_PATH.read_text(encoding="utf-8").split("For each child, the default completion gate is:", 1)[1].split("When the gate passes:", 1)[0]
        for contract in (
            "The PR targets the integration branch and is merged",
            "Required CI and review checks are green.",
            "Each acceptance criterion has recorded evidence.",
            "No unresolved blocker or follow-up prevents completion.",
            "Branch, PR, commit, test, and merge evidence is available.",
            "For UI tickets, before and after screenshots are attached or linked",
        ):
            with self.subTest(contract=contract):
                self.assertIn(contract, close_out_text, f"missing child completion gate in {CLOSE_OUT_PATH}")

    def test_completion_template_contains_required_verification_metadata(self) -> None:
        """The published artifact template carries acceptance and verification evidence."""
        close_out_text = CLOSE_OUT_PATH.read_text(encoding="utf-8")
        start = close_out_text.index("### Completion Document Template")
        fence_start = close_out_text.index("```", start)
        fence_end = close_out_text.index("```", fence_start + 3)
        template = close_out_text[fence_start + 3 : fence_end]
        for field in (
            "Outcome:", "{{acceptance criterion}}", "{{branch base}}",
            "{{git commit hash(es)}}", "{{hash or n/a}}",
            "{{exact commit/revision tested}}", "{{commands and results}}",
            "{{check names, run IDs, and results}}", "{{attachment or URL, or n/a}}",
            "{{artifact URL or ID}}",
        ):
            with self.subTest(field=field):
                self.assertIn(field, template, f"missing completion template field in {CLOSE_OUT_PATH}")

    def test_parent_aggregate_includes_every_child_artifact_and_verification_metadata(self) -> None:
        """Parent aggregate completion retains each child's proof and verification."""
        close_out_text = CLOSE_OUT_PATH.read_text(encoding="utf-8").split("For the parent,", 1)[1].split("If the ticket is assigned", 1)[0]
        self.assertIn(
            "Include each child's completion artifact and verification metadata.",
            close_out_text,
            f"missing child evidence in parent aggregate contract in {CLOSE_OUT_PATH}",
        )

    def test_assignment_timing_updates_only_parent_and_current_child(self) -> None:
        """Parent starts in progress; future children remain untouched until their turn."""
        source = SKILL_PATH.read_text(encoding="utf-8")
        self.assertIn("At the start:", source)
        skill_text = source.split("At the start:", 1)[1].split("Allowed metadata updates:", 1)[0]
        for contract in (
            "Assign the parent ticket to the current ticket-system account.",
            "Set the parent ticket status to the project's equivalent of `In Progress`.",
            "For each child ticket, immediately before spawning its subagent:",
            "Assign that child ticket to the current ticket-system account.",
            "Set that child ticket status to the project's equivalent of `In Progress`.",
            "Do not set future child tickets to `In Progress` before their turn starts.",
        ):
            with self.subTest(contract=contract):
                self.assertIn(contract, skill_text, f"missing assignment timing contract in {SKILL_PATH}")


if __name__ == "__main__":
    unittest.main()
