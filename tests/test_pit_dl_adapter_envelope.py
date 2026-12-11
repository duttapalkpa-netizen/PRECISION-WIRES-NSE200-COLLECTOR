import unittest

from qa.point_in_time_decision_ledger import validate_audit_envelope
from qa.pit_dl_core672_adapter import adapt_legacy_filter_rows, validate_core672_composite_slots

SHA = "a" * 64
CUTOFF = "2026-11-20"


def decision():
    return {
        "cutoff_session": CUTOFF, "symbol": "ABC", "isin": "INE000A01000",
        "security_master_snapshot_sha256": SHA, "raw_dataset_sha256": SHA,
        "source_manifest_sha256": SHA, "source_vintage": "2026-11-20",
        "decision_asof_utc": "2026-11-20T10:00:00Z",
        "feature_max_source_timestamp_utc": "2026-11-20T09:59:00Z",
        "code_sha": SHA, "config_sha": SHA, "selector_id": "research-only",
        "selector_version": "test-1", "identity_status": "PASS",
        "data_provenance_status": "PASS", "universe_status": "PASS",
        "eligibility_status": "PASS", "eligibility_reason_code": "EVIDENCE_VERIFIED",
        "selection_status": "NOT_SELECTED", "rank": None, "score": None,
        "selection_reason_code": "NOT_IN_TOP_N",
    }


def filter_row():
    return {
        "cutoff_session": CUTOFF, "symbol": "ABC", "filter_id": "S01:F01",
        "filter_status": "PASS", "observed_value": 1, "threshold": 1,
        "operator": ">=", "reason_code": "EVIDENCE_VERIFIED",
        "evidence_source_id": "official-test-source",
        "source_timestamp_utc": "2026-11-20T09:58:00Z",
        "source_vintage": "2026-11-20", "source_sha256": SHA,
    }


def membership():
    return {CUTOFF: {
        "status": "PASS", "cutoff_session": CUTOFF, "source_sha256": SHA,
        "source_url": "https://example.invalid/official-receipt",
        "retrieved_at_utc": "2026-11-20T10:01:00Z",
    }}


class EnvelopeTests(unittest.TestCase):
    def test_01_missing_universe_zero_rows_is_blocked_unknown(self):
        r = validate_audit_envelope([], [], None, None, ["S01:F01"])
        self.assertEqual(r["status"], "BLOCKED_UNKNOWN")
        self.assertEqual(r["blocker_code"], "UNIVERSE_MEMBERSHIP_UNKNOWN")

    def test_02_missing_membership_receipt_is_blocked(self):
        r = validate_audit_envelope([], [], {CUTOFF: ["ABC"]}, {}, ["S01:F01"])
        self.assertEqual(r["status"], "BLOCKED_UNKNOWN")

    def test_03_empty_cutoff_membership_is_blocked(self):
        r = validate_audit_envelope([], [], {CUTOFF: []}, membership(), ["S01:F01"])
        self.assertEqual(r["status"], "BLOCKED_UNKNOWN")

    def test_04_zero_rows_after_membership_pass_is_fail_not_pass(self):
        r = validate_audit_envelope([], [], {CUTOFF: ["ABC"]}, membership(), ["S01:F01"])
        self.assertEqual(r["status"], "FAIL")
        self.assertEqual(r["blocker_code"], "DECISION_ROWS_MISSING_AFTER_MEMBERSHIP_ACCEPTANCE")

    def test_05_valid_one_symbol_envelope_and_rows_pass(self):
        r = validate_audit_envelope([decision()], [filter_row()],
                                    {CUTOFF: ["ABC"]}, membership(), ["S01:F01"])
        self.assertEqual(r["status"], "PASS")

    def test_06_unmapped_legacy_status_stays_unknown(self):
        r = adapt_legacy_filter_rows([{
            "STEP_ID": 1, "FILTER_ID": 1, "FILTER_STATUS": "POSITIVE",
            "CUTOFF_DATE": CUTOFF, "SYMBOL": "ABC"
        }])
        self.assertEqual(r["rows"][0]["filter_status"], "UNKNOWN")
        self.assertEqual(r["rows"][0]["legacy_filter_status"], "POSITIVE")

    def test_07_explicit_mapping_without_provenance_cannot_pass(self):
        r = adapt_legacy_filter_rows([{
            "STEP_ID": 1, "FILTER_ID": 1, "FILTER_STATUS": "POSITIVE",
            "CUTOFF_DATE": CUTOFF, "SYMBOL": "ABC"
        }], {"POSITIVE": "PASS"})
        self.assertEqual(r["rows"][0]["filter_status"], "UNKNOWN")
        self.assertEqual(r["rows"][0]["reason_code"], "PASS_MAPPING_WITHOUT_SOURCE_PROVENANCE")

    def test_08_explicit_mapping_with_provenance_preserves_identity(self):
        r = adapt_legacy_filter_rows([{
            "RUN_ID": "r1", "STEP_ID": 56, "FILTER_ID": 12,
            "FILTER_STATUS": "NEGATIVE", "CUTOFF_DATE": CUTOFF,
            "SYMBOL": "abc", "SOURCE_FILE": "source.csv", "SOURCE_SHA256": SHA
        }], {"NEGATIVE": "FAIL"})
        row = r["rows"][0]
        self.assertEqual(row["filter_status"], "FAIL")
        self.assertEqual(row["filter_id"], "S56:F12")
        self.assertEqual((row["step_id"], row["legacy_filter_id"]), (56, 12))

    def test_09_core672_requires_672_unique_composite_slots(self):
        rows = []
        for step in range(1, 57):
            for filt in range(1, 13):
                rows.append({"RUN_ID": "r1", "CUTOFF_DATE": CUTOFF,
                             "SYMBOL": "ABC", "STEP_ID": step, "FILTER_ID": filt,
                             "FILTER_STATUS": "UNKNOWN"})
        self.assertEqual(validate_core672_composite_slots(rows)["status"], "PASS")
        self.assertEqual(validate_core672_composite_slots(rows[:-1])["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
