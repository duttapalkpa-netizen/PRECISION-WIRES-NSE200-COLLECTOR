import unittest

from research.forward_labels import calculate_forward_labels


class ForwardLabelRegressionTests(unittest.TestCase):
    def setUp(self):
        self.sessions = [f"2026-01-0{i}" for i in range(1, 7)]
        closes = [100, 105, 103, 102, 101, 100]
        highs = [100, 106, 104, 103, 102, 101]
        self.rows = [
            {"SYMBOL": "AAA", "DATE": day, "CLOSE_PRICE": close, "HIGH_PRICE": high}
            for day, close, high in zip(self.sessions, closes, highs)
        ]

    def test_horizons_use_exact_forward_sessions_and_terminal_close(self):
        result = calculate_forward_labels(self.rows, self.sessions)
        first = result[0]
        self.assertTrue(first["MATURED_T1"])
        self.assertTrue(first["MATURED_T3"])
        self.assertTrue(first["MATURED_T5"])
        self.assertAlmostEqual(first["T1_HIGH_PCT"], 6.0)
        self.assertAlmostEqual(first["T3_HIGH_PCT"], 6.0)
        self.assertAlmostEqual(first["T3_CLOSE_PCT"], 2.0)
        self.assertEqual(first["T3_OUTCOME_LAST_DATE"], "2026-01-04")
        # The terminal close is Jan-04 (102), not max future close (105).
        self.assertNotAlmostEqual(first["T3_CLOSE_PCT"], 5.0)

    def test_incomplete_horizons_remain_immature(self):
        result = calculate_forward_labels(self.rows, self.sessions)
        last = result[-1]
        for horizon in (1, 3, 5):
            self.assertFalse(last[f"MATURED_T{horizon}"])
            self.assertIsNone(last[f"T{horizon}_HIGH_PCT"])
            self.assertIsNone(last[f"T{horizon}_CLOSE_PCT"])
            self.assertIsNone(last[f"T{horizon}_OUTCOME_LAST_DATE"])

    def test_missing_symbol_session_is_not_skipped(self):
        sparse = [row for row in self.rows if row["DATE"] != "2026-01-03"]
        result = calculate_forward_labels(sparse, self.sessions)
        first = result[0]
        self.assertFalse(first["MATURED_T3"])
        self.assertIsNone(first["T3_HIGH_PCT"])
        self.assertIsNone(first["T3_OUTCOME_LAST_DATE"])

    def test_non_session_price_row_fails_closed(self):
        rows = self.rows + [
            {"SYMBOL": "AAA", "DATE": "2026-01-07", "CLOSE_PRICE": 99, "HIGH_PRICE": 100}
        ]
        with self.assertRaisesRegex(ValueError, "non-session price row"):
            calculate_forward_labels(rows, self.sessions)

    def test_duplicate_symbol_date_fails_closed(self):
        rows = self.rows + [dict(self.rows[0])]
        with self.assertRaisesRegex(ValueError, "duplicate symbol/date"):
            calculate_forward_labels(rows, self.sessions)

    def test_bad_session_spine_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "strictly increasing"):
            calculate_forward_labels(self.rows, list(reversed(self.sessions)))


if __name__ == "__main__":
    unittest.main()
