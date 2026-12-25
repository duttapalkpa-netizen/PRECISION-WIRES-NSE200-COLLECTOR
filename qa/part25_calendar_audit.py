#!/usr/bin/env python3
"""Audit retained NSE calendar reconciliation against cited official notices.

Validates date classification only. Does NOT prove that index observations or
every security's EOD rows exist for every expected date.
"""
from __future__ import annotations
import argparse, csv, json, hashlib
from datetime import date
from pathlib import Path

OFFICIAL_HOLIDAYS_2026 = {
    "2026-01-15", "2026-01-26", "2026-03-03", "2026-03-26", "2026-03-31",
    "2026-04-03", "2026-04-14", "2026-05-01", "2026-05-28", "2026-06-26",
    "2026-09-14", "2026-10-02", "2026-10-20", "2026-11-10", "2026-11-24",
    "2026-12-25",
}
SPECIAL_SESSIONS_2026 = {"2026-02-01", "2026-11-08"}
OFFICIAL_SOURCES = {
    "holiday_circular": "https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf",
    "jan15_holiday_amendment": "https://archives.nseindia.com/content/circulars/CMTR72260.pdf",
    "union_budget_special_session": "https://nsearchives.nseindia.com/content/circulars/CMTR72349.pdf",
    "muhurat_special_session": "https://archives.nseindia.com/content/circulars/CMTR76941.pdf",
    "official_holiday_page": "https://www.nseindia.in/resources/exchange-communication-holidays",
}

def expected_class(day: date) -> str:
    d = day.isoformat()
    if d in SPECIAL_SESSIONS_2026:
        return "SPECIAL_WEEKEND_SESSION"
    if d in OFFICIAL_HOLIDAYS_2026:
        return "OFFICIAL_WEEKDAY_HOLIDAY"
    if day.weekday() >= 5:
        return "WEEKEND_NO_REGULAR_SESSION"
    return "REGULAR_WEEKDAY_SESSION"

def audit(path: str) -> dict:
    raw = Path(path).read_bytes()
    with Path(path).open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    required = {"date", "weekday", "calendar_class", "calendar_note",
                "expected_index_observation", "observation_present", "reconciliation"}
    if not rows or not required.issubset(rows[0]):
        raise ValueError("empty CSV or required columns missing")
    dates = [r["date"] for r in rows]
    parsed = [date.fromisoformat(x) for x in dates]
    duplicates = len(dates) - len(set(dates))
    ordered = parsed == sorted(parsed)
    contiguous = len(parsed) == (parsed[-1] - parsed[0]).days + 1
    class_mismatches, weekday_mismatches, flag_mismatches, status_mismatches = [], [], [], []
    for r, d in zip(rows, parsed):
        exp = expected_class(d)
        if r["calendar_class"] != exp:
            class_mismatches.append({"date": r["date"], "file": r["calendar_class"], "official_rule": exp})
        if r["weekday"] != d.strftime("%A"):
            weekday_mismatches.append(r["date"])
        flag = exp in {"REGULAR_WEEKDAY_SESSION", "SPECIAL_WEEKEND_SESSION"}
        if r["expected_index_observation"].strip().lower() != str(flag).lower():
            flag_mismatches.append(r["date"])
        if r["reconciliation"] != "MATCH":
            status_mismatches.append(r["date"])
    sessions = [r["date"] for r in rows if r["calendar_class"] in
                {"REGULAR_WEEKDAY_SESSION", "SPECIAL_WEEKEND_SESSION"}]
    mappings = {}
    for cutoff in ("2026-11-20", "2026-11-23"):
        if cutoff in sessions:
            i = sessions.index(cutoff)
            mappings[cutoff] = {f"H{h}": sessions[i+h] if i+h < len(sessions) else None for h in (1, 3, 5)}
    counts = {}
    for r in rows:
        counts[r["calendar_class"]] = counts.get(r["calendar_class"], 0) + 1
    failed = bool(duplicates or not ordered or not contiguous or class_mismatches or
                  weekday_mismatches or flag_mismatches or status_mismatches)
    return {
        "artifact": Path(path).name, "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(), "row_count": len(rows),
        "date_start": dates[0], "date_end": dates[-1],
        "duplicate_dates": duplicates, "strictly_ordered": ordered,
        "daily_date_spine_contiguous": contiguous, "calendar_class_counts": counts,
        "calendar_class_mismatches": class_mismatches,
        "weekday_mismatches": weekday_mismatches,
        "expected_session_flag_mismatches": flag_mismatches,
        "non_match_reconciliation_rows": status_mismatches,
        "expected_session_count": len(sessions), "session_mappings": mappings,
        "official_sources": OFFICIAL_SOURCES,
        "decision": "FAIL_CALENDAR_CLASSIFICATION" if failed else
          "CALENDAR_CLASSIFICATION_CROSSCHECK_PASS_INDEX_OBSERVATION_AND_SECURITY_ROW_COVERAGE_NOT_VERIFIED",
        "limitations": [
            "The retained CSV is a NIFTY50 calendar reconciliation, not an original NSE calendar file.",
            "observation_present is an assertion inside the retained file and was not independently reconciled to raw NIFTY50 index rows here.",
            "No security-level NSE EOD rows, DATE1 parity, point-in-time membership, or ISIN identity were joined.",
            "Calendar classification PASS is not acceptance of the full 200-session dataset or a production session spine."
        ]
    }

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_path")
    ap.add_argument("--output")
    args = ap.parse_args()
    result = audit(args.csv_path)
    payload = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        Path(args.output).write_text(payload, encoding="utf-8")
    print(payload, end="")
    if result["decision"] == "FAIL_CALENDAR_CLASSIFICATION":
        raise SystemExit(1)
