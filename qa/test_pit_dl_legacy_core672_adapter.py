import unittest
from qa.pit_dl_legacy_core672_adapter import audit_envelope, map_eligibility, adapt_core672_diagnostics


class AdapterEnvelopeTests(unittest.TestCase):
    def test_missing_membership_blocks_even_zero_rows(self):
        self.assertEqual(audit_envelope(None, [])["status"], "BLOCKED_UNKNOWN")
        self.assertEqual(audit_envelope(None, [])["reason_code"], "UNIVERSE_MEMBERSHIP_UNKNOWN")

    def test_empty_universe_is_not_accepted_as_pass(self):
        self.assertEqual(audit_envelope({"2026-11-20": []}, [])["status"], "BLOCKED_UNKNOWN")

    def test_zero_rows_with_nonempty_universe_blocks(self):
        self.assertEqual(audit_envelope({"2026-11-20": ["ABC"]}, [])["reason_code"], "ZERO_ROW_AUDIT")

    def test_declared_universe_only_enters_row_qa(self):
        self.assertEqual(audit_envelope({"2026-11-20": ["ABC"]}, [{}])["status"], "READY_FOR_ROW_QA")

    def test_eligibility_mapping_is_conservative(self):
        self.assertEqual(map_eligibility("INCLUDED", "PASS"), "PASS")
        self.assertEqual(map_eligibility("INCLUDED", "UNKNOWN"), "UNKNOWN")
        self.assertEqual(map_eligibility("UNKNOWN", "PASS"), "UNKNOWN")
        self.assertEqual(map_eligibility("EXCLUDED", "PASS"), "UNKNOWN")
        self.assertEqual(map_eligibility("EXCLUDED", "PASS", "SOURCE_EXCLUSION"), "FAIL")

    def test_core672_status_and_composite_key_are_preserved(self):
        source = []
        for step in range(1, 57):
            for filt in range(1, 13):
                source.append({"RUN_ID": "R1", "CUTOFF_DATE": "2026-11-20",
                    "SYMBOL": "ABC", "STEP_ID": step, "FILTER_ID": filt,
                    "FILTER_STATUS": "UNKNOWN"})
        result = adapt_core672_diagnostics(source)
        self.assertEqual(len(result), 672)
        self.assertEqual(len({(r["step_id"], r["filter_id"]) for r in result}), 672)
        self.assertTrue(all(r["diagnostic_status"] == "UNKNOWN" for r in result))
        self.assertTrue(all(r["canonical_hard_gate"] is False for r in result))

    def test_duplicate_composite_slot_rejected(self):
        row = {"RUN_ID": "R1", "CUTOFF_DATE": "2026-11-20", "SYMBOL": "ABC",
               "STEP_ID": 1, "FILTER_ID": 1, "FILTER_STATUS": "POSITIVE"}
        with self.assertRaisesRegex(ValueError, "DUPLICATE_CORE672_COMPOSITE_SLOT"):
            adapt_core672_diagnostics([row, row])

    def test_invalid_diagnostic_status_rejected(self):
        row = {"STEP_ID": 1, "FILTER_ID": 1, "FILTER_STATUS": "PASS"}
        with self.assertRaisesRegex(ValueError, "INVALID_LEGACY_FILTER_STATUS"):
            adapt_core672_diagnostics([row])


if __name__ == "__main__":
    unittest.main()
