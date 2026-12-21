"""Research-only tests for eligible-vs-raw metric population contract."""
import unittest
from research.part58_metric_population_contract import build_eligible_metric_rows


class EligiblePopulationContractTest(unittest.TestCase):
    def setUp(self):
        self.universe = [
            {"CUT_OFF":"2026-12-01","SYMBOL":"A","FUT1_HIGH_PCT":"6","FUT3_HIGH_PCT":"12","FUT5_HIGH_PCT":"25"},
            {"CUT_OFF":"2026-12-01","SYMBOL":"B","FUT1_HIGH_PCT":"4","FUT3_HIGH_PCT":"8","FUT5_HIGH_PCT":"19.999999999999999"},
            {"CUT_OFF":"2026-12-01","SYMBOL":"C","FUT1_HIGH_PCT":"","FUT3_HIGH_PCT":"15","FUT5_HIGH_PCT":"21"},
        ]
        self.selected = [self.universe[0], self.universe[1]]

    def test_eligible_denominators_and_unknown_censoring(self):
        h1 = build_eligible_metric_rows(self.universe, self.selected)[0]
        self.assertEqual((h1["universe_rows"],h1["valid_label_rows"],h1["censored_unknown_rows"]),(3,2,1))
        self.assertEqual((h1["universe_positives"],h1["tp"],h1["fp"],h1["fn"]),(1,1,1,0))
        self.assertAlmostEqual(h1["recall"],1.0)
        self.assertAlmostEqual(h1["base_rate"],0.5)

    def test_decimal_boundary_does_not_round_below_threshold_up(self):
        rows = build_eligible_metric_rows(self.universe, self.selected)
        self.assertEqual(rows[2]["universe_positives"],2)

    def test_rejects_selected_key_outside_universe(self):
        with self.assertRaises(ValueError):
            build_eligible_metric_rows(self.universe,[dict(self.selected[0],SYMBOL="OUTSIDE")])

    def test_rejects_duplicate_universe_key(self):
        with self.assertRaises(ValueError):
            build_eligible_metric_rows(self.universe+[dict(self.universe[0])],self.selected)

    def test_rejects_selected_unknown_label(self):
        with self.assertRaises(ValueError):
            build_eligible_metric_rows(self.universe,[dict(self.selected[0],FUT1_HIGH_PCT="")])

    def test_rejects_selected_outcome_drift(self):
        bad=[dict(self.selected[0]),dict(self.selected[1],FUT1_HIGH_PCT="6")]
        with self.assertRaises(ValueError):
            build_eligible_metric_rows(self.universe,bad)


if __name__ == "__main__":
    unittest.main()
