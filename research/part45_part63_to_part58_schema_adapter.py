"""Offline adapter: Part-63 row-array JSON -> Part-58 nested metric-map contract."""
from __future__ import annotations
import argparse, json
from pathlib import Path

METRICS = ("precision", "recall", "base_rate")
TARGETS = ("T5_H1", "T10_H3", "T20_H5")
COUNTS = ("universe_rows", "valid_label_rows", "censored_unknown_rows",
          "universe_positives", "selected_rows", "tp", "fp", "fn")

def adapt(source: Path, destination: Path) -> dict:
    rows = json.loads(source.read_text(encoding="utf-8"))
    if not isinstance(rows, list) or len(rows) != 3:
        raise ValueError("expected exactly three target rows")
    by_target = {}
    for row in rows:
        if not isinstance(row, dict) or row.get("target") not in TARGETS:
            raise ValueError("unexpected target row")
        target = row["target"]
        if target in by_target:
            raise ValueError(f"duplicate target: {target}")
        by_target[target] = row
    if set(by_target) != set(TARGETS):
        raise ValueError("missing target")
    output = {metric: {} for metric in METRICS}
    output["eligible_universe_metric_audit"] = {}
    for target in TARGETS:
        row = by_target[target]
        for metric in METRICS:
            value = row.get(metric)
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                raise ValueError(f"invalid {metric}: {target}")
            output[metric][target] = value
        for field in COUNTS:
            value = row.get(field)
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                raise ValueError(f"invalid count {field}: {target}")
        if row["valid_label_rows"] + row["censored_unknown_rows"] != row["universe_rows"]:
            raise ValueError(f"valid+censored mismatch: {target}")
        if row["tp"] + row["fp"] != row["selected_rows"]:
            raise ValueError(f"TP+FP mismatch: {target}")
        if row["tp"] + row["fn"] != row["universe_positives"]:
            raise ValueError(f"TP+FN mismatch: {target}")
        output["eligible_universe_metric_audit"][target] = {
            field: row[field] for field in COUNTS
        }
    destination.write_text(
        json.dumps(output, sort_keys=True, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    return output

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    adapt(args.source, args.destination)

if __name__ == "__main__":
    main()
