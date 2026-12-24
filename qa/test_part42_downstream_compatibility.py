"""Unit tests for downstream compatibility; fixtures are not market data."""
import json
import unittest

from research.part41_producer_metrics_boundary import merge_corrected_metrics


def row(symbol, h1, h3, h5):
    return {"CUT_OFF": "2026-01-01", "SYMBOL": symbol, "FUT1_HIGH_PCT": h1,
            "FUT3_HIGH_PCT": h3, "FUT5_HIGH_PCT": h5}


class DownstreamCompatibilityTests(unittest.TestCase):
    def setUp(self):
        self.universe = [row("A", "6", "11", "21"), row("B", "4", "12", "19"),
                         row("C", "", "8", "25"), row("D", "5", "9", "20")]
        self.selected = self.universe[:2]
        self.legacy = {
            "engine": "V11.4", "sessions_requested": 100, "sessions_tested": 100,
            "candidate_rows": 3000, "top_n": 30, "ranking": "fixed",
            "probability_targets": ["P5_H1", "P10_H3", "P20_H5"],
            "precision": {}, "recall": {}, "base_rate": {}, "lift": {},
            "state_performance": {"STATE_X": {"rows": 99}},
            "winner_probability_separation": {"winner_mean": 0.7},
        }

    def test_required_legacy_top_level_keys_remain(self):
        metrics, _, _ = merge_corrected_metrics(self.legacy, self.universe, self.selected)
        required = {"engine", "sessions_requested", "sessions_tested", "candidate_rows",
                    "top_n", "ranking", "probability_targets", "precision", "recall",
                    "base_rate", "lift", "state_performance"}
        self.assertTrue(required.issubset(metrics))

    def test_target_maps_keep_existing_shape(self):
        metrics, _, _ = merge_corrected_metrics(self.legacy, self.universe, self.selected)
        for key in ("precision", "recall", "base_rate", "lift"):
            self.assertEqual(set(metrics[key]), {"T5_H1", "T10_H3", "T20_H5"})

    def test_state_and_other_metadata_are_preserved(self):
        metrics, _, _ = merge_corrected_metrics(self.legacy, self.universe, self.selected)
        self.assertEqual(metrics["state_performance"], self.legacy["state_performance"])
        self.assertEqual(metrics["winner_probability_separation"],
                         self.legacy["winner_probability_separation"])

    def test_new_audit_is_additive_and_sidecar_is_canonical(self):
        metrics, csv_text, json_text = merge_corrected_metrics(
            self.legacy, self.universe, self.selected)
        self.assertEqual(metrics["eligible_universe_metric_audit"]["population"],
                         "CANONICAL_ELIGIBLE_UNIVERSE")
        self.assertEqual(len(csv_text.splitlines()), 4)
        self.assertEqual(len(json.loads(json_text)), 3)

    def test_predictions_input_is_not_mutated(self):
        before = [dict(item) for item in self.selected]
        merge_corrected_metrics(self.legacy, self.universe, self.selected)
        self.assertEqual(self.selected, before)


if __name__ == "__main__":
    unittest.main()
