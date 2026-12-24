"""Research-only row-level eligible-universe metric adapter.

Consumes already-authorized/exported universe and selected rows. It performs no
collection, model fitting, ranking, NSE access, or production imports.
"""
from __future__ import annotations

import csv
import io
import json
from decimal import Decimal, InvalidOperation

TARGETS = ((1, Decimal("5"), "T5_H1"), (3, Decimal("10"), "T10_H3"),
           (5, Decimal("20"), "T20_H5"))
FIELDS = ("target", "horizon_sessions", "threshold_pct", "universe_rows",
          "valid_label_rows", "censored_unknown_rows", "universe_positives",
          "selected_rows", "tp", "fp", "fn", "precision", "recall", "base_rate")


def _key(row):
    cutoff, symbol = row.get("CUT_OFF"), row.get("SYMBOL")
    if not cutoff or not symbol:
        raise AssertionError("blank CUT_OFF+SYMBOL key")
    return (str(cutoff), str(symbol))


def _decimal(value):
    if value is None or value == "":
        return None
    try:
        result = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        raise AssertionError(f"invalid numeric label: {value!r}")
    if not result.is_finite():
        raise AssertionError(f"non-finite numeric label: {value!r}")
    return result


def _index(rows, name):
    result = {}
    for row in rows:
        key = _key(row)
        if key in result:
            raise AssertionError(f"{name}: duplicate key {key}")
        result[key] = row
    return result


def build_from_rows(universe_rows, selected_rows):
    """Build metrics from one canonical row-level eligible population.

    A missing/blank forward label is censored UNKNOWN, never a negative.
    Selected records must be exact key+label subsets of the eligible universe.
    """
    universe = _index(universe_rows, "universe")
    selected = _index(selected_rows, "selected")
    extra = set(selected) - set(universe)
    if extra:
        raise AssertionError(f"selected keys outside eligible universe: {len(extra)}")

    output = []
    for horizon, threshold, target in TARGETS:
        column = f"FUT{horizon}_HIGH_PCT"
        values = {key: _decimal(row.get(column)) for key, row in universe.items()}
        for key, row in selected.items():
            selected_label = _decimal(row.get(column))
            if selected_label is None or values[key] is None:
                raise AssertionError(f"selected label missing for {key} {column}")
            if selected_label != values[key]:
                raise AssertionError(f"selected/universe label mismatch for {key} {column}")

        valid = [v for v in values.values() if v is not None]
        positives = sum(v >= threshold for v in valid)
        tp = sum(values[key] is not None and values[key] >= threshold for key in selected)
        n_selected = len(selected)
        fp = n_selected - tp
        fn = positives - tp
        if fn < 0:
            raise AssertionError(f"selected true positives exceed universe positives: {target}")
        n_valid, n_universe = len(valid), len(universe)
        output.append({
            "target": target, "horizon_sessions": horizon,
            "threshold_pct": int(threshold), "universe_rows": n_universe,
            "valid_label_rows": n_valid,
            "censored_unknown_rows": n_universe - n_valid,
            "universe_positives": positives, "selected_rows": n_selected,
            "tp": tp, "fp": fp, "fn": fn,
            "precision": tp / n_selected if n_selected else None,
            "recall": tp / positives if positives else None,
            "base_rate": positives / n_valid if n_valid else None,
        })
    return output


def serialize_pair(rows):
    """Serialize the exact same metric rows; no metric recomputation."""
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    json_text = json.dumps(rows, sort_keys=True, separators=(",", ":"), allow_nan=False)
    csv_rows = list(csv.DictReader(io.StringIO(buf.getvalue())))
    json_rows = json.loads(json_text)
    if len(csv_rows) != len(rows) or len(json_rows) != len(rows):
        raise AssertionError("CSV/JSON row-count mismatch")
    for expected, csv_row, json_row in zip(rows, csv_rows, json_rows):
        for field in FIELDS[:11]:
            if str(expected[field]) != str(csv_row[field]) or expected[field] != json_row[field]:
                raise AssertionError(f"serialization mismatch: {field}")
        for field in FIELDS[11:]:
            parsed = None if csv_row[field] == "" else float(csv_row[field])
            value = json_row[field]
            if parsed != value and not (parsed is not None and value is not None and abs(parsed-value) <= 1e-15):
                raise AssertionError(f"serialization mismatch: {field}")
    return buf.getvalue(), json_text
