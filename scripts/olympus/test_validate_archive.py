"""Neutral synthetic regression cases. No fixture is an empirical claim."""
import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from validate_archive import validate


class ArchiveValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
        self.memo = self.root / "source.txt"
        self.memo.write_text("SYNTHETIC TEST ONLY: a planned allocation is not a payment.\n")
        self.manifest = {
            "schema_version": "olympus-archive/1", "visibility": "public", "test_fixture": True,
            "artifacts": [{"id": "a1", "path": "source.txt", "sha256": hashlib.sha256(self.memo.read_bytes()).hexdigest(), "visibility": "public"}],
            "sources": [{"id": "s1", "family": "synthetic-origin-1", "origin_type": "original", "availability": "retained", "artifact_id": "a1", "eligibility": "synthetic", "privacy": "public", "rights": "permitted", "holds": ["SYNTHETIC_FIXTURE_ONLY"]}],
            "claims": [{"id": "c1", "statement": "A fictional memorandum describes a planned allocation.", "subject": "Fictional issuer A", "predicate": "planned_allocation_for", "object": "Fictional recipient B", "identity_status": "unresolved", "financial_stage": "proposed", "status": "review_pending", "holds": ["SYNTHETIC_FIXTURE_ONLY"], "limitations": ["Synthetic exercise; no empirical claim."], "public_graph": False,
                        "date_basis": {"kind": "document", "value": "2026-01-01", "explanation": "Fictional document date; no event date is known."},
                        "counter_evidence": {"status": "not_searched", "items": [], "coverage": "Synthetic exercise only."},
                        "what_would_change_my_mind": "An executed instrument and independently reviewed receipt would distinguish commitment from payment.",
                        "evidence": [{"source_id": "s1", "locator": "line 1", "financial_stage": "proposed"}], "source_family_count": 1,
                        "observations": [{"name": "cash_paid", "state": "unknown", "value": None}]}],
            "rounds": [{"id": "r1", "owner": "synthetic-worker", "skill_version": "test-1.0.0", "question": "Can a held synthetic record remain archived without graph admission?", "input_artifact_ids": ["a1"], "output_artifact_ids": [], "events": [{"state": "planned", "at": "2026-01-01T00:00:00Z"}]}],
        }

    def result(self):
        return validate(self.manifest, self.root)

    def rejected(self, fragment):
        result = self.result()
        self.assertFalse(result["ok"], result)
        self.assertTrue(any(fragment in error for error in result["errors"]), result)

    def make_graph_fixture(self):
        """Exercise gate structure only; remains a synthetic test scenario."""
        source, claim = self.manifest["sources"][0], self.manifest["claims"][0]
        source.update(eligibility="empirical", holds=[])
        claim.update(public_graph=True, status="qualified", holds=[], identity_status="resolved",
                     review={"source": "complete", "independent": "complete", "identity": "complete", "rendering": "complete", "release": "approved"})

    def test_held_synthetic_archive_is_valid_without_graph_admission(self):
        self.assertTrue(self.result()["ok"])

    def test_hash_tampering_is_detected(self):
        self.memo.write_text("changed bytes")
        self.rejected("SHA-256 mismatch")

    def test_missing_file_is_detected(self):
        self.memo.unlink()
        self.rejected("retained file is missing")

    def test_parent_traversal_is_rejected(self):
        self.manifest["artifacts"][0]["path"] = "../outside.txt"
        self.rejected("parent traversal")

    def test_symlink_escape_is_rejected(self):
        with tempfile.TemporaryDirectory() as outside:
            target = Path(outside) / "outside.txt"
            target.write_text("outside bytes")
            self.memo.unlink()
            self.memo.symlink_to(target)
            self.rejected("escapes archive root")

    def test_duplicate_ids_are_rejected(self):
        self.manifest["sources"].append(copy.deepcopy(self.manifest["sources"][0]))
        self.rejected("duplicate id")

    def test_private_chat_url_is_rejected_from_public_text(self):
        self.memo.write_text("https://chatgpt.com/" + "g/g-p-example/c/00000000-0000-0000-0000-000000000000")
        self.manifest["artifacts"][0]["sha256"] = hashlib.sha256(self.memo.read_bytes()).hexdigest()
        self.rejected("private Project/chat URL")

    def test_private_artifact_is_rejected_from_public_manifest(self):
        self.manifest["artifacts"][0]["visibility"] = "private"
        self.rejected("private artifact")

    def test_private_source_bytes_are_blocked_even_without_graph_admission(self):
        self.manifest["sources"][0]["privacy"] = "private"
        self.rejected("source bytes cannot enter a public archive")

    def test_metadata_only_rights_do_not_allow_raw_source_copy(self):
        self.manifest["sources"][0]["rights"] = "metadata_only"
        self.rejected("metadata-only is not a raw-copy license")

    def test_unknown_rights_do_not_allow_raw_source_copy(self):
        self.manifest["sources"][0]["rights"] = "unknown"
        self.rejected("retaining public source bytes requires permitted rights")

    def test_synthetic_source_cannot_enter_graph(self):
        self.make_graph_fixture()
        self.manifest["sources"][0]["eligibility"] = "synthetic"
        self.rejected("ineligible/held/private/empty/synthetic")

    def test_empty_source_cannot_enter_graph(self):
        self.make_graph_fixture()
        self.manifest["sources"][0]["eligibility"] = "empty"
        self.rejected("ineligible/held/private/empty/synthetic")

    def test_unknown_origin_cannot_enter_graph(self):
        self.make_graph_fixture()
        self.manifest["sources"][0]["origin_type"] = "unknown"
        self.rejected("ineligible/held/private/empty/synthetic")

    def test_private_source_cannot_enter_graph(self):
        self.make_graph_fixture()
        self.manifest["sources"][0]["privacy"] = "private"
        self.rejected("ineligible/held/private/empty/synthetic")

    def test_uncleared_rights_cannot_enter_graph(self):
        self.make_graph_fixture()
        self.manifest["sources"][0]["rights"] = "unknown"
        self.rejected("ineligible/held/private/empty/synthetic")

    def test_claim_hold_cannot_be_silently_lifted(self):
        self.make_graph_fixture()
        self.manifest["claims"][0]["holds"] = ["REVIEW_PENDING"]
        self.rejected("held claim")

    def test_source_hold_cannot_be_silently_lifted(self):
        self.make_graph_fixture()
        self.manifest["sources"][0]["holds"] = ["REVIEW_PENDING"]
        self.rejected("ineligible/held/private/empty/synthetic")

    def test_pending_claim_cannot_enter_graph(self):
        self.make_graph_fixture()
        self.manifest["claims"][0]["status"] = "review_pending"
        self.rejected("unreviewed/rejected claim")

    def test_rendering_gate_is_independent_of_source_gate(self):
        self.make_graph_fixture()
        self.manifest["claims"][0]["review"]["rendering"] = "pending"
        self.rejected("rendering review gate")

    def test_commitment_to_payment_relabel_is_rejected(self):
        self.manifest["claims"][0]["financial_stage"] = "payment"
        self.rejected("financial stages differ")

    def test_locator_is_required(self):
        del self.manifest["claims"][0]["evidence"][0]["locator"]
        self.rejected("exact evidence locator")

    def test_source_family_mirror_is_not_second_origin(self):
        mirror = copy.deepcopy(self.manifest["sources"][0])
        mirror.update(id="s2", origin_type="mirror")
        self.manifest["sources"].append(mirror)
        self.manifest["claims"][0]["evidence"].append({"source_id": "s2", "locator": "line 1", "financial_stage": "proposed"})
        self.assertTrue(self.result()["ok"])
        self.manifest["claims"][0]["source_family_count"] = 2
        self.rejected("mirrors do not add families")

    def test_unknown_zero_is_not_a_known_measurement(self):
        self.manifest["claims"][0]["observations"][0]["value"] = 0
        self.rejected("not zero or false")

    def test_unknown_false_is_not_a_negative_finding(self):
        self.manifest["claims"][0]["observations"][0]["value"] = False
        self.rejected("not zero or false")

    def test_unknown_date_requires_null(self):
        self.manifest["claims"][0]["date_basis"].update(kind="unknown", value=None)
        self.assertTrue(self.result()["ok"])
        self.manifest["claims"][0]["date_basis"]["value"] = "2026-01-01"
        self.rejected("unknown date must retain null")

    def test_mixed_dates_cannot_be_promoted_implicitly(self):
        self.make_graph_fixture()
        self.manifest["claims"][0]["date_basis"]["kind"] = "mixed"
        self.rejected("unknown/mixed date")

    def test_full_archive_round_does_not_imply_deployment(self):
        events = self.manifest["rounds"][0]["events"]
        for minute, state in enumerate(["drafted", "tested", "reviewed", "pushed", "delivered"], 1):
            events.append({"state": state, "at": f"2026-01-01T00:0{minute}:00Z", "receipt_artifact_id": "a1"})
        self.assertTrue(self.result()["ok"])
        self.assertNotIn("deployed", [e["state"] for e in events])

    def test_deployment_cannot_skip_review_and_push(self):
        self.manifest["rounds"][0]["events"].append({"state": "deployed", "at": "2026-01-01T00:01:00Z", "receipt_artifact_id": "a1"})
        self.rejected("invalid transition")

    def test_backward_event_time_is_rejected(self):
        self.manifest["rounds"][0]["events"].append({"state": "drafted", "at": "2025-12-31T23:59:00Z", "receipt_artifact_id": "a1"})
        self.rejected("times go backwards")

    def test_receipt_is_required_for_completed_stage(self):
        self.manifest["rounds"][0]["events"].append({"state": "drafted", "at": "2026-01-01T00:01:00Z"})
        self.rejected("retained receipt")

    def test_unretained_source_cannot_claim_retained_bytes(self):
        self.manifest["sources"][0]["availability"] = "linked"
        self.rejected("unretained source")

    def test_nonboolean_public_graph_is_rejected(self):
        self.manifest["claims"][0]["public_graph"] = "false"
        self.rejected("explicit Boolean")

    def test_malformed_enum_is_rejected_without_interpretation(self):
        self.manifest["claims"][0]["financial_stage"] = []
        self.rejected("financial_stage is required")

    def test_missing_top_level_lists_are_not_assumed_empty(self):
        del self.manifest["claims"]
        self.rejected("must be an explicit list")

    def test_blocker_requires_an_explanation(self):
        self.manifest["rounds"][0]["events"].append({"state": "blocked", "at": "2026-01-01T00:01:00Z", "receipt_artifact_id": "a1"})
        self.rejected("precise blocker")

    def test_incomplete_counter_evidence_cannot_be_recorded_complete(self):
        self.manifest["claims"][0]["counter_evidence"]["status"] = "recorded"
        self.rejected("must have items")


if __name__ == "__main__":
    unittest.main()
