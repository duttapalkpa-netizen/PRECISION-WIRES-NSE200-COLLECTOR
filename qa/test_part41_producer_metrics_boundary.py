import unittest
from research.part41_producer_metrics_boundary import build_corrected_metric_payload, merge_corrected_metrics


def row(symbol, h1, h3, h5, cutoff="2026-01-01"):
    return {"CUT_OFF": cutoff, "SYMBOL": symbol, "FUT1_HIGH_PCT": h1,
            "FUT3_HIGH_PCT": h3, "FUT5_HIGH_PCT": h5}


class ProducerMetricBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.universe = [row("A", "6", "11", "21"), row("B", "4", "12", "19"),
                         row("C", "", "8", "25"), row("D", "5", "9", "20")]
        self.selected = [self.universe[0], self.universe[1]]

    def test_corrected_metrics_use_eligible_population(self):
        payload, csv_text, json_text = build_corrected_metric_payload(self.universe, self.selected)
        self.assertEqual(payload["precision"]["T5_H1"], 0.5)
        self.assertAlmostEqual(payload["recall"]["T5_H1"], 0.5)
        self.assertAlmostEqual(payload["base_rate"]["T5_H1"], 2 / 3)
        self.assertEqual(payload["eligible_universe_metrics"][0]["censored_unknown_rows"], 1)
        self.assertIn("UNKNOWN_NOT_NEGATIVE", payload["censored_label_policy"])
        self.assertEqual(len(csv_text.splitlines()), 4)
        self.assertEqual(len(__import__("json").loads(json_text)), 3)

    def test_merge_preserves_unrelated_producer_fields(self):
        old = {"engine": "research", "sessions_tested": 100, "precision": {"bad": 1}}
        new, _, _ = merge_corrected_metrics(old, self.universe, self.selected)
        self.assertEqual(new["engine"], "research")
        self.assertEqual(new["sessions_tested"], 100)
        self.assertNotIn("bad", new["precision"])
        self.assertEqual(new["eligible_universe_metric_audit"]["population"], "CANONICAL_ELIGIBLE_UNIVERSE")

    def test_zero_divisors_are_null_not_nan(self):
        u = [row("A", "1", "1", "1")]
        p, _, _ = build_corrected_metric_payload(u, [])
        self.assertIsNone(p["precision"]["T5_H1"])
        self.assertIsNone(p["recall"]["T5_H1"])
        self.assertIsNone(p["lift"]["T5_H1"])

    def test_duplicate_and_mismatch_fail_closed(self):
        with self.assertRaises(AssertionError):
            build_corrected_metric_payload(self.universe + [self.universe[0]], self.selected)
        wrong = [dict(self.universe[0], FUT3_HIGH_PCT="10")]
        with self.assertRaises(AssertionError):
            build_corrected_metric_payload(self.universe, wrong)


if __name__ == "__main__":
    unittest.main()
