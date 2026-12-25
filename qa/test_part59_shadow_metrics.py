"""Part-59 research-only tests for separated raw and eligible shadow metrics."""
import unittest
from research.part59_shadow_metrics import build_shadow_metrics_report


class ShadowMetricsTest(unittest.TestCase):
    def setUp(self):
        self.raw = [
            {"CUT_OFF":"2026-12-01","SYMBOL":"A","FUT1_HIGH_PCT":"6","FUT3_HIGH_PCT":"12","FUT5_HIGH_PCT":"25"},
            {"CUT_OFF":"2026-12-01","SYMBOL":"B","FUT1_HIGH_PCT":"4","FUT3_HIGH_PCT":"8","FUT5_HIGH_PCT":"19"},
            {"CUT_OFF":"2026-12-01","SYMBOL":"C","FUT1_HIGH_PCT":"8","FUT3_HIGH_PCT":"15","FUT5_HIGH_PCT":"22"},
        ]
        self.eligible = self.raw[:2]
        self.selected = self.eligible[:]

    def test_raw_and_eligible_denominators_are_separate(self):
        report = build_shadow_metrics_report(self.raw, self.eligible, self.selected)
        h1 = report["targets"][0]
        self.assertEqual(report["raw_rows_outside_eligible"], 1)
        self.assertEqual(h1["raw_diagnostic"]["universe_positives"], 2)
        self.assertEqual(h1["eligible_primary"]["universe_positives"], 1)
        self.assertTrue(h1["parity"]["selected_precision_equal"])
        self.assertFalse(h1["parity"]["recall_denominator_equal"])

    def test_selected_rows_must_be_in_eligible_population(self):
        with self.assertRaises(ValueError):
            build_shadow_metrics_report(self.raw, self.eligible, [self.raw[2]])

    def test_eligible_keys_must_exist_in_raw(self):
        with self.assertRaises(ValueError):
            build_shadow_metrics_report(self.raw, [dict(self.eligible[0], SYMBOL="MISSING")], self.selected)

    def test_raw_eligible_outcome_drift_rejected(self):
        bad = [dict(self.eligible[0], FUT1_HIGH_PCT="7"), self.eligible[1]]
        with self.assertRaises(ValueError):
            build_shadow_metrics_report(self.raw, bad, self.selected)

    def test_duplicate_raw_key_rejected(self):
        with self.assertRaises(ValueError):
            build_shadow_metrics_report(self.raw + [dict(self.raw[0])], self.eligible, self.selected)


if __name__ == "__main__":
    unittest.main()
