"""Offline, research-only validator for Run #553 CSV/JSON artifact parity.
No network, NSE collection, model fitting, or production imports.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, math
from decimal import Decimal, InvalidOperation
from pathlib import Path

TARGETS = ((1, 5, "T5_H1"), (3, 10, "T10_H3"), (5, 20, "T20_H5"))

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def read_csv(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError(f"empty CSV: {path}")
    return rows

def num(value):
    if value is None or value == "":
        return None
    try:
        x = Decimal(value)
    except (InvalidOperation, TypeError):
        return None
    return x if x.is_finite() else None

def validate(universe_path: Path, predictions_path: Path, metrics_path: Path):
    universe, predictions = read_csv(universe_path), read_csv(predictions_path)
    with metrics_path.open("r", encoding="utf-8") as f:
        original = json.load(f)
    for label, rows in (("universe", universe), ("predictions", predictions)):
        keys = [(r.get("CUT_OFF"), r.get("SYMBOL")) for r in rows]
        if any(not a or not b for a, b in keys):
            raise AssertionError(f"{label}: blank composite key")
        if len(keys) != len(set(keys)):
            raise AssertionError(f"{label}: duplicate CUT_OFF+SYMBOL")
    u_by_key = {(r["CUT_OFF"], r["SYMBOL"]): r for r in universe}
    p_by_key = {(r["CUT_OFF"], r["SYMBOL"]): r for r in predictions}
    if set(p_by_key) - set(u_by_key):
        raise AssertionError(f"selected keys absent from universe: {len(set(p_by_key)-set(u_by_key))}")
    for h, _, _ in TARGETS:
        col = f"FUT{h}_HIGH_PCT"
        for key, p_row in p_by_key.items():
            pv, uv = num(p_row.get(col)), num(u_by_key[key].get(col))
            if pv is None or uv is None:
                raise AssertionError(f"selected label missing for {key} {col}")
            if pv != uv:
                raise AssertionError(f"selected/universe label mismatch for {key} {col}")
    results = []
    for h, threshold, target in TARGETS:
        col, cutoff = f"FUT{h}_HIGH_PCT", Decimal(str(threshold))
        values = [num(r.get(col)) for r in universe]
        valid = [v for v in values if v is not None]
        censored = len(values) - len(valid)
        if h > 1 and censored:
            raise AssertionError(f"unexpected censored labels for {target}: {censored}")
        positives = sum(v >= cutoff for v in valid)
        tp = sum(num(r.get(col)) is not None and num(r.get(col)) >= cutoff for r in predictions)
        selected, fp, fn = len(predictions), len(predictions) - tp, positives - tp
        if fn < 0:
            raise AssertionError(f"TP exceeds eligible positives for {target}")
        precision = tp / selected if selected else None
        recall = tp / positives if positives else None
        base_rate = positives / len(valid) if valid else None
        reported = {m: original.get(m, {}).get(target) for m in ("precision", "recall", "base_rate")}
        calculated = {"precision": precision, "recall": recall, "base_rate": base_rate}
        parity = {m: (reported[m] is not None and calculated[m] is not None and
                      math.isclose(float(reported[m]), calculated[m], rel_tol=0.0, abs_tol=1e-12))
                  for m in calculated}
        results.append({
            "target": target, "threshold_pct": threshold, "horizon_sessions": h,
            "universe_rows": len(universe), "valid_label_rows": len(valid),
            "censored_unknown_rows": censored, "universe_positives": positives,
            "selected_rows": selected, "tp": tp, "fp": fp, "fn": fn,
            "precision": precision, "recall": recall, "base_rate": base_rate,
            "original_json": reported, "original_json_parity": parity,
            "original_json_all_metrics_match": all(parity.values()),
        })
    return {
        "validator": "Part-58 Run553 offline artifact validator",
        "inputs": {"universe_csv_sha256": sha256(universe_path),
                   "predictions_csv_sha256": sha256(predictions_path),
                   "metrics_json_sha256": sha256(metrics_path)},
        "coverage": {"universe_rows": len(universe),
                     "universe_unique_symbols": len({r["SYMBOL"] for r in universe}),
                     "cutoffs": len({r["CUT_OFF"] for r in universe}),
                     "universe_duplicate_keys": 0, "prediction_rows": len(predictions),
                     "prediction_duplicate_keys": 0,
                     "selected_key_join": f"{len(predictions)}/{len(predictions)}",
                     "selected_label_mismatches": 0},
        "targets": results,
        "acceptance": {
            "raw_csv_structure_and_unique_keys": "PASS",
            "selected_key_and_label_join": "PASS",
            "h1_censoring_preserved": "PASS",
            "original_json_csv_metric_parity": "PASS" if all(r["original_json_all_metrics_match"] for r in results) else "FAIL_OPEN",
        },
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--universe-csv", required=True, type=Path)
    ap.add_argument("--predictions-csv", required=True, type=Path)
    ap.add_argument("--metrics-json", required=True, type=Path)
    ap.add_argument("--out-json", required=True, type=Path)
    ap.add_argument("--out-csv", required=True, type=Path)
    a = ap.parse_args()
    result = validate(a.universe_csv, a.predictions_csv, a.metrics_json)
    a.out_json.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    fields = list(result["targets"][0])
    with a.out_csv.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for row in result["targets"]:
            w.writerow({k: json.dumps(v, sort_keys=True) if isinstance(v, (dict, list)) else v for k, v in row.items()})
    print(json.dumps(result["acceptance"], sort_keys=True))

if __name__ == "__main__":
    main()
