import unittest
from research.core672_pitdl_adapter import adapt_core672_filter_rows
from qa.point_in_time_decision_ledger import validate_decision_ledger

SHA = "a" * 64
CUTOFF = "2026-12-10"
VINTAGE = "2026-12-10T04:45:00Z"


def legacy_rows():
    rows = []
    for step_id in range(1, 57):
        for filter_id in range(1, 13):
            rows.append({
                "RUN_ID": "FIXTURE_ONLY", "CUTOFF_DATE": CUTOFF, "SYMBOL": "ABC",
                "STEP_ID": step_id, "FILTER_ID": filter_id,
                "FILTER_STATUS": "NEGATIVE" if (step_id, filter_id) == (1, 1) else "POSITIVE",
                "EVIDENCE_VALUE": "fixture", "EVIDENCE_UNIT": "fixture-unit",
                "SOURCE_FILE": "fixture.csv", "SOURCE_SHA256": SHA,
                "ASOF_UTC": VINTAGE,
            })
    return rows


def decision():
    return {
        "cutoff_session": CUTOFF, "symbol": "ABC", "isin": "INE000A01000",
        "security_master_snapshot_sha256": SHA, "raw_dataset_sha256": SHA,
        "source_manifest_sha256": SHA, "source_vintage": VINTAGE,
        "decision_asof_utc": "2026-12-10T05:00:00Z",
        "feature_max_source_timestamp_utc": VINTAGE,
        "code_sha": SHA, "config_sha": SHA, "selector_id": "RESEARCH_SHADOW",
        "selector_version": "1", "identity_status": "PASS",
        "data_provenance_status": "PASS", "universe_status": "PASS",
        "eligibility_status": "PASS", "eligibility_reason_code": "ELIGIBLE",
        "selection_status": "SELECTED", "rank": 1, "score": 92.5,
        "selection_reason_code": "FIXTURE_TOP_RANK",
    }


class Core672PitdlIntegrationTests(unittest.TestCase):
    def setUp(self):
        adapted = adapt_core672_filter_rows(legacy_rows(), {CUTOFF: VINTAGE})
        self.assertEqual(adapted["status"], "PASS")
        self.rows = adapted["filter_evidence"]
        self.required = [row["filter_id"] for row in self.rows]
        self.negative_id = next(row["filter_id"] for row in self.rows
                                if row["legacy_filter_status"] == "NEGATIVE")

    def test_diagnostic_negative_does_not_gate_when_explicitly_non_gating(self):
        result = validate_decision_ledger(
            [decision()], self.rows, {CUTOFF: ["ABC"]}, self.required,
            hard_gate_filter_ids=[],
        )
        self.assertEqual(result["status"], "PASS")

    def test_explicit_hard_gate_allowlist_blocks_selected_row(self):
        result = validate_decision_ledger(
            [decision()], self.rows, {CUTOFF: ["ABC"]}, self.required,
            hard_gate_filter_ids=[self.negative_id],
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("selected_despite_hard_filter_fail" in issue
                            for issue in result["issues"]))

    def test_hard_gate_must_be_part_of_required_evidence_set(self):
        result = validate_decision_ledger(
            [decision()], self.rows, {CUTOFF: ["ABC"]}, self.required,
            hard_gate_filter_ids=["NOT_A_REAL_FILTER"],
        )
        self.assertTrue(any("hard_gate_filter_not_required" in issue
                            for issue in result["issues"]))


if __name__ == "__main__":
    unittest.main()
