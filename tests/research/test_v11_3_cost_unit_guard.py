import unittest
from pipeline.v11_3_cost_aware_backtest import (
    COST_PCT_POINTS, COST_UNIT, validate_cost_pct_points,
)

class CostUnitGuardTests(unittest.TestCase):
    def test_default_cost_is_explicit_percentage_points(self):
        self.assertEqual(COST_PCT_POINTS, 0.22)
        self.assertEqual(COST_UNIT, "PERCENTAGE_POINTS")
        self.assertEqual(validate_cost_pct_points(COST_PCT_POINTS), 0.22)

    def test_fraction_looking_value_is_not_silently_rescaled(self):
        self.assertEqual(validate_cost_pct_points(0.0022), 0.0022)

    def test_zero_cost_is_valid(self):
        self.assertEqual(validate_cost_pct_points(0), 0.0)

    def test_negative_cost_rejected(self):
        with self.assertRaisesRegex(ValueError, "percentage-point"):
            validate_cost_pct_points(-0.01)

    def test_nan_rejected(self):
        with self.assertRaisesRegex(ValueError, "percentage-point"):
            validate_cost_pct_points(float("nan"))

    def test_infinity_rejected(self):
        with self.assertRaisesRegex(ValueError, "percentage-point"):
            validate_cost_pct_points(float("inf"))

    def test_boolean_rejected(self):
        with self.assertRaisesRegex(ValueError, "percentage-point"):
            validate_cost_pct_points(True)

    def test_non_numeric_rejected(self):
        with self.assertRaisesRegex(ValueError, "percentage-point"):
            validate_cost_pct_points("0.22 percent")

if __name__ == "__main__":
    unittest.main()
