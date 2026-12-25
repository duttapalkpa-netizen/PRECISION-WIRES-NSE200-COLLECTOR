#!/usr/bin/env python3
"""Research-only DATE1 and NIFTY 50 index-date reconciliation."""
import argparse
import json
from pathlib import Path
import pandas as pd

def audit(security_csv: str, index_csv: str, calendar_csv: str) -> dict:
    sec = pd.read_csv(security_csv, dtype={"SYMBOL": "string", "SERIES": "string"}, low_memory=False)
    idx = pd.read_csv(index_csv, low_memory=False)
    cal = pd.read_csv(calendar_csv, low_memory=False)
    required_sec = {"SYMBOL", "SERIES", "DATE1"}
    required_idx = {"Index Name", "Date", "Open", "High", "Low", "Close"}
    required_cal = {"date", "expected_index_observation"}
    if not required_sec.issubset(sec.columns):
        raise ValueError(f"security columns missing: {sorted(required_sec-set(sec.columns))}")
    if not required_idx.issubset(idx.columns):
        raise ValueError(f"index columns missing: {sorted(required_idx-set(idx.columns))}")
    if not required_cal.issubset(cal.columns):
        raise ValueError(f"calendar columns missing: {sorted(required_cal-set(cal.columns))}")
    sec_dates = pd.to_datetime(sec["DATE1"], errors="coerce").dt.strftime("%Y-%m-%d")
    idx_dates = pd.to_datetime(idx["Date"], format="%d %b %Y", errors="coerce").dt.strftime("%Y-%m-%d")
    cal_dates = pd.to_datetime(cal["date"], errors="coerce").dt.strftime("%Y-%m-%d")
    if sec_dates.isna().any() or idx_dates.isna().any() or cal_dates.isna().any():
        raise ValueError("invalid or unparseable date values present")
    if sec.duplicated(["SYMBOL", "SERIES", "DATE1"]).any():
        raise ValueError("duplicate SYMBOL/SERIES/DATE1 rows")
    if idx_dates.duplicated().any():
        raise ValueError("duplicate index dates")
    if cal_dates.duplicated().any():
        raise ValueError("duplicate calendar dates")
    expected = set(cal.loc[cal["expected_index_observation"].astype(str).str.lower().eq("true"), "date"].map(
        lambda x: pd.to_datetime(x).strftime("%Y-%m-%d")))
    index_set, security_set, cal_set = set(idx_dates), set(sec_dates), set(cal_dates)
    security_min = min(security_set) if security_set else None
    security_max = max(security_set) if security_set else None
    expected_security_window = {d for d in expected if security_min <= d <= security_max} if security_min and security_max else set()
    return {
        "security_rows": int(len(sec)), "security_unique_dates": int(len(security_set)),
        "security_date_min": security_min, "security_date_max": security_max,
        "security_duplicate_symbol_series_date": 0,
        "index_rows": int(len(idx)), "index_unique_dates": int(len(index_set)),
        "index_date_min": min(index_set) if index_set else None,
        "index_date_max": max(index_set) if index_set else None, "index_duplicate_dates": 0,
        "calendar_rows": int(len(cal)), "calendar_expected_sessions": int(len(expected)),
        "index_missing_expected_dates": sorted(expected-index_set),
        "index_unexpected_dates": sorted(index_set-cal_set),
        "index_expected_date_reconciliation_pass": expected == index_set,
        "security_expected_sessions_within_file_date_window": int(len(expected_security_window)),
        "security_observed_expected_dates_within_file_window": int(len(expected_security_window & security_set)),
        "security_missing_expected_dates_within_file_window": sorted(expected_security_window-security_set),
        "expected_sessions_after_security_file_end": sorted(d for d in expected if security_max and d > security_max),
        "security_unexpected_calendar_dates": sorted((security_set & cal_set)-expected),
        "security_date_coverage_partial": bool(expected_security_window-security_set),
        "decision": "INDEX_DATE_RECONCILIATION_PASS_SECURITY_EOD_COVERAGE_PARTIAL" if expected == index_set else "INDEX_DATE_RECONCILIATION_BLOCKED",
    }

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--security-csv", required=True)
    p.add_argument("--index-csv", required=True)
    p.add_argument("--calendar-csv", required=True)
    p.add_argument("--output", required=True)
    a = p.parse_args()
    result = audit(a.security_csv, a.index_csv, a.calendar_csv)
    Path(a.output).write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
