import unittest

from research.decision_ledger_contract import validate_decision_rows, validate_filter_rows


def decision(**overrides):
    row = {
        "RUN_ID": "audit-001", "CUTOFF_DATE": "2026-10-01",
        "CUTOFF_ASOF_UTC": "2026-10-01T10:00:00Z",
        "SYMBOL": "ABC", "ISIN": "INE000A01000", "SERIES": "EQ",
        "UNIVERSE_STATUS": "PASS", "UNIVERSE_SOURCE": "official-vintage.csv",
        "UNIVERSE_SOURCE_SHA256": "a" * 64,
        "PRICE_SOURCE_FILE": "bhavcopy.csv", "PRICE_SOURCE_SHA256": "b" * 64,
        "PRICE_SOURCE_PUBLISHED_AT_UTC": "2026-10-01T10:00:00Z",
        "PRICE_SOURCE_RETRIEVED_AT_UTC": "2026-10-01T10:05:00Z",
        "DATA_STATUS": "PASS", "FEATURE_STATUS": "PASS", "HISTORY_DEPTH_AT_T": 30,
        "ELIGIBILITY_STATUS": "INCLUDED", "EXCLUSION_REASON_CODES": "",
        "P5_H1": 0.2, "P10_H3": 0.1, "P20_H5": 0.02, "WINNER_PROBABILITY": 0.11,
        "READINESS": 70, "NOT_YET_MOVED": 75, "REPRICING_PRESSURE": 72,
        "EXPANSION_READY": 68, "EXHAUSTION": 20, "STATE": "NOT_YET_MOVED",
        "RANKING_SCORE": 88, "RANK": 1, "SELECTED_FLAG": True,
        "CONFIG_SHA256": "c" * 64, "CODE_SHA256": "d" * 64,
    }
    row.update(overrides)
    return row


class DecisionLedgerContractTests(unittest.TestCase):
    def test_complete_included_row_passes(self):
        self.assertEqual(validate_decision_rows([decision()])["status"], "PASS")

    def test_excluded_row_requires_reason_and_no_rank(self):
        bad = decision(ELIGIBILITY_STATUS="EXCLUDED", RANK=None, SELECTED_FLAG=False)
        self.assertTrue(any("excluded_without_reason" in x for x in validate_decision_rows([bad])["issues"]))
        good = decision(ELIGIBILITY_STATUS="EXCLUDED", EXCLUSION_REASON_CODES="HISTORY_LT_20",
                        RANK=None, SELECTED_FLAG=False)
        self.assertEqual(validate_decision_rows([good])["status"], "PASS")

    def test_unknown_is_preserved_not_coerced(self):
        row = decision(UNIVERSE_STATUS="UNKNOWN", DATA_STATUS="UNKNOWN",
                       FEATURE_STATUS="UNKNOWN", ELIGIBILITY_STATUS="UNKNOWN",
                       RANK=None, SELECTED_FLAG=None)
        self.assertEqual(validate_decision_rows([row])["status"], "PASS")

    def test_missing_source_timestamp_fails(self):
        row = decision(PRICE_SOURCE_PUBLISHED_AT_UTC="")
        self.assertTrue(any("missing_provenance" in x for x in validate_decision_rows([row])["issues"]))

    def test_duplicate_cutoff_symbol_fails(self):
        result = validate_decision_rows([decision(), decision()])
        self.assertTrue(any("duplicate_cutoff_symbol" in x for x in result["issues"]))

    def test_filter_evidence_unknown_slot_passes_without_value(self):
        row = {"RUN_ID":"audit-001","CUTOFF_DATE":"2026-10-01","SYMBOL":"ABC",
               "STEP_ID":1,"FILTER_ID":1,"FILTER_STATUS":"UNKNOWN","EVIDENCE_VALUE":None}
        self.assertEqual(validate_filter_rows([row])["status"], "PASS")

    def test_filter_classification_requires_value(self):
        row = {"RUN_ID":"audit-001","CUTOFF_DATE":"2026-10-01","SYMBOL":"ABC",
               "STEP_ID":1,"FILTER_ID":1,"FILTER_STATUS":"POSITIVE","EVIDENCE_VALUE":None}
        self.assertEqual(validate_filter_rows([row])["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
