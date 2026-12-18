"""Focused tests for the research-only shared eligible-universe metric producer."""
import json
import unittest

from research.part59_eligible_metric_table import (
    build_eligible_metric_rows, serialize_metric_pair,
)


class EligibleMetricTableTests(unittest.TestCase):
    def setUp(self):
        self.universe = [
            {"CUT_OFF": "2026-01-01", "SYMBOL": "AAA",
             "FUT1_HIGH_PCT": "", "FUT3_HIGH_PCT": "1.0",
             "FUT5_HIGH_PCT": "19.999999999999996"},
            {"CUT_OFF": "2026-01-01", "SYMBOL": "BBB",
             "FUT1_HIGH_PCT": "6.0", "FUT3_HIGH_PCT": "11.0",
             "FUT5_HIGH_PCT": "20.000000000000000"},
        ]
        self.selected = [dict(self.universe[1])]

    def test_decimal_boundary_and_censored_unknown(self):
        rows = build_eligible_metric_rows(self.universe, self.selected)
        self.assertEqual(rows[0]["censored_unknown_rows"], 1)
        self.assertEqual(rows[0]["valid_label_rows"], 1)
        self.assertEqual(rows[2]["universe_positives"], 1)
        self.assertEqual(rows[2]["tp"], 1)

    def test_same_table_json_csv_parity(self):
        rows = build_eligible_metric_rows(self.universe, self.selected)
        csv_text, json_text = serialize_metric_pair(rows)
        self.assertEqual(len(csv_text.splitlines()), 4)
        self.assertEqual(len(json.loads(json_text)), 3)

    def test_selected_key_must_be_in_eligible_universe(self):
        bad = [{"CUT_OFF": "2026-01-01", "SYMBOL": "ZZZ",
                "FUT1_HIGH_PCT": "1", "FUT3_HIGH_PCT": "1",
                "FUT5_HIGH_PCT": "1"}]
        with self.assertRaisesRegex(AssertionError, "absent from eligible universe"):
            build_eligible_metric_rows(self.universe, bad)

    def test_selected_label_must_match_universe(self):
        bad = [dict(self.selected[0], FUT5_HIGH_PCT="19.0")]
        with self.assertRaisesRegex(AssertionError, "label mismatch"):
            build_eligible_metric_rows(self.universe, bad)

    def test_duplicate_universe_key_rejected(self):
        with self.assertRaisesRegex(AssertionError, "duplicate"):
            build_eligible_metric_rows(self.universe + [dict(self.universe[0])], self.selected)

    def test_selected_censored_label_fails_closed(self):
        bad = [dict(self.universe[0])]
        with self.assertRaisesRegex(AssertionError, "censored/invalid"):
            build_eligible_metric_rows(self.universe, bad)


if __name__ == "__main__":
    unittest.main()
