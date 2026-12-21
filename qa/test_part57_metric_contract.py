"""Regression over exact Run #553 artifact-derived aggregate counts."""
import json
import unittest
from research.part57_metric_contract import build_metric_rows, serialize_pair

AUDITED = [
    dict(target="T5_H1", universe_rows=259326, valid_label_rows=259174,
         censored_unknown_rows=152, universe_positives=23307, selected_rows=3000,
         tp=693, fp=2307, fn=22614),
    dict(target="T10_H3", universe_rows=259326, valid_label_rows=259326,
         censored_unknown_rows=0, universe_positives=10209, selected_rows=3000,
         tp=1265, fp=1735, fn=8944),
    dict(target="T20_H5", universe_rows=259326, valid_label_rows=259326,
         censored_unknown_rows=0, universe_positives=2083, selected_rows=3000,
         tp=563, fp=2437, fn=1520),
]

class MetricContractTest(unittest.TestCase):
    def test_artifact_counts_and_same_table_serialization(self):
        rows = build_metric_rows(AUDITED)
        csv_text, json_text = serialize_pair(rows)
        self.assertEqual(len(csv_text.splitlines()), 4)
        self.assertEqual(len(json.loads(json_text)), 3)
        self.assertEqual(rows[0]["censored_unknown_rows"], 152)
        self.assertAlmostEqual(rows[0]["recall"], 693/23307, places=14)
        self.assertAlmostEqual(rows[1]["base_rate"], 10209/259326, places=14)
        self.assertAlmostEqual(rows[2]["precision"], 563/3000, places=14)
        self.assertAlmostEqual(rows[2]["recall"], 563/2083, places=14)
        self.assertEqual(rows[2]["fp"], 2437)
        self.assertEqual(rows[2]["fn"], 1520)

    def test_rejects_denominator_mismatch(self):
        bad = [dict(AUDITED[0], valid_label_rows=259326)]
        with self.assertRaises(AssertionError):
            build_metric_rows(bad)

    def test_rejects_tp_fp_mismatch(self):
        bad = [dict(AUDITED[0], fp=2306)]
        with self.assertRaises(AssertionError):
            build_metric_rows(bad)

    def test_rejects_tp_fn_mismatch(self):
        bad = [dict(AUDITED[0], fn=22613)]
        with self.assertRaises(AssertionError):
            build_metric_rows(bad)

if __name__ == "__main__":
    unittest.main()
