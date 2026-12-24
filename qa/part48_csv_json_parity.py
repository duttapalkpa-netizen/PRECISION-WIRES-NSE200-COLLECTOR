#!/usr/bin/env python3
"""Deterministic, fail-closed CSV-to-JSON sidecar parity contract.

This adapter validates serialization parity only; it does not claim that two
independent production pipelines emitted equivalent outputs.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
from pathlib import Path

SCHEMA_VERSION = "part48.csv-json-parity.v1"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str | None]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        columns = reader.fieldnames
        if not columns or any(not c for c in columns):
            raise ValueError("CSV header missing or contains blank column names")
        if len(columns) != len(set(columns)):
            raise ValueError("CSV contains duplicate column names")
        rows = []
        for line_no, row in enumerate(reader, start=2):
            if None in row:
                raise ValueError(f"CSV row {line_no} has extra fields")
            rows.append({key: (value if value != "" else None)
                         for key, value in row.items()})
    return list(columns), rows


def export_sidecar(csv_path: Path, json_path: Path) -> dict:
    columns, rows = read_csv(csv_path)
    payload = {
        "schema_version": SCHEMA_VERSION,
        "source_csv_sha256": sha256_file(csv_path),
        "row_count": len(rows),
        "columns": columns,
        "rows": rows,
    }
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(payload, ensure_ascii=False, sort_keys=True,
                                    separators=(",", ":")) + "\n", encoding="utf-8")
    return payload


def verify_parity(csv_path: Path, json_path: Path) -> dict:
    columns, csv_rows = read_csv(csv_path)
    payload = json.loads(json_path.read_text(encoding="utf-8"))
    if payload.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("unsupported or missing parity schema_version")
    if payload.get("source_csv_sha256") != sha256_file(csv_path):
        raise ValueError("CSV SHA-256 does not match JSON sidecar provenance")
    if payload.get("columns") != columns:
        raise ValueError("CSV/JSON column order or names differ")
    json_rows = payload.get("rows")
    if not isinstance(json_rows, list) or payload.get("row_count") != len(json_rows):
        raise ValueError("JSON row_count does not match rows")
    if json_rows != csv_rows:
        raise ValueError("CSV/JSON row values or ordering differ")
    return {"status": "PASS", "row_count": len(csv_rows),
            "column_count": len(columns), "source_csv_sha256": sha256_file(csv_path)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path)
    parser.add_argument("json", type=Path)
    parser.add_argument("--export", action="store_true")
    args = parser.parse_args()
    if args.export:
        result = export_sidecar(args.csv, args.json)
        print(json.dumps({"status": "EXPORTED", "row_count": result["row_count"],
                          "source_csv_sha256": result["source_csv_sha256"]}, sort_keys=True))
    else:
        print(json.dumps(verify_parity(args.csv, args.json), sort_keys=True))

if __name__ == "__main__":
    main()
