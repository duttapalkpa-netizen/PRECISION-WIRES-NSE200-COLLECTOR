"""Part-61 downstream metric schema and artifact-retention contract tests.

Tiny fixtures only. No market data, NSE access, workflow dispatch, or production imports.
"""
import csv
import io
import json
import unittest
from pathlib import Path

from research.part41_producer_metrics_boundary import (
    build_corrected_metric_payload,
    merge_corrected_metrics,
)

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "prospective_watchlist_tracking.yml"
EXPECTED_ARTIFACTS = (
    "outputs/backtest/walk_forward_metrics.json",
    "outputs/backtest/walk_forward_eligible_universe_metrics.csv",
    "outputs/backtest/walk_forward_eligible_universe_metrics.json",
)


def row(symbol, h1, h3, h5, cutoff="2026-01-01"):
    return {"CUT_OFF": cutoff, "SYMBOL": symbol, "FUT1_HIGH_PCT": h1,
            "FUT3_HIGH_PCT": h3, "FUT5_HIGH_PCT": h5}


class Part61SidecarArtifactContractTests(unittest.TestCase):
    def setUp(self):
        self.universe = [
            row("A", "6", "11", "21"),
            row("B", "4", "12", "19"),
            row("C", "", "8", "25"),
            row("D", "5", "9", "20"),
        ]
        self.selected = [self.universe[0], self.universe[1]]
        self.workflow_text = WORKFLOW.read_text(encoding="utf-8")

    def test_primary_and_both_sidecars_are_retained(self):
        upload_section = self.workflow_text.split("- name: Upload prospective audit report", 1)[1]
        for artifact in EXPECTED_ARTIFACTS:
            with self.subTest(artifact=artifact):
                self.assertIn(artifact, upload_section)

    def test_upload_step_remains_warn_only_and_always_runs(self):
        upload_section = self.workflow_text.split("- name: Upload prospective audit report", 1)[1]
        self.assertIn("if: always()", upload_section)
        self.assertIn("if-no-files-found: warn", upload_section)

    def test_legacy_metric_fields_and_unrelated_metadata_are_preserved(self):
        old = {
            "engine": "research-only",
            "sessions_tested": 100,
            "precision": {"legacy": 0.1},
            "recall": {"legacy": 0.2},
            "base_rate": {"legacy": 0.3},
            "lift": {"legacy": 1.0},
            "state_metrics": {"S1": {"n": 50}},
        }
        merged, _, _ = merge_corrected_metrics(old, self.universe, self.selected)
        for key in ("engine", "sessions_tested", "state_metrics"):
            self.assertEqual(merged[key], old[key])
        for key in ("precision", "recall", "base_rate", "lift"):
            self.assertEqual(set(merged[key]), {"T5_H1", "T10_H3", "T20_H5"})
        self.assertEqual(
            merged["eligible_universe_metric_audit"]["population"],
            "CANONICAL_ELIGIBLE_UNIVERSE",
        )

    def test_csv_and_json_sidecars_have_same_three_target_rows(self):
        payload, csv_text, json_text = build_corrected_metric_payload(
            self.universe, self.selected
        )
        csv_rows = list(csv.DictReader(io.StringIO(csv_text)))
        json_rows = json.loads(json_text)
        self.assertEqual(len(csv_rows), 3)
        self.assertEqual(len(json_rows), 3)
        self.assertEqual([r["target"] for r in json_rows],
                         ["T5_H1", "T10_H3", "T20_H5"])
        self.assertEqual(json_rows, payload["eligible_universe_metrics"])
        self.assertEqual([r["target"] for r in csv_rows],
                         ["T5_H1", "T10_H3", "T20_H5"])

    def test_censored_labels_remain_unknown_not_negative(self):
        payload, _, _ = build_corrected_metric_payload(self.universe, self.selected)
        first = payload["eligible_universe_metrics"][0]
        self.assertEqual(first["universe_rows"], 4)
        self.assertEqual(first["valid_label_rows"], 3)
        self.assertEqual(first["censored_unknown_rows"], 1)
        self.assertEqual(payload["censored_label_policy"], "UNKNOWN_NOT_NEGATIVE")

    def test_nonfinite_or_inconsistent_selected_labels_fail_closed(self):
        bad = [dict(self.universe[0], FUT1_HIGH_PCT="NaN")]
        with self.assertRaises(AssertionError):
            build_corrected_metric_payload(self.universe, bad)
        bad = [dict(self.universe[0], FUT3_HIGH_PCT="10")]
        with self.assertRaises(AssertionError):
            build_corrected_metric_payload(self.universe, bad)


if __name__ == "__main__":
    unittest.main()
