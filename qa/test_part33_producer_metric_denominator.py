import unittest
import pandas as pd
from pipeline.walk_forward_backtest import _canonical_population_metric_rows

def row(symbol, h1, h3, h5, cutoff="2026-01-01"):
    return {"CUT_OFF": cutoff, "SYMBOL": symbol, "FUT1_HIGH_PCT": h1,
            "FUT3_HIGH_PCT": h3, "FUT5_HIGH_PCT": h5}

class ProducerDenominatorTests(unittest.TestCase):
    def setUp(self):
        self.universe = pd.DataFrame([
            row("A", "6", "11", "21"), row("B", "4", "12", "19"),
            row("C", "", "8", "25"), row("D", "5.0000000000000001", "9", "20")
        ])
        self.selected = self.universe.iloc[[0, 1]].copy()

    def test_same_eligible_population_for_all_metrics(self):
        out = _canonical_population_metric_rows(self.universe, self.selected)
        self.assertEqual([x["universe_rows"] for x in out], [4, 4, 4])
        self.assertEqual(out[0]["valid_label_rows"], 3)
        self.assertEqual(out[0]["censored_unknown_rows"], 1)
        self.assertEqual((out[0]["universe_positives"], out[0]["tp"], out[0]["fp"], out[0]["fn"]), (2, 1, 1, 1))

    def test_decimal_threshold_not_rounded(self):
        out = _canonical_population_metric_rows(self.universe, self.selected)
        self.assertEqual(out[0]["universe_positives"], 2)

    def test_duplicate_eligible_key_rejected(self):
        bad = pd.concat([self.universe, self.universe.iloc[[0]]], ignore_index=True)
        with self.assertRaises(AssertionError):
            _canonical_population_metric_rows(bad, self.selected)

    def test_duplicate_selected_key_rejected(self):
        bad = pd.concat([self.selected, self.selected.iloc[[0]]], ignore_index=True)
        with self.assertRaises(AssertionError):
            _canonical_population_metric_rows(self.universe, bad)

    def test_selected_outside_eligible_rejected(self):
        with self.assertRaises(AssertionError):
            _canonical_population_metric_rows(self.universe, pd.DataFrame([row("Z", 6, 11, 21)]))

    def test_selected_label_mismatch_rejected(self):
        bad = self.selected.copy()
        bad.loc[bad.index[0], "FUT3_HIGH_PCT"] = "10"
        with self.assertRaises(AssertionError):
            _canonical_population_metric_rows(self.universe, bad)

    def test_selected_unknown_label_rejected(self):
        bad = self.selected.copy()
        bad.loc[bad.index[0], "FUT1_HIGH_PCT"] = ""
        with self.assertRaises(AssertionError):
            _canonical_population_metric_rows(self.universe, bad)

    def test_empty_selected_is_safe(self):
        out = _canonical_population_metric_rows(self.universe, self.universe.iloc[0:0])
        self.assertIsNone(out[0]["precision"])
        self.assertEqual(out[0]["tp"], 0)

if __name__ == "__main__":
    unittest.main()
