"""Offline, research-only audit of the immutable Run #553 artifact.

This utility does not import or modify production selector/backtest code.
It recomputes eligible-universe and selected metrics from the exact CSVs in
Run #553's original artifact ZIP and compares them with the embedded metrics JSON.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import io
import json
import math
import zipfile
from pathlib import Path

EXPECTED_ZIP_SHA256 = "b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd"
RAW_DATE_ONLY_ROWS = 265522  # Independently reconciled in Part-56 source/Run audit.
UNIVERSE_MEMBER = "outputs/backtest/walk_forward_universe_probabilities.csv"
PREDICTIONS_MEMBER = "outputs/backtest/walk_forward_predictions.csv"
METRICS_MEMBER = "outputs/backtest/walk_forward_metrics.json"
TARGETS = (
    ("T5_H1", "FUT1_HIGH_PCT", 5),
    ("T10_H3", "FUT3_HIGH_PCT", 10),
    ("T20_H5", "FUT5_HIGH_PCT", 20),
)


def _rows(zf: zipfile.ZipFile, member: str) -> list[dict[str, str]]:
    with zf.open(member) as stream:
        return list(csv.DictReader(io.TextIOWrapper(stream, encoding="utf-8-sig", newline="")))


def _number(value: str) -> float | None:
    if value is None or value.strip() == "":
        return None
    return float(value)


def audit_artifact(path: str | Path) -> dict:
    raw = Path(path).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_ZIP_SHA256:
        raise AssertionError(f"artifact SHA-256 mismatch: {digest}")
    with zipfile.ZipFile(io.BytesIO(raw)) as zf:
        bad = zf.testzip()
        if bad is not None:
            raise AssertionError(f"corrupt ZIP member: {bad}")
        universe = _rows(zf, UNIVERSE_MEMBER)
        selected = _rows(zf, PREDICTIONS_MEMBER)
        original = json.loads(zf.read(METRICS_MEMBER).decode("utf-8"))

    if len(universe) != 259326 or len(selected) != 3000:
        raise AssertionError((len(universe), len(selected)))
    universe_keys = [(r["CUT_OFF"], r["SYMBOL"]) for r in universe]
    selected_keys = [(r["CUT_OFF"], r["SYMBOL"]) for r in selected]
    if len(set(universe_keys)) != len(universe_keys):
        raise AssertionError("duplicate (CUT_OFF,SYMBOL) in eligible universe")
    if len(set(selected_keys)) != len(selected_keys):
        raise AssertionError("duplicate (CUT_OFF,SYMBOL) in selected predictions")
    if not set(selected_keys).issubset(set(universe_keys)):
        raise AssertionError("selected prediction key missing from eligible universe")

    output = []
    for target, column, threshold in TARGETS:
        uvals = [_number(r[column]) for r in universe]
        svals = [_number(r[column]) for r in selected]
        valid = [v for v in uvals if v is not None]
        svalid = [v for v in svals if v is not None]
        positives = sum(v >= threshold for v in valid)
        tp = sum(v >= threshold for v in svalid)
        selected_rows = len(svalid)
        fp = selected_rows - tp
        fn = positives - tp
        censored = len(universe) - len(valid)
        if len(svalid) != len(selected):
            raise AssertionError(f"selected labels unexpectedly censored: {target}")
        if tp > positives:
            raise AssertionError(f"TP exceeds eligible positives: {target}")

        precision = tp / selected_rows if selected_rows else None
        recall = tp / positives if positives else None
        base_rate = positives / len(valid) if valid else None
        json_precision = original["precision"][target]
        json_recall = original["recall"][target]
        json_base = original["base_rate"][target]

        implied_raw_positive = round(json_base * RAW_DATE_ONLY_ROWS)
        json_raw_recall = tp / implied_raw_positive if implied_raw_positive else None
        if not math.isclose(json_base, implied_raw_positive / RAW_DATE_ONLY_ROWS, rel_tol=0, abs_tol=1e-12):
            raise AssertionError(f"JSON base rate does not map to integer raw denominator: {target}")
        if not math.isclose(json_recall, json_raw_recall, rel_tol=0, abs_tol=1e-12):
            raise AssertionError(f"JSON recall does not reconcile to raw population: {target}")

        output.append({
            "target": target,
            "universe_rows": len(universe),
            "valid_label_rows": len(valid),
            "censored_unknown_rows": censored,
            "universe_positives": positives,
            "selected_rows": selected_rows,
            "tp": tp,
            "fp": fp,
            "fn": fn,
            "precision": precision,
            "eligible_recall": recall,
            "eligible_base_rate": base_rate,
            "run553_json_precision": json_precision,
            "run553_json_recall": json_recall,
            "run553_json_base_rate": json_base,
            "json_precision_matches_eligible": math.isclose(json_precision, precision, rel_tol=0, abs_tol=1e-12),
            "json_recall_matches_eligible": math.isclose(json_recall, recall, rel_tol=0, abs_tol=1e-12),
            "json_base_rate_matches_eligible": math.isclose(json_base, base_rate, rel_tol=0, abs_tol=1e-12),
            "json_implied_raw_date_only_rows": RAW_DATE_ONLY_ROWS,
            "json_implied_raw_positives": implied_raw_positive,
            "json_recall_matches_raw_population": True,
        })

    return {
        "artifact_sha256": digest,
        "zip_integrity": "PASS",
        "universe_rows": len(universe),
        "selected_rows": len(selected),
        "unique_universe_keys": len(set(universe_keys)),
        "unique_selected_keys": len(set(selected_keys)),
        "selected_keys_subset_of_universe": True,
        "targets": output,
        "decision": "ELIGIBLE_CSV_RECOMPUTED__JSON_RECALL_AND_BASE_RATE_USE_RAW_DATE_ONLY_DENOMINATOR__H5_PART56_COUNT_CORRECTED__ORIGINAL_JSON_ELIGIBLE_PARITY_FAIL_OPEN",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact_zip")
    parser.add_argument("--json-out")
    args = parser.parse_args()
    result = audit_artifact(args.artifact_zip)
    rendered = json.dumps(result, indent=2, sort_keys=True, allow_nan=False)
    if args.json_out:
        Path(args.json_out).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
