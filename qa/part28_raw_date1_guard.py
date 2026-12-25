#!/usr/bin/env python3
"""Research-only strict NSE raw-file DATE1/session guard. No acquisition or mutation."""
from __future__ import annotations
import argparse
import csv
import json
import re
from datetime import date, datetime
from pathlib import Path


def parse_date(value: str) -> date:
    text = str(value or "").strip()
    for fmt in ("%Y-%m-%d", "%d-%b-%Y", "%d/%m/%Y", "%d-%m-%Y", "%Y%m%d", "%d%m%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            pass
    raise ValueError(f"unparseable date: {text!r}")


def filename_trade_date(path: str | Path) -> date:
    name = Path(path).name
    match = re.fullmatch(r"sec_bhavdata_full_(\d{8})\.csv", name, flags=re.IGNORECASE)
    if not match:
        raise ValueError(f"unexpected raw filename: {name}")
    return datetime.strptime(match.group(1), "%d%m%Y").date()


def read_date1_values(path: str | Path) -> set[date]:
    with open(path, "r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("raw CSV has no header")
        columns = {str(name).strip().upper(): name for name in reader.fieldnames}
        date_col = columns.get("DATE1")
        if not date_col:
            raise ValueError("raw CSV missing DATE1 column")
        dates: set[date] = set()
        rows = 0
        for row in reader:
            rows += 1
            raw = str(row.get(date_col, "") or "").strip()
            if not raw:
                raise ValueError(f"blank DATE1 at data row {rows}")
            dates.add(parse_date(raw))
        if rows == 0:
            raise ValueError("raw CSV contains no data rows")
        return dates


def load_expected_sessions(calendar_csv: str | Path) -> set[date]:
    with open(calendar_csv, "r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("calendar CSV has no header")
        columns = {str(name).strip().lower(): name for name in reader.fieldnames}
        date_col = columns.get("date")
        expected_col = columns.get("expected_index_observation") or columns.get("expected_session")
        if not date_col or not expected_col:
            raise ValueError("calendar requires date and expected_index_observation (or expected_session)")
        expected: set[date] = set()
        seen: set[date] = set()
        for row in reader:
            day = parse_date(row.get(date_col, ""))
            if day in seen:
                raise ValueError(f"duplicate calendar date: {day.isoformat()}")
            seen.add(day)
            flag = str(row.get(expected_col, "")).strip().lower()
            if flag in {"true", "1", "yes", "y", "expected", "match"}:
                expected.add(day)
            elif flag not in {"false", "0", "no", "n", "", "not_expected", "holiday", "weekend"}:
                raise ValueError(f"unknown calendar session flag {flag!r} for {day}")
        return expected


def audit_archive(raw_dir: str | Path, manifest_path: str | Path, calendar_csv: str | Path) -> dict:
    raw_root = Path(raw_dir)
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    entries = manifest.get("entries")
    if not isinstance(entries, list):
        raise ValueError("manifest must contain an entries list")
    expected_sessions = load_expected_sessions(calendar_csv)
    errors: list[dict] = []
    actual_by_file: dict[str, str] = {}
    manifest_dates: set[date] = set()
    observed_dates: dict[date, list[str]] = {}

    for index, entry in enumerate(entries):
        label = f"manifest entry {index + 1}"
        try:
            trade_day = parse_date(entry.get("trade_date", ""))
            retained = str(entry.get("retained_file", "")).strip()
            if not retained:
                raise ValueError("missing retained_file")
            file_path = raw_root / Path(retained).name
            if not file_path.is_file():
                raise ValueError(f"retained raw file missing: {file_path.name}")
            if trade_day in manifest_dates:
                errors.append({"file": file_path.name, "error": f"duplicate manifest trade_date {trade_day.isoformat()}"})
            manifest_dates.add(trade_day)
            file_day = filename_trade_date(file_path)
            if file_day != trade_day:
                errors.append({"file": file_path.name, "error": f"filename date {file_day.isoformat()} != manifest trade_date {trade_day.isoformat()}"})
            dates = read_date1_values(file_path)
            if len(dates) != 1:
                errors.append({"file": file_path.name, "error": f"raw DATE1 is not singular: {sorted(x.isoformat() for x in dates)}"})
                continue
            actual = next(iter(dates))
            actual_by_file[file_path.name] = actual.isoformat()
            observed_dates.setdefault(actual, []).append(file_path.name)
            if actual != trade_day:
                errors.append({"file": file_path.name, "error": f"raw DATE1 {actual.isoformat()} != manifest trade_date {trade_day.isoformat()}"})
            if actual not in expected_sessions:
                errors.append({"file": file_path.name, "error": f"raw DATE1 {actual.isoformat()} is not an expected exchange session in supplied calendar"})
        except Exception as exc:
            errors.append({"file": label, "error": f"{type(exc).__name__}: {exc}"})

    for day, files in sorted(observed_dates.items()):
        if len(files) > 1:
            errors.append({"date": day.isoformat(), "files": sorted(files), "error": "duplicate actual exchange-session DATE1 across raw files"})

    expected_in_manifest_span = {d for d in expected_sessions if manifest_dates and min(manifest_dates) <= d <= max(manifest_dates)}
    observed_in_span = set(observed_dates) & expected_in_manifest_span
    missing_expected_dates = sorted(expected_in_manifest_span - observed_in_span)
    missing_expected = [d.isoformat() for d in missing_expected_dates]
    for day in missing_expected_dates:
        errors.append({"date": day.isoformat(), "error": "expected exchange session missing from retained raw archive"})
    return {
        "status": "PASS" if not errors and len(observed_dates) == len(entries) else "FAIL",
        "manifest_entries": len(entries),
        "raw_files_with_single_DATE1": len(actual_by_file),
        "unique_manifest_trade_dates": len(manifest_dates),
        "unique_actual_DATE1_dates": len(observed_dates),
        "expected_sessions_within_manifest_span": len(expected_in_manifest_span),
        "observed_expected_sessions_within_manifest_span": len(observed_in_span),
        "missing_expected_sessions_within_manifest_span": missing_expected,
        "duplicate_actual_DATE1_groups": sum(1 for files in observed_dates.values() if len(files) > 1),
        "errors": errors,
        "policy": "Filename date, manifest trade_date, every row DATE1 and official expected-session calendar must agree. Special weekend sessions are accepted only when explicitly marked expected in the supplied official calendar. No relabelling, forward-fill or synthetic rows.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", required=True)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--calendar-csv", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    result = audit_archive(args.raw_dir, args.manifest, args.calendar_csv)
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
