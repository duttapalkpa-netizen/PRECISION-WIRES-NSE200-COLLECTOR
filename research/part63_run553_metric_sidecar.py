"""Part-63 research-only Run #553 metric sidecar.
Builds corrected CSV and JSON from one immutable Decimal-audited metric table.
Does not import or modify the production selector/backtest.
"""
from __future__ import annotations
import argparse, csv, hashlib, json
from decimal import Decimal, InvalidOperation
from pathlib import Path

TARGETS = ((1, 5, "T5_H1"), (3, 10, "T10_H3"), (5, 20, "T20_H5"))
FIELDS = (
    "target", "horizon_sessions", "threshold_pct", "universe_rows",
    "valid_label_rows", "censored_unknown_rows", "universe_positives",
    "selected_rows", "tp", "fp", "fn", "precision", "recall", "base_rate",
)

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def read_rows(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError(f"empty CSV: {path}")
    return rows

def decimal_or_none(value):
    if value is None or value.strip() == "":
        return None
    try:
        value = Decimal(value)
    except (InvalidOperation, AttributeError):
        raise ValueError(f"invalid decimal token: {value!r}")
    if not value.is_finite():
        raise ValueError(f"non-finite decimal token: {value!r}")
    return value

def build_rows(universe, predictions):
    ukeys = [(r.get("CUT_OFF"), r.get("SYMBOL")) for r in universe]
    pkeys = [(r.get("CUT_OFF"), r.get("SYMBOL")) for r in predictions]
    if any(not d or not s for d, s in ukeys + pkeys):
        raise AssertionError("blank CUT_OFF+SYMBOL key")
    if len(ukeys) != len(set(ukeys)) or len(pkeys) != len(set(pkeys)):
        raise AssertionError("duplicate CUT_OFF+SYMBOL key")
    u_by_key = dict(zip(ukeys, universe))
    if set(pkeys) - set(ukeys):
        raise AssertionError("selected key absent from eligible universe")
    for _, _, target in TARGETS:
        h = next(x[0] for x in TARGETS if x[2] == target)
        col = f"FUT{h}_HIGH_PCT"
        for key, p in zip(pkeys, predictions):
            pv, uv = decimal_or_none(p.get(col)), decimal_or_none(u_by_key[key].get(col))
            if pv is None or uv is None or pv != uv:
                raise AssertionError(f"selected/universe label mismatch: {key} {col}")
    result = []
    for h, threshold, target in TARGETS:
        col, cut = f"FUT{h}_HIGH_PCT", Decimal(threshold)
        vals = [decimal_or_none(r.get(col)) for r in universe]
        valid = [v for v in vals if v is not None]
        censored = len(vals) - len(valid)
        if h != 1 and censored:
            raise AssertionError(f"unexpected censoring for {target}: {censored}")
        positives = sum(v >= cut for v in valid)
        selected_vals = [decimal_or_none(r.get(col)) for r in predictions]
        tp = sum(v >= cut for v in selected_vals)
        selected, fp, fn = len(selected_vals), len(selected_vals) - tp, positives - tp
        if fn < 0 or tp + fp != selected or tp + fn != positives:
            raise AssertionError(f"count contract failed for {target}")
        row = {
            "target": target, "horizon_sessions": h, "threshold_pct": threshold,
            "universe_rows": len(universe), "valid_label_rows": len(valid),
            "censored_unknown_rows": censored, "universe_positives": positives,
            "selected_rows": selected, "tp": tp, "fp": fp, "fn": fn,
            "precision": tp / selected if selected else None,
            "recall": tp / positives if positives else None,
            "base_rate": positives / len(valid) if valid else None,
        }
        if row["valid_label_rows"] + row["censored_unknown_rows"] != row["universe_rows"]:
            raise AssertionError(f"valid+censored contract failed for {target}")
        result.append(row)
    return result

def serialize_pair(rows):
    if len(rows) != 3 or len({r["target"] for r in rows}) != 3:
        raise AssertionError("expected exactly three unique target rows")
    import io
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=FIELDS, lineterminator="\n")
    w.writeheader(); w.writerows(rows)
    csv_text = buf.getvalue()
    json_text = json.dumps(rows, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n"
    parsed_csv = list(csv.DictReader(io.StringIO(csv_text)))
    parsed_json = json.loads(json_text)
    if len(parsed_csv) != len(parsed_json) or len(parsed_csv) != len(rows):
        raise AssertionError("CSV/JSON row-count mismatch")
    for expected, c, j in zip(rows, parsed_csv, parsed_json):
        for key in FIELDS:
            if key in ("precision", "recall", "base_rate"):
                if (c[key] == "") != (j[key] is None):
                    raise AssertionError(f"null mismatch: {key}")
                if j[key] is not None and float(c[key]) != j[key]:
                    raise AssertionError(f"numeric serialization mismatch: {key}")
            elif str(expected[key]) != c[key] or expected[key] != j[key]:
                raise AssertionError(f"field parity mismatch: {key}")
    return csv_text, json_text

def run(universe_path, predictions_path, original_json_path, out_dir):
    universe_path, predictions_path, original_json_path = map(Path, (universe_path, predictions_path, original_json_path))
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    universe, predictions = read_rows(universe_path), read_rows(predictions_path)
    original = json.loads(original_json_path.read_text(encoding="utf-8"))
    rows = build_rows(universe, predictions)
    csv_text, json_text = serialize_pair(rows)
    (out_dir / "part63_run553_metric_sidecar.csv").write_text(csv_text, encoding="utf-8", newline="")
    (out_dir / "part63_run553_metric_sidecar.json").write_text(json_text, encoding="utf-8")
    comparisons = {}
    for metric in ("precision", "recall", "base_rate"):
        comparisons[metric] = {}
        for r in rows:
            prior = original.get(metric, {}).get(r["target"])
            fresh = r[metric]
            comparisons[metric][r["target"]] = (
                prior is not None and fresh is not None and abs(float(prior)-fresh) <= 1e-12
            )
    manifest = {
        "run_id": 50098090645, "artifact_id": 17138800063,
        "artifact_zip_sha256": "b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd",
        "inputs": {
            "universe_csv_sha256": sha256(universe_path),
            "predictions_csv_sha256": sha256(predictions_path),
            "original_metrics_json_sha256": sha256(original_json_path),
        },
        "coverage": {
            "universe_rows": len(universe),
            "unique_symbols": len({r["SYMBOL"] for r in universe}),
            "cutoffs": len({r["CUT_OFF"] for r in universe}),
            "selected_rows": len(predictions),
            "duplicate_keys": 0,
            "selected_key_join": f"{len(predictions)}/{len(predictions)}",
        },
        "original_json_parity": comparisons,
        "corrected_csv_json_exact_parity": "PASS",
        "targets": rows,
    }
    (out_dir / "part63_run553_metric_sidecar_manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--universe-csv", required=True, type=Path)
    ap.add_argument("--predictions-csv", required=True, type=Path)
    ap.add_argument("--metrics-json", required=True, type=Path)
    ap.add_argument("--out-dir", required=True, type=Path)
    a = ap.parse_args()
    print(json.dumps(run(a.universe_csv, a.predictions_csv, a.metrics_json, a.out_dir), indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
