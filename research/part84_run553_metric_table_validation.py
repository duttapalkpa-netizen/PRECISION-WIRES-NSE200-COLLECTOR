"""Part-84 real-artifact validator for the Part-63 shared metric table."""
from __future__ import annotations
import argparse, csv, hashlib, io, json, zipfile
from decimal import Decimal
from pathlib import Path
from research.part63_run553_metric_sidecar import read_rows, build_rows, serialize_pair, sha256

EXPECTED_ZIP = "b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd"
EXPECTED = {
    "outputs/backtest/walk_forward_universe_probabilities.csv": "4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af",
    "outputs/backtest/walk_forward_predictions.csv": "5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227",
    "outputs/backtest/walk_forward_metrics.json": "51149e9ba05313016394058cf81c6a3675ece739b3c52fcec600f7c570d5bc3a",
}

def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()

def exact_pair_check(csv_text, json_text, rows):
    csv_rows = list(csv.DictReader(io.StringIO(csv_text)))
    json_rows = json.loads(json_text, parse_float=Decimal)
    assert len(csv_rows) == len(json_rows) == len(rows) == 3
    for i, (csv_row, json_row, expected) in enumerate(zip(csv_rows, json_rows, rows)):
        for key in csv_row:
            if key in ("precision", "recall", "base_rate"):
                assert (csv_row[key] == "") == (json_row[key] is None), (i, key, "null mismatch")
                if json_row[key] is not None:
                    assert Decimal(csv_row[key]) == json_row[key], (i, key, "decimal serialization mismatch")
            elif key in ("horizon_sessions", "threshold_pct", "universe_rows", "valid_label_rows",
                         "censored_unknown_rows", "universe_positives", "selected_rows", "tp", "fp", "fn"):
                assert int(csv_row[key]) == json_row[key] == expected[key], (i, key, "integer parity mismatch")
            else:
                assert csv_row[key] == json_row[key] == expected[key], (i, key, "text parity mismatch")
    return True

def validate_zip(zip_path, out_dir):
    zip_path, out_dir = Path(zip_path), Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_digest = sha256(zip_path)
    assert zip_digest == EXPECTED_ZIP, ("artifact ZIP hash mismatch", zip_digest)
    with zipfile.ZipFile(zip_path) as archive:
        corrupt_member = archive.testzip()
        assert corrupt_member is None, ("corrupt ZIP member", corrupt_member)
        assert set(EXPECTED).issubset(set(archive.namelist()))
        payload = {path: archive.read(path) for path in EXPECTED}
    input_hashes = {path: sha_bytes(data) for path, data in payload.items()}
    assert input_hashes == EXPECTED, ("input hash mismatch", input_hashes)

    work = out_dir / "inputs"
    work.mkdir(exist_ok=True)
    for path, data in payload.items():
        (work / Path(path).name).write_bytes(data)
    universe = read_rows(work / "walk_forward_universe_probabilities.csv")
    predictions = read_rows(work / "walk_forward_predictions.csv")
    original = json.loads((work / "walk_forward_metrics.json").read_text(encoding="utf-8"))
    assert len(universe) == 259326 and len(predictions) == 3000
    assert len({row["SYMBOL"] for row in universe}) == 2931
    assert len({row["CUT_OFF"] for row in universe}) == 100

    rows = build_rows(universe, predictions)
    csv_text, json_text = serialize_pair(rows)
    assert exact_pair_check(csv_text, json_text, rows)

    expected = [
        ("T5_H1", 259326, 259174, 152, 23307, 3000, 693, 2307, 22614),
        ("T10_H3", 259326, 259326, 0, 10209, 3000, 1265, 1735, 8944),
        ("T20_H5", 259326, 259326, 0, 2083, 3000, 563, 2437, 1520),
    ]
    for row, expected_row in zip(rows, expected):
        actual = (row["target"], row["universe_rows"], row["valid_label_rows"],
                  row["censored_unknown_rows"], row["universe_positives"], row["selected_rows"],
                  row["tp"], row["fp"], row["fn"])
        assert actual == expected_row
        assert row["tp"] + row["fp"] == row["selected_rows"]
        assert row["tp"] + row["fn"] == row["universe_positives"]

    original_parity = {
        metric: {
            row["target"]: (
                original.get(metric, {}).get(row["target"]) is not None
                and abs(float(original[metric][row["target"]]) - row[metric]) <= 1e-12
            )
            for row in rows
        }
        for metric in ("precision", "recall", "base_rate")
    }
    assert all(original_parity["precision"].values())
    assert not any(original_parity["recall"].values())
    assert not any(original_parity["base_rate"].values())

    (out_dir / "part84_run553_corrected_metrics.csv").write_text(csv_text, encoding="utf-8", newline="")
    (out_dir / "part84_run553_corrected_metrics.json").write_text(json_text, encoding="utf-8")
    result = {
        "artifact_zip_sha256": zip_digest,
        "input_sha256": input_hashes,
        "universe_rows": len(universe),
        "selected_rows": len(predictions),
        "cutoffs": 100,
        "unique_symbols": 2931,
        "rows": rows,
        "shared_table_serialization_exact_decimal": "PASS",
        "integer_conservation": "PASS",
        "h1_censor_mask": "PASS",
        "original_json_precision_parity": original_parity["precision"],
        "original_json_recall_parity": original_parity["recall"],
        "original_json_base_rate_parity": original_parity["base_rate"],
        "production_change": False,
        "workflow_dispatch": False,
        "spend_inr": 0,
    }
    (out_dir / "part84_run553_validation_report.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-zip", required=True)
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args()
    print(json.dumps(validate_zip(args.artifact_zip, args.out_dir), indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
