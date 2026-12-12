import unittest
from research.core672_pitdl_adapter import (
    ADAPTER_ID, EXPECTED_SLOT_COUNT, STATUS_MAP,
    adapt_core672_filter_rows, build_mapping_table,
)

SHA = "a" * 64
CUTOFF = "2026-12-10"
VINTAGE = "2026-12-10T04:45:00Z"


def full_fixture():
    rows = []
    for step_id in range(1, 57):
        for filter_id in range(1, 13):
            rows.append({
                "RUN_ID": "FIXTURE_ONLY",
                "CUTOFF_DATE": CUTOFF,
                "SYMBOL": "ABC",
                "STEP_ID": step_id,
                "FILTER_ID": filter_id,
                "FILTER_STATUS": "POSITIVE",
                "EVIDENCE_VALUE": "fixture",
                "EVIDENCE_UNIT": "fixture-unit",
                "SOURCE_FILE": "fixture.csv",
                "SOURCE_SHA256": SHA,
                "ASOF_UTC": VINTAGE,
            })
    return rows


class Core672AdapterTests(unittest.TestCase):
    def test_mapping_has_exactly_672_unique_composite_slots(self):
        mapping = build_mapping_table()
        ids = [r["canonical_filter_id"] for r in mapping]
        self.assertEqual(len(mapping), EXPECTED_SLOT_COUNT)
        self.assertEqual(len(set(ids)), EXPECTED_SLOT_COUNT)
        self.assertTrue(all(r["hard_gate"] is False for r in mapping))

    def test_full_672_fixture_adapts_without_slot_loss(self):
        result = adapt_core672_filter_rows(full_fixture(), {CUTOFF: VINTAGE})
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["output_rows"], 672)
        self.assertEqual(result["hard_gate_count"], 0)
        self.assertTrue(all(r["hard_gate"] is False for r in result["filter_evidence"]))

    def test_positive_negative_unknown_statuses_are_preserved(self):
        rows = full_fixture()
        rows[0]["FILTER_STATUS"] = "POSITIVE"
        rows[1]["FILTER_STATUS"] = "NEGATIVE"
        rows[2]["FILTER_STATUS"] = "UNKNOWN"
        rows[2]["EVIDENCE_VALUE"] = None
        result = adapt_core672_filter_rows(rows, {CUTOFF: VINTAGE})
        self.assertEqual(result["status"], "PASS")
        evidence = result["filter_evidence"]
        self.assertEqual([evidence[i]["legacy_filter_status"] for i in range(3)],
                         ["POSITIVE", "NEGATIVE", "UNKNOWN"])
        self.assertEqual([evidence[i]["filter_status"] for i in range(3)],
                         ["PASS", "FAIL", "UNKNOWN"])

    def test_missing_source_vintage_fails_closed(self):
        result = adapt_core672_filter_rows(full_fixture(), {})
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("explicit_source_vintage_missing" in x for x in result["issues"]))

    def test_duplicate_composite_slot_fails(self):
        rows = full_fixture()
        rows.append(dict(rows[0]))
        result = adapt_core672_filter_rows(rows, {CUTOFF: VINTAGE})
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("duplicate_composite_slot" in x for x in result["issues"]))

    def test_missing_composite_slot_fails(self):
        rows = full_fixture()[:-1]
        result = adapt_core672_filter_rows(rows, {CUTOFF: VINTAGE})
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("incomplete_672_slots" in x for x in result["issues"]))

    def test_out_of_range_slot_fails(self):
        rows = full_fixture()
        rows[0]["STEP_ID"] = 57
        result = adapt_core672_filter_rows(rows, {CUTOFF: VINTAGE})
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("slot_out_of_range" in x for x in result["issues"]))

    def test_invalid_legacy_status_fails(self):
        rows = full_fixture()
        rows[0]["FILTER_STATUS"] = "MAYBE"
        result = adapt_core672_filter_rows(rows, {CUTOFF: VINTAGE})
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("invalid_legacy_filter_status" in x for x in result["issues"]))

    def test_unknown_with_unexplained_value_fails(self):
        rows = full_fixture()
        rows[0]["FILTER_STATUS"] = "UNKNOWN"
        result = adapt_core672_filter_rows(rows, {CUTOFF: VINTAGE})
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("unknown_with_unexplained_evidence_value" in x for x in result["issues"]))

    def test_missing_source_hash_fails(self):
        rows = full_fixture()
        rows[0]["SOURCE_SHA256"] = "bad"
        result = adapt_core672_filter_rows(rows, {CUTOFF: VINTAGE})
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("source_sha256_missing_or_invalid" in x for x in result["issues"]))


    def test_zero_rows_fail_closed(self):
        result = adapt_core672_filter_rows([], {})
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("zero_diagnostic_rows", result["issues"])

    def test_invalid_or_non_utc_timestamp_fails(self):
        rows = full_fixture()
        rows[0]["ASOF_UTC"] = "2026-12-10T10:15:00+05:30"
        result = adapt_core672_filter_rows(rows, {CUTOFF: VINTAGE})
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("source_timestamp_invalid_or_not_utc" in x for x in result["issues"]))


if __name__ == "__main__":
    unittest.main()
