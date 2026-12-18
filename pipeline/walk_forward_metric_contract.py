"""Research-branch metric contract for walk-forward eligible-universe outputs.

Counts are computed from the exported eligible universe and selected prediction
rows only. Decimal(str(token)) preserves the CSV token's threshold semantics.
This module does not modify ranking, candidate selection, features, or engines.
"""
from __future__ import annotations
import csv
import io
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

TARGETS = ((1, 5, "T5_H1"), (3, 10, "T10_H3"), (5, 20, "T20_H5"))

def _read(path):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError(f"empty input: {path}")
    return rows

def _number(token, key):
    if token is None or token.strip() == "":
        return None
    try:
        value = Decimal(token.strip())
    except (InvalidOperation, AttributeError):
        raise ValueError(f"invalid numeric token for {key}: {token!r}")
    if not value.is_finite():
        raise ValueError(f"non-finite numeric token for {key}: {token!r}")
    return value

def build_target_metrics(universe_rows, selected_rows):
    """Return one canonical list of target metrics from actual exported CSV rows."""
    ukeys = [(r.get("CUT_OFF", ""), r.get("SYMBOL", "")) for r in universe_rows]
    skeys = [(r.get("CUT_OFF", ""), r.get("SYMBOL", "")) for r in selected_rows]
    if any(not d or not s for d, s in ukeys + skeys):
        raise AssertionError("blank CUT_OFF+SYMBOL key")
    if len(ukeys) != len(set(ukeys)):
        raise AssertionError("duplicate eligible-universe key")
    if len(skeys) != len(set(skeys)):
        raise AssertionError("duplicate selected key")
    u_by_key = dict(zip(ukeys, universe_rows))
    if not set(skeys).issubset(u_by_key):
        raise AssertionError("selected key is outside exported eligible universe")

    out = []
    for h, threshold, target in TARGETS:
        col = f"FUT{h}_HIGH_PCT"
        universe_values = [_number(r.get(col), (r.get("CUT_OFF"), r.get("SYMBOL"), col)) for r in universe_rows]
        selected_values = [_number(r.get(col), (r.get("CUT_OFF"), r.get("SYMBOL"), col)) for r in selected_rows]
        # A selected row must carry exactly the same label token/value as its universe row.
        for key, selected_value in zip(skeys, selected_values):
            universe_value = _number(u_by_key[key].get(col), (key, col))
            if selected_value != universe_value:
                raise AssertionError(f"selected/universe label mismatch: {key} {col}")

        valid = [v for v in universe_values if v is not None]
        selected_valid = [v for v in selected_values if v is not None]
        censored = len(universe_values) - len(valid)
        selected_censored = len(selected_values) - len(selected_valid)
        positives = sum(v >= Decimal(threshold) for v in valid)
        tp = sum(v >= Decimal(threshold) for v in selected_valid)
        fp = len(selected_valid) - tp
        fn = positives - tp
        if fn < 0:
            raise AssertionError(f"selected TP exceeds eligible positives for {target}")
        if tp + fp != len(selected_valid):
            raise AssertionError(f"TP+FP identity failed for {target}")
        if tp + fn != positives:
            raise AssertionError(f"TP+FN identity failed for {target}")
        if len(valid) + censored != len(universe_rows):
            raise AssertionError(f"valid+censored identity failed for {target}")
        precision = tp / len(selected_valid) if selected_valid else None
        recall = tp / positives if positives else None
        base_rate = positives / len(valid) if valid else None
        lift = precision / base_rate if precision is not None and base_rate else None
        out.append({
            "target": target, "horizon_sessions": h, "threshold_pct": threshold,
            "universe_rows": len(universe_rows), "valid_label_rows": len(valid),
            "censored_unknown_rows": censored, "universe_positives": positives,
            "selected_rows": len(selected_rows), "selected_valid_rows": len(selected_valid),
            "selected_censored_unknown_rows": selected_censored,
            "tp": tp, "fp": fp, "fn": fn,
            "precision": precision, "recall": recall, "base_rate": base_rate, "lift": lift,
        })
    return out

def metrics_from_target_rows(rows):
    """Map the canonical rows into the legacy JSON metric keys without changing definitions."""
    return {
        "precision": {r["target"]: r["precision"] for r in rows},
        "recall": {r["target"]: r["recall"] for r in rows},
        "base_rate": {r["target"]: r["base_rate"] for r in rows},
        "lift": {r["target"]: r["lift"] for r in rows},
        "target_metrics": rows,
    }

def build_from_artifact_dir(directory):
    directory = Path(directory)
    base = directory / "outputs" / "backtest"
    return build_target_metrics(
        _read(base / "walk_forward_universe_probabilities.csv"),
        _read(base / "walk_forward_predictions.csv"),
    )

def assert_target_metrics_roundtrip(rows):
    """Prove CSV and JSON representations preserve the same canonical rows."""
    if len(rows) != 3 or len({r["target"] for r in rows}) != 3:
        raise AssertionError("expected exactly three unique target rows")
    fields = list(rows[0].keys())
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\\n")
    writer.writeheader()
    writer.writerows(rows)
    csv_rows = list(csv.DictReader(io.StringIO(stream.getvalue())))
    json_rows = json.loads(json.dumps(rows, allow_nan=False))
    if len(csv_rows) != len(json_rows):
        raise AssertionError("CSV/JSON target row count mismatch")
    for expected, csv_row, json_row in zip(rows, csv_rows, json_rows):
        for key in fields:
            value = expected[key]
            if isinstance(value, float):
                if csv_row[key] == "" or abs(float(csv_row[key]) - value) > 1e-12 or abs(json_row[key] - value) > 1e-12:
                    raise AssertionError(f"CSV/JSON numeric parity mismatch: {key}")
            elif str(value) != csv_row[key] or value != json_row[key]:
                raise AssertionError(f"CSV/JSON field parity mismatch: {key}")
    return True
