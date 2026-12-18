"""Research-only shared eligible-universe metric producer.

Uses the same immutable target rows for JSON and CSV. Decimal(str(value))
preserves the shortest round-trip representation of source floats (including
19.999999999999996); missing labels remain censored UNKNOWN, never negatives.
"""
from __future__ import annotations

import csv
import io
import json
from decimal import Decimal, InvalidOperation

TARGETS = ((1, 5, "T5_H1"), (3, 10, "T10_H3"), (5, 20, "T20_H5"))
FIELDS = (
    "target", "threshold_pct", "horizon_sessions", "universe_rows",
    "valid_label_rows", "censored_unknown_rows", "universe_positives",
    "selected_rows", "tp", "fp", "fn", "precision", "recall",
    "base_rate", "lift",
)


def _decimal(value):
    if value is None or value == "":
        return None
    try:
        result = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        return None
    return result if result.is_finite() else None


def build_eligible_metric_rows(universe_records, selected_records):
    """Compute target metrics solely from the exported-eligible universe."""
    universe = list(universe_records)
    selected = list(selected_records)
    for label, records in (("universe", universe), ("selected", selected)):
        keys = [(str(r.get("CUT_OFF")), str(r.get("SYMBOL"))) for r in records]
        if any(not a or a == "None" or not b or b == "None" for a, b in keys):
            raise AssertionError(f"{label}: blank CUT_OFF+SYMBOL key")
        if len(keys) != len(set(keys)):
            raise AssertionError(f"{label}: duplicate CUT_OFF+SYMBOL key")

    by_key = {(str(r["CUT_OFF"]), str(r["SYMBOL"])): r for r in universe}
    selected_keys = {(str(r["CUT_OFF"]), str(r["SYMBOL"])): r for r in selected}
    missing = set(selected_keys) - set(by_key)
    if missing:
        raise AssertionError(f"selected keys absent from eligible universe: {len(missing)}")

    rows = []
    for horizon, threshold, target in TARGETS:
        column = f"FUT{horizon}_HIGH_PCT"
        cutoff = Decimal(threshold)
        universe_values = [_decimal(r.get(column)) for r in universe]
        selected_values = []
        for key, record in selected_keys.items():
            value = _decimal(record.get(column))
            if value is None:
                raise AssertionError(f"selected outcome is censored/invalid for {target}: {key}")
            source_value = _decimal(by_key[key].get(column))
            if value != source_value:
                raise AssertionError(f"selected/universe label mismatch for {target}: {key}")
            selected_values.append(value)

        valid = [v for v in universe_values if v is not None]
        censored = len(universe_values) - len(valid)
        positives = sum(v >= cutoff for v in valid)
        tp = sum(v >= cutoff for v in selected_values)
        selected_count = len(selected_values)
        fp = selected_count - tp
        fn = positives - tp
        if fn < 0:
            raise AssertionError(f"selected hits exceed eligible positives for {target}")
        precision = tp / selected_count if selected_count else None
        recall = tp / positives if positives else None
        base_rate = positives / len(valid) if valid else None
        lift = precision / base_rate if precision is not None and base_rate else None
        row = {
            "target": target, "threshold_pct": threshold,
            "horizon_sessions": horizon, "universe_rows": len(universe),
            "valid_label_rows": len(valid), "censored_unknown_rows": censored,
            "universe_positives": positives, "selected_rows": selected_count,
            "tp": tp, "fp": fp, "fn": fn, "precision": precision,
            "recall": recall, "base_rate": base_rate, "lift": lift,
        }
        assert row["valid_label_rows"] + row["censored_unknown_rows"] == row["universe_rows"]
        assert row["tp"] + row["fp"] == row["selected_rows"]
        assert row["tp"] + row["fn"] == row["universe_positives"]
        rows.append(row)
    return rows


def serialize_metric_pair(rows):
    """Serialize the same canonical metric rows; no metric is recomputed."""
    csv_buffer = io.StringIO(newline="")
    writer = csv.DictWriter(csv_buffer, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    json_text = json.dumps(rows, sort_keys=True, allow_nan=False)
    csv_rows = list(csv.DictReader(io.StringIO(csv_buffer.getvalue())))
    json_rows = json.loads(json_text)
    if len(csv_rows) != len(json_rows) or len(rows) != len(json_rows):
        raise AssertionError("JSON/CSV metric row-count mismatch")
    for expected, csv_row, json_row in zip(rows, csv_rows, json_rows):
        for field in FIELDS[:11]:
            if str(expected[field]) != csv_row[field] or expected[field] != json_row[field]:
                raise AssertionError(f"JSON/CSV integer parity mismatch: {field}")
        for field in FIELDS[11:]:
            left = None if expected[field] is None else float(expected[field])
            csv_value = None if csv_row[field] == "" else float(csv_row[field])
            if left != csv_value or left != json_row[field]:
                raise AssertionError(f"JSON/CSV numeric parity mismatch: {field}")
    return csv_buffer.getvalue(), json_text
