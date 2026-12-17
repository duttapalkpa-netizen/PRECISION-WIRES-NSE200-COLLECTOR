"""Research-only metric contract; deliberately not imported by production selector/backtest."""
from __future__ import annotations
import csv
import io
import json
from math import isclose

FIELDS = (
    "target", "universe_rows", "valid_label_rows", "censored_unknown_rows",
    "universe_positives", "selected_rows", "tp", "fp", "fn",
    "precision", "recall", "base_rate",
)

def build_metric_rows(records):
    """Build canonical target metrics from independently audited integer counts."""
    rows = []
    for item in records:
        r = {k: item[k] for k in (
            "target", "universe_rows", "valid_label_rows", "censored_unknown_rows",
            "universe_positives", "selected_rows", "tp", "fp", "fn"
        )}
        assert r["valid_label_rows"] + r["censored_unknown_rows"] == r["universe_rows"], r
        assert r["tp"] + r["fp"] == r["selected_rows"], r
        assert r["tp"] + r["fn"] == r["universe_positives"], r
        assert r["universe_positives"] <= r["valid_label_rows"], r
        assert min(r[k] for k in FIELDS[1:9]) >= 0, r
        r["precision"] = r["tp"] / r["selected_rows"] if r["selected_rows"] else None
        r["recall"] = r["tp"] / r["universe_positives"] if r["universe_positives"] else None
        r["base_rate"] = r["universe_positives"] / r["valid_label_rows"] if r["valid_label_rows"] else None
        rows.append(r)
    if len({r["target"] for r in rows}) != len(rows):
        raise AssertionError("duplicate target")
    return rows

def serialize_pair(rows):
    """Serialize the same canonical rows to CSV and JSON; never recompute metrics."""
    csv_buf = io.StringIO(newline="")
    writer = csv.DictWriter(csv_buf, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    json_text = json.dumps(rows, sort_keys=True, separators=(",", ":"), allow_nan=False)
    csv_rows = list(csv.DictReader(io.StringIO(csv_buf.getvalue())))
    json_rows = json.loads(json_text)
    for expected, c_row, j_row in zip(rows, csv_rows, json_rows):
        for key in FIELDS[:9]:
            assert str(expected[key]) == str(c_row[key]), (key, expected, c_row)
            assert expected[key] == j_row[key], (key, expected, j_row)
        for key in FIELDS[9:]:
            assert isclose(float(c_row[key]), float(j_row[key]), rel_tol=1e-12, abs_tol=1e-12)
        assert len(csv_rows) == len(json_rows) == len(rows)
    return csv_buf.getvalue(), json_text
