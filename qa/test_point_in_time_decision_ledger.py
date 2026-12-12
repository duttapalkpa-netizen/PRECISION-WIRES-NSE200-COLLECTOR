import unittest
from qa.point_in_time_decision_ledger import validate_decision_ledger

SHA = "a" * 64
CUTOFF = "2026-12-10"

def decision(**overrides):
    row = {
        "cutoff_session": CUTOFF, "symbol": "ABC", "isin": "INE000A01000",
        "security_master_snapshot_sha256": SHA, "raw_dataset_sha256": SHA,
        "source_manifest_sha256": SHA, "source_vintage": "2026-12-10T04:45:00Z",
        "decision_asof_utc": "2026-12-10T05:00:00Z",
        "feature_max_source_timestamp_utc": "2026-12-10T04:45:00Z",
        "code_sha": SHA, "config_sha": SHA, "selector_id": "RESEARCH_SHADOW",
        "selector_version": "1", "identity_status": "PASS",
        "data_provenance_status": "PASS", "universe_status": "PASS",
        "eligibility_status": "PASS", "eligibility_reason_code": "ELIGIBLE",
        "selection_status": "SELECTED", "rank": 1, "score": 92.5,
        "selection_reason_code": "TOP_RANK",
    }
    row.update(overrides)
    return row

def filt(**overrides):
    row = {
        "cutoff_session": CUTOFF, "symbol": "ABC", "filter_id": "HISTORY_DEPTH",
        "filter_status": "PASS", "observed_value": 25, "threshold": 20,
        "operator": ">=", "reason_code": "THRESHOLD_MET",
        "evidence_source_id": "panel-row-1",
        "source_timestamp_utc": "2026-12-10T04:45:00Z",
        "source_vintage": "2026-12-10", "source_sha256": SHA,
    }
    row.update(overrides)
    return row

class DecisionLedgerTests(unittest.TestCase):
    def test_complete_selected_row_passes(self):
        r = validate_decision_ledger([decision()], [filt()],
            {CUTOFF: ["ABC"]}, ["HISTORY_DEPTH"])
        self.assertEqual(r["status"], "PASS")

    def test_missing_universe_symbol_fails(self):
        r = validate_decision_ledger([decision()], [filt()],
            {CUTOFF: ["ABC", "XYZ"]}, ["HISTORY_DEPTH"])
        self.assertTrue(any("missing_universe_symbol" in x for x in r["issues"]))

    def test_missing_filter_evidence_fails(self):
        r = validate_decision_ledger([decision()], [],
            {CUTOFF: ["ABC"]}, ["HISTORY_DEPTH"])
        self.assertTrue(any("missing_filter_evidence" in x for x in r["issues"]))

    def test_duplicate_decision_key_fails(self):
        r = validate_decision_ledger([decision(), decision()], [filt()],
            {CUTOFF: ["ABC"]}, ["HISTORY_DEPTH"])
        self.assertTrue(any("duplicate_key" in x for x in r["issues"]))

    def test_unknown_hard_gate_blocks_selection(self):
        r = validate_decision_ledger([decision()], [filt(filter_status="UNKNOWN",
            reason_code="SOURCE_TIMESTAMP_MISSING", evidence_source_id="")],
            {CUTOFF: ["ABC"]}, ["HISTORY_DEPTH"])
        self.assertTrue(any("selected_despite_unresolved_hard_filter" in x for x in r["issues"]))

    def test_unknown_is_not_silently_converted_to_fail(self):
        r = validate_decision_ledger([decision(identity_status="UNKNOWN",
            data_provenance_status="UNKNOWN", selection_status="BLOCKED_UNKNOWN",
            rank=None, score=None)], [filt(filter_status="UNKNOWN",
            reason_code="RAW_EVIDENCE_MISSING", evidence_source_id="")],
            {CUTOFF: ["ABC"]}, ["HISTORY_DEPTH"])
        self.assertTrue(any("unknown_hard_filter_not_blocked" in x for x in r["issues"]) is False)

    def test_feature_timestamp_after_decision_fails(self):
        r = validate_decision_ledger([decision(
            feature_max_source_timestamp_utc="2026-12-10T05:30:00Z")],
            [filt()], {CUTOFF: ["ABC"]}, ["HISTORY_DEPTH"])
        self.assertTrue(any("feature_timestamp_after_decision_asof" in x for x in r["issues"]))


    def test_timestamp_must_be_utc(self):
        r = validate_decision_ledger([decision(
            decision_asof_utc="2026-12-10T10:30:00+05:30")],
            [filt()], {CUTOFF: ["ABC"]}, ["HISTORY_DEPTH"])
        self.assertTrue(any("invalid_or_timezone_missing_decision_timestamp" in x for x in r["issues"]))

    def test_not_applicable_hard_filter_blocks_selection(self):
        r = validate_decision_ledger([decision()],
            [filt(filter_status="NOT_APPLICABLE", reason_code="NOT_IN_SCOPE",
                  evidence_source_id="")],
            {CUTOFF: ["ABC"]}, ["HISTORY_DEPTH"])
        self.assertTrue(any("selected_despite_unresolved_hard_filter" in x for x in r["issues"]))

if __name__ == "__main__":
    unittest.main()


class AuditEnvelopeTests(unittest.TestCase):
    def test_missing_membership_evidence_blocks_zero_row_audit(self):
        from qa.point_in_time_decision_ledger import validate_audit_envelope
        r = validate_audit_envelope([], None, "UNKNOWN", None)
        self.assertEqual(r["status"], "BLOCKED_UNKNOWN")
        self.assertIn("zero_decision_rows_evidence_gap", r["issues"])
        self.assertFalse(r["production_eligible"])

    def test_empty_expected_universe_never_passes(self):
        from qa.point_in_time_decision_ledger import validate_audit_envelope
        r = validate_audit_envelope([], {CUTOFF: []}, "PASS", SHA)
        self.assertEqual(r["status"], "BLOCKED_UNKNOWN")
        self.assertIn("expected_universe_missing_or_empty", r["issues"])

    def test_nonempty_universe_with_zero_rows_is_blocked(self):
        from qa.point_in_time_decision_ledger import validate_audit_envelope
        r = validate_audit_envelope([], {CUTOFF: ["ABC"]}, "PASS", SHA)
        self.assertEqual(r["status"], "BLOCKED_UNKNOWN")
        self.assertIn("zero_decision_rows_evidence_gap", r["issues"])

    def test_complete_fixture_envelope_matches_expected_universe(self):
        from qa.point_in_time_decision_ledger import validate_audit_envelope
        r = validate_audit_envelope([decision()], {CUTOFF: ["ABC"]}, "PASS", SHA)
        self.assertEqual(r["status"], "PASS")
        self.assertFalse(r["production_eligible"])

    def test_unexpected_or_missing_symbol_fails_envelope(self):
        from qa.point_in_time_decision_ledger import validate_audit_envelope
        r = validate_audit_envelope([decision()], {CUTOFF: ["XYZ"]}, "PASS", SHA)
        self.assertEqual(r["status"], "FAIL")
        self.assertTrue(any("decision_universe_mismatch" in x for x in r["issues"]))



class IntegratedAuditEnvelopeTests(unittest.TestCase):
    def test_zero_rows_are_blocked_before_row_validator(self):
        from qa.point_in_time_decision_ledger import validate_point_in_time_audit
        r = validate_point_in_time_audit([], [], {CUTOFF: ["ABC"]},
            ["HISTORY_DEPTH"], "PASS", SHA)
        self.assertEqual(r["status"], "BLOCKED_UNKNOWN")
        self.assertIn("zero_decision_rows_evidence_gap", r["issues"])
        self.assertFalse(r["production_eligible"])

    def test_missing_membership_evidence_is_blocked(self):
        from qa.point_in_time_decision_ledger import validate_point_in_time_audit
        r = validate_point_in_time_audit([], [], None, ["HISTORY_DEPTH"],
            "UNKNOWN", None)
        self.assertEqual(r["status"], "BLOCKED_UNKNOWN")
        self.assertFalse(r["production_eligible"])

    def test_complete_fixture_calls_row_validator_and_passes(self):
        from qa.point_in_time_decision_ledger import validate_point_in_time_audit
        r = validate_point_in_time_audit([decision()], [filt()],
            {CUTOFF: ["ABC"]}, ["HISTORY_DEPTH"], "PASS", SHA)
        self.assertEqual(r["status"], "PASS")
        self.assertFalse(r["production_eligible"])

