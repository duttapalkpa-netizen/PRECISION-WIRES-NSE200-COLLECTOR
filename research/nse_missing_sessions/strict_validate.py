#!/usr/bin/env python3
"""Research-only fail-closed validation for NSE missing-session CSV payloads.
This module does not download data, infer dates, or modify production collector files.
"""
from __future__ import annotations
import csv, hashlib, io
from datetime import date, datetime, timezone
from urllib.parse import urlparse

REQUIRED_HEADERS = {"SYMBOL", "SERIES", "DATE1", "CLOSE_PRICE", "DELIV_QTY", "DELIV_PER"}
OFFICIAL_HOSTS = {"nsearchives.nseindia.com", "archives.nseindia.com", "www.nseindia.in", "nseindia.in"}
DATE_FORMATS = ("%Y-%m-%d", "%Y%m%d", "%d-%m-%Y", "%d/%m/%Y", "%d-%b-%Y")

def parse_source_date(value: str) -> date:
    value = (value or "").strip()
    if not value:
        raise ValueError("source date is blank")
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            pass
    raise ValueError(f"unparseable source date: {value!r}")

def validate_csv_payload(raw: bytes, expected_date: str) -> dict:
    if not isinstance(raw, bytes) or len(raw) < 1000:
        raise ValueError("payload is not bytes or is implausibly small (<1000 bytes)")
    expected = date.fromisoformat(expected_date)
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError("payload is not valid UTF-8/UTF-8-SIG") from exc
    reader = csv.DictReader(io.StringIO(text))
    if not reader.fieldnames:
        raise ValueError("CSV header missing")
    headers = {str(h).strip().upper() for h in reader.fieldnames if h is not None}
    missing = sorted(REQUIRED_HEADERS - headers)
    if missing:
        raise ValueError("missing required headers: " + ", ".join(missing))
    rows = list(reader)
    if not rows:
        raise ValueError("CSV has no data rows")
    observed, eq_rows = set(), 0
    for line_no, row in enumerate(rows, start=2):
        normalized = {str(k).strip().upper(): (v or "").strip() for k, v in row.items() if k}
        if normalized.get("SERIES", "").upper() != "EQ":
            continue
        eq_rows += 1
        if not normalized.get("SYMBOL", ""):
            raise ValueError(f"blank SYMBOL at CSV line {line_no}")
        observed.add(parse_source_date(normalized.get("DATE1", "")))
        try:
            close = float(normalized.get("CLOSE_PRICE", "").replace(",", ""))
        except ValueError as exc:
            raise ValueError(f"invalid CLOSE_PRICE at CSV line {line_no}") from exc
        if close <= 0:
            raise ValueError(f"non-positive CLOSE_PRICE at CSV line {line_no}")
        for field in ("DELIV_QTY", "DELIV_PER"):
            value = normalized.get(field, "")
            if value == "":
                raise ValueError(f"blank {field} at CSV line {line_no}")
            try:
                numeric = float(value.replace(",", ""))
            except ValueError as exc:
                raise ValueError(f"invalid {field} at CSV line {line_no}") from exc
            if field == "DELIV_PER" and not 0 <= numeric <= 100:
                raise ValueError(f"DELIV_PER outside [0,100] at CSV line {line_no}")
            if field == "DELIV_QTY" and numeric < 0:
                raise ValueError(f"negative DELIV_QTY at CSV line {line_no}")
    if eq_rows == 0:
        raise ValueError("no EQ rows")
    if observed != {expected}:
        raise ValueError(f"DATE1 mismatch: expected {expected.isoformat()}, observed {sorted(x.isoformat() for x in observed)}")
    return {"expected_date": expected.isoformat(), "eq_rows": eq_rows, "byte_count": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}

def build_manifest_record(raw: bytes, expected_date: str, source_url: str, retrieved_at_utc: str) -> dict:
    result = validate_csv_payload(raw, expected_date)
    parsed = urlparse(source_url)
    if parsed.scheme != "https" or (parsed.hostname or "").lower() not in OFFICIAL_HOSTS:
        raise ValueError("source_url must be HTTPS on an explicitly allow-listed official NSE host")
    stamp = datetime.fromisoformat(retrieved_at_utc.replace("Z", "+00:00"))
    if stamp.tzinfo is None or stamp.utcoffset() != timezone.utc.utcoffset(stamp):
        raise ValueError("retrieved_at_utc must be timezone-aware UTC")
    result.update({"source_url": source_url, "retrieved_at_utc": stamp.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")})
    return result
