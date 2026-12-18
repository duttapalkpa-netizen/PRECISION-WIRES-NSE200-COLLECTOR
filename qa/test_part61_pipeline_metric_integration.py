"""Part-61 branch-only tests for pandas-to-Decimal integration."""
import io
import unittest
from decimal import Decimal
from pathlib import Path

import pandas as pd

from research.part59_eligible_metric_table import _decimal


ROOT = Path(__file__).resolve().parents[1]
PIPELINE = (ROOT / "pipeline" / "walk_forward_backtest.py").read_text(encoding="utf-8")


class PipelineMetricIntegrationTests(unittest.TestCase):
    def test_round_trip_parser_preserves_exact_below_threshold_value(self):
        source = "FUT5_HIGH_PCT\\n19.999999999999996\\n"
        default_value = pd.read_csv(io.StringIO(source)).iloc[0, 0]
        exact_value = pd.read_csv(
            io.StringIO(source), float_precision="round_trip"
        ).iloc[0, 0]
        self.assertEqual(str(default_value), "20.0")
        self.assertEqual(str(exact_value), "19.999999999999996")
        self.assertLess(_decimal(exact_value), Decimal("20"))

    def test_pipeline_uses_round_trip_float_parser(self):
        self.assertIn(
            'pd.read_csv(SRC,parse_dates=["DATE"],float_precision="round_trip")',
            PIPELINE,
        )

    def test_json_sidecar_uses_real_newline(self):
        self.assertIn('eligible_metric_json + "\\n"', PIPELINE)
        self.assertNotIn('eligible_metric_json + "\\\\n"', PIPELINE)


if __name__ == "__main__":
    unittest.main()
