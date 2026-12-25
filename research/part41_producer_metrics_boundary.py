"""Research-only corrected metric boundary for the V11.4 walk-forward producer.

This module is intentionally separate from pipeline/walk_forward_backtest.py.
It accepts the producer's already-built eligible universe and selected rows;
it performs no collection, ranking, model fitting, or production imports.
"""
from __future__ import annotations
import json
from pathlib import Path
from research.part31_eligible_universe_adapter import build_from_rows, serialize_pair

TARGET_KEYS = ("T5_H1", "T10_H3", "T20_H5")


def build_corrected_metric_payload(universe_rows, selected_rows):
    rows = build_from_rows(universe_rows, selected_rows)
    csv_text, json_text = serialize_pair(rows)
    by_target = {row["target"]: row for row in rows}
    payload = {
        "precision": {k: by_target[k]["precision"] for k in TARGET_KEYS},
        "recall": {k: by_target[k]["recall"] for k in TARGET_KEYS},
        "base_rate": {k: by_target[k]["base_rate"] for k in TARGET_KEYS},
        "lift": {
            k: (by_target[k]["precision"] / by_target[k]["base_rate"])
            if by_target[k]["precision"] is not None and by_target[k]["base_rate"] not in (None, 0)
            else None
            for k in TARGET_KEYS
        },
        "eligible_universe_metrics": rows,
        "metric_population": "CANONICAL_ELIGIBLE_UNIVERSE",
        "censored_label_policy": "UNKNOWN_NOT_NEGATIVE",
        "threshold_policy": "EXACT_DECIMAL_GREATER_THAN_OR_EQUAL",
    }
    # Ensure serialization remains one canonical table, not independently rebuilt tables.
    if json.loads(json_text) != rows:
        raise AssertionError("canonical JSON serialization mismatch")
    return payload, csv_text, json_text


def merge_corrected_metrics(existing_metrics, universe_rows, selected_rows):
    """Return a copy of producer metrics with only precision/recall/base_rate/lift replaced."""
    corrected, csv_text, json_text = build_corrected_metric_payload(universe_rows, selected_rows)
    result = dict(existing_metrics)
    for key in ("precision", "recall", "base_rate", "lift"):
        result[key] = corrected[key]
    result["eligible_universe_metric_audit"] = {
        "population": corrected["metric_population"],
        "censored_label_policy": corrected["censored_label_policy"],
        "threshold_policy": corrected["threshold_policy"],
        "targets": corrected["eligible_universe_metrics"],
    }
    return result, csv_text, json_text


def write_sidecars(metrics, csv_text, json_text, output_dir):
    """Write research sidecars only; caller chooses a non-production directory."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "walk_forward_metrics_corrected.json").write_text(json.dumps(metrics, indent=2, allow_nan=False) + "\n")
    (out / "eligible_universe_metrics.csv").write_text(csv_text)
    (out / "eligible_universe_metrics.json").write_text(json_text + "\n")
