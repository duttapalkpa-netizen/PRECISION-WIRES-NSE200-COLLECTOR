"""End-to-end regression against the immutable Run #553 exported artifact.

Set RUN553_ARTIFACT_DIR to the extracted artifact root. No synthetic market rows.
"""
import os
import unittest
from pathlib import Path
from pipeline.walk_forward_metric_contract import build_from_artifact_dir, metrics_from_target_rows, assert_target_metrics_roundtrip

ROOT = Path(os.environ.get("RUN553_ARTIFACT_DIR", "/mnt/data/part64_run553_artifact"))

class Run553MetricShadowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = build_from_artifact_dir(ROOT)
        cls.metrics = metrics_from_target_rows(cls.rows)

    def test_actual_export_population_and_cutoffs(self):
        self.assertEqual(self.rows[0]["universe_rows"], 259326)
        self.assertEqual(self.rows[0]["selected_rows"], 3000)

    def test_h1_censored_unknown_is_preserved(self):
        r = self.rows[0]
        self.assertEqual((r["valid_label_rows"], r["censored_unknown_rows"]), (259174, 152))
        self.assertEqual(r["universe_positives"], 23307)

    def test_h3_counts_match_audited_run(self):
        r = self.rows[1]
        self.assertEqual((r["universe_positives"], r["tp"], r["fp"], r["fn"]), (10209, 1265, 1735, 8944))

    def test_h5_decimal_boundary_counts_match_audited_run(self):
        r = self.rows[2]
        self.assertEqual((r["universe_positives"], r["tp"], r["fp"], r["fn"]), (2083, 563, 2437, 1520))

    def test_json_metric_keys_derive_from_same_canonical_rows(self):
        self.assertEqual(self.metrics["precision"]["T5_H1"], self.rows[0]["precision"])
        self.assertEqual(self.metrics["recall"]["T10_H3"], self.rows[1]["recall"])
        self.assertEqual(self.metrics["base_rate"]["T20_H5"], self.rows[2]["base_rate"])
        self.assertEqual(len(self.metrics["target_metrics"]), 3)

    def test_csv_json_roundtrip_exact_parity(self):
        self.assertTrue(assert_target_metrics_roundtrip(self.rows))

    def test_count_identities_for_every_target(self):
        for r in self.rows:
            self.assertEqual(r["valid_label_rows"] + r["censored_unknown_rows"], r["universe_rows"])
            self.assertEqual(r["tp"] + r["fp"], r["selected_valid_rows"])
            self.assertEqual(r["tp"] + r["fn"], r["universe_positives"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
