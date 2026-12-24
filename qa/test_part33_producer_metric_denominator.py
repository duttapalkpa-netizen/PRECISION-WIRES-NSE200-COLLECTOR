import unittest
import json
from io import StringIO
import pandas as pd
from pipeline.walk_forward_backtest import (
    _canonical_population_metric_rows,
    _metric_decimal,
)

def row(symbol, h1, h3, h5, cutoff="2026-01-01"):
    return {"CUT_OFF": cutoff, "SYMBOL": symbol, "FUT1_HIGH_PCT": h1,
            "FUT3_HIGH_PCT": h3, "FUT5_HIGH_PCT": h5}

class ProducerMetricContractTests(unittest.TestCase):
    def setUp(self):
        self.universe = pd.DataFrame([
            row("A", "6", "11", "21"), row("B", "4", "12", "19"),
            row("C", "", "8", "25"), row("D", "5.0000000000000001", "9", "20"),
            row("E", "4.9999999999999999", "10", "19.9999999999999999")
        ])
        self.selected = self.universe.iloc[[0, 1]].copy()

    def test_same_eligible_population_for_all_metrics(self):
        out = _canonical_population_metric_rows(self.universe, self.selected)
        self.assertEqual([x["universe_rows"] for x in out], [5, 5, 5])
        self.assertEqual(out[0]["valid_label_rows"], 4)
        self.assertEqual(out[0]["censored_unknown_rows"], 1)
        self.assertEqual((out[0]["universe_positives"], out[0]["tp"], out[0]["fp"], out[0]["fn"]), (2, 1, 1, 1))

    def test_decimal_threshold_is_not_rounded_up(self):
        out = _canonical_population_metric_rows(self.universe, self.selected)
        self.assertEqual(out[0]["universe_positives"], 2)
        self.assertEqual(out[2]["universe_positives"], 3)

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

    def test_selected_wrong_cutoff_rejected(self):
        bad = pd.DataFrame([row("A", "6", "11", "21", cutoff="2026-01-02")])
        with self.assertRaises(AssertionError):
            _canonical_population_metric_rows(self.universe, bad)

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

    def test_empty_population_is_safe(self):
        empty = self.universe.iloc[0:0]
        out = _canonical_population_metric_rows(empty, empty)
        self.assertEqual(len(out), 3)
        self.assertEqual([x["universe_rows"] for x in out], [0, 0, 0])
        self.assertIsNone(out[0]["base_rate"])

    def test_pandas_na_is_censored_unknown(self):
        self.assertIsNone(_metric_decimal(pd.NA))

    def test_nan_is_censored_unknown(self):
        self.assertIsNone(_metric_decimal(float("nan")))

    def test_infinity_is_rejected(self):
        with self.assertRaises(AssertionError):
            _metric_decimal(float("inf"))

    def test_malformed_decimal_is_rejected(self):
        with self.assertRaises(AssertionError):
            _metric_decimal("not-a-number")

    def test_csv_json_metric_row_parity(self):
        out = _canonical_population_metric_rows(self.universe, self.selected)
        csv_text = pd.DataFrame(out).to_csv(index=False)
        csv_rows = pd.read_csv(StringIO(csv_text))
        json_rows = json.loads(json.dumps(out))
        self.assertEqual(csv_rows["target"].tolist(), [x["target"] for x in json_rows])
        self.assertEqual(list(csv_rows.columns), list(json_rows[0].keys()))
        for index, json_row in enumerate(json_rows):
            for key, expected in json_row.items():
                actual = csv_rows.iloc[index][key]
                if expected is None:
                    self.assertTrue(pd.isna(actual), msg=f"{key} null parity")
                elif isinstance(expected, float):
                    self.assertAlmostEqual(float(actual), expected, places=14, msg=f"{key} float parity")
                else:
                    self.assertEqual(actual, expected, msg=f"{key} parity")

    def test_count_conservation_for_every_target(self):
        out = _canonical_population_metric_rows(self.universe, self.selected)
        for item in out:
            self.assertEqual(item["valid_label_rows"] + item["censored_unknown_rows"], item["universe_rows"])
            self.assertEqual(item["tp"] + item["fp"], item["selected_rows"])
            self.assertEqual(item["tp"] + item["fn"], item["universe_positives"])

if __name__ == "__main__":
    unittest.main()
