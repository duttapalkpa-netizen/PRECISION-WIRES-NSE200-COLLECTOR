"""Unit tests use tiny labelled fixtures only; no market data is embedded."""
import json
import unittest

from research.part31_eligible_universe_adapter import build_from_rows, serialize_pair


def row(symbol, h1, h3, h5, cutoff="2026-01-01"):
    return {"CUT_OFF": cutoff, "SYMBOL": symbol, "FUT1_HIGH_PCT": h1,
            "FUT3_HIGH_PCT": h3, "FUT5_HIGH_PCT": h5}


class EligibleUniverseAdapterTests(unittest.TestCase):
    def setUp(self):
        self.universe = [
            row("A", "6", "11", "21"),
            row("B", "4", "12", "19"),
            row("C", "", "8", "25"),
            row("D", "5.0000000000000001", "9", "20"),
        ]
        self.selected = [self.universe[0], self.universe[1]]

    def test_same_population_counts_and_same_table_serialization(self):
        rows = build_from_rows(self.universe, self.selected)
        self.assertEqual([r["universe_rows"] for r in rows], [4, 4, 4])
        self.assertEqual(rows[0]["valid_label_rows"], 3)
        self.assertEqual(rows[0]["censored_unknown_rows"], 1)
        self.assertEqual((rows[0]["universe_positives"], rows[0]["tp"],
                          rows[0]["fp"], rows[0]["fn"]), (2, 1, 1, 1))
        self.assertEqual(rows[1]["universe_positives"], 2)
        self.assertEqual(rows[2]["universe_positives"], 3)
        csv_text, json_text = serialize_pair(rows)
        self.assertEqual(len(csv_text.splitlines()), 4)
        self.assertEqual(len(json.loads(json_text)), 3)

    def test_decimal_threshold_not_rounded(self):
        rows = build_from_rows(self.universe, self.selected)
        self.assertEqual(rows[0]["universe_positives"], 2)

    def test_duplicate_universe_key_rejected(self):
        with self.assertRaises(AssertionError):
            build_from_rows(self.universe + [self.universe[0]], self.selected)

    def test_duplicate_selected_key_rejected(self):
        with self.assertRaises(AssertionError):
            build_from_rows(self.universe, self.selected + [self.selected[0]])

    def test_selected_outside_universe_rejected(self):
        with self.assertRaises(AssertionError):
            build_from_rows(self.universe, [row("Z", 6, 11, 21)])

    def test_selected_label_mismatch_rejected(self):
        bad = [dict(self.universe[0], FUT3_HIGH_PCT="10")]
        with self.assertRaises(AssertionError):
            build_from_rows(self.universe, bad)

    def test_selected_missing_label_rejected(self):
        bad = [dict(self.universe[0], FUT1_HIGH_PCT="")]
        with self.assertRaises(AssertionError):
            build_from_rows(self.universe, bad)

    def test_zero_selected_and_zero_positive_are_safe(self):
        rows = build_from_rows([row("X", 1, 2, 3)], [])
        self.assertIsNone(rows[0]["precision"])
        self.assertIsNone(rows[0]["recall"])


if __name__ == "__main__":
    unittest.main()
