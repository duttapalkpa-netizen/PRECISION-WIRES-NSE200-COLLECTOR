#!/usr/bin/env python3
"""Offline semantic audit for a retained NSE acquisition artifact ZIP.

Read-only: verifies retained bytes, manifest dates, internal DATE1 values,
official 2026 CM holiday exclusion, unique observed dates and repeated payloads.
It never downloads, edits, relabels, or repairs market data.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import zipfile
from datetime import datetime
from pathlib import PurePosixPath

# NSE CM holidays published in Circular NSE/CMTR/71775 (12-Dec-2025),
# plus the 15-Jan-2026 addendum NSE/CMTR/72260.
NSE_CM_HOLIDAYS_2026 = {
    "2026-01-15", "2026-01-26",
    "2026-03-03", "2026-03-26", "2026-03-31",
    "2026-04-03", "2026-04-14",
    "2026-05-01", "2026-05-28",
    "2026-06-26", "2026-09-14",
    "2026-10-02", "2026-10-20",
    "2026-11-10", "2026-11-24", "2026-12-25",
}


def parse_iso(value: str) -> str:
    value = str(value or "").strip()
    for fmt in ("%Y-%m-%d", "%d-%b-%Y", "%d-%m-%Y", "%Y%m%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError(f"unparseable date: {value!r}")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def audit_zip(path: str, expected_sessions: int = 200) -> dict:
    errors: list[str] = []
    details: list[dict] = []
    with zipfile.ZipFile(path) as archive:
        names = set(archive.namelist())
        manifest_name = "data/raw/acquisition_manifest.json"
        if manifest_name not in names:
            raise ValueError(f"missing {manifest_name}")
        manifest = json.loads(archive.read(manifest_name))
        entries = manifest.get("entries", [])
        if not isinstance(entries, list):
            raise ValueError("manifest entries is not a list")

        requested_dates: list[str] = []
        observed_dates: list[str] = []
        hashes_by_date: dict[str, str] = {}
        date_to_hashes: dict[str, set[str]] = {}

        for entry in entries:
            requested = parse_iso(entry.get("trade_date", ""))
            requested_dates.append(requested)
            retained_file = str(entry.get("retained_file", ""))
            if not retained_file or retained_file not in names:
                errors.append(f"{requested}: retained file missing: {retained_file}")
                continue
            raw = archive.read(retained_file)
            digest = sha256(raw)
            if len(raw) != entry.get("retained_bytes") or digest != entry.get("retained_sha256"):
                errors.append(f"{requested}: retained bytes/hash mismatch")
            if len(raw) != entry.get("source_bytes") or digest != entry.get("source_sha256"):
                errors.append(f"{requested}: source bytes/hash mismatch")

            try:
                text = raw.decode("utf-8-sig")
                reader = csv.DictReader(io.StringIO(text))
                headers = {str(h).strip().upper(): h for h in (reader.fieldnames or [])}
                date_col = next((headers[k] for k in ("DATE1", "DATE", "TRADDT", "TRAD_DT") if k in headers), None)
                if date_col is None:
                    raise ValueError("no internal trade-date column")
                raw_dates = {parse_iso(row.get(date_col, "")) for row in reader if row.get(date_col)}
                if len(raw_dates) != 1:
                    raise ValueError(f"expected one internal date, found {sorted(raw_dates)}")
                observed = next(iter(raw_dates))
            except Exception as exc:
                errors.append(f"{requested}: cannot validate internal trade date: {exc}")
                continue

            observed_dates.append(observed)
            hashes_by_date[requested] = digest
            date_to_hashes.setdefault(digest, set()).add(requested)
            holiday = requested in NSE_CM_HOLIDAYS_2026
            if holiday:
                errors.append(f"{requested}: official NSE CM holiday was requested")
            if observed != requested:
                errors.append(f"{requested}: internal DATE1 is {observed}")
            details.append({
                "requested_date": requested,
                "internal_date": observed,
                "date_match": observed == requested,
                "official_holiday": holiday,
                "sha256": digest,
            })

        duplicate_payloads = [
            sorted(dates) for dates in date_to_hashes.values() if len(dates) > 1
        ]
        if len(entries) != expected_sessions:
            errors.append(f"manifest entries {len(entries)} != expected {expected_sessions}")
        if len(set(requested_dates)) != len(requested_dates):
            errors.append("duplicate manifest trade_date values")
        if len(set(observed_dates)) != len(observed_dates):
            errors.append("duplicate internal observed trade dates")
        if len(observed_dates) != expected_sessions:
            errors.append(f"unique observed dates {len(set(observed_dates))} != expected {expected_sessions}")
        if duplicate_payloads:
            errors.append(f"identical payloads reused across requested dates: {duplicate_payloads}")

        return {
            "status": "PASS" if not errors else "BLOCKED",
            "expected_sessions": expected_sessions,
            "manifest_entries": len(entries),
            "unique_requested_dates": len(set(requested_dates)),
            "unique_observed_dates": len(set(observed_dates)),
            "date_mismatches": sum(not x["date_match"] for x in details),
            "official_holiday_requests": sum(x["official_holiday"] for x in details),
            "identical_payload_groups": duplicate_payloads,
            "verified_retained_files": sum(
                1 for x in details if x["sha256"]
            ),
            "errors": errors,
            "details": details,
        }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact", required=True, help="retained GitHub Actions ZIP artifact")
    parser.add_argument("--expected-sessions", type=int, default=200)
    parser.add_argument("--out", help="optional JSON report path")
    args = parser.parse_args()
    result = audit_zip(args.artifact, args.expected_sessions)
    rendered = json.dumps(result, indent=2)
    print(rendered)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(rendered + "\n")
    if result["status"] != "PASS":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
