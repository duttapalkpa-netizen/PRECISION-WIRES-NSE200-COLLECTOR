"""Research-only, fail-closed validation of NSE raw-session date semantics.

Input records are normalized metadata extracted from an already-retained raw-file
manifest and each CSV's internal DATE1/TradDt. This module performs no network
access, date inference, calendar generation, or market-data modification.
"""
from __future__ import annotations

from collections import Counter
from datetime import date
from typing import Iterable, Mapping


def _iso_date(value: object) -> date | None:
    try:
        return date.fromisoformat(str(value).strip())
    except (TypeError, ValueError):
        return None


def validate_session_records(
    records: Iterable[Mapping[str, object]],
    official_holidays: Iterable[str],
    expected_sessions: int = 200,
) -> dict:
    """Validate manifest/request date == embedded source date, with no collisions."""
    rows = list(records)
    holidays = set(official_holidays)
    issues: list[str] = []
    requested: list[str] = []
    embedded: list[str] = []
    hashes_by_date: dict[str, str] = {}

    for index, row in enumerate(rows):
        req_raw = row.get("requested_date")
        src_raw = row.get("embedded_date")
        digest_raw = row.get("sha256")
        req = _iso_date(req_raw)
        src = _iso_date(src_raw)
        digest = str(digest_raw or "").strip().lower()

        if req is None:
            issues.append(f"row[{index}]: missing_or_invalid_requested_date")
        else:
            req_s = req.isoformat()
            requested.append(req_s)
            if req.weekday() >= 5:
                issues.append(f"row[{index}]: requested_date_is_weekend:{req_s}")
            if req_s in holidays:
                issues.append(f"row[{index}]: requested_date_is_official_holiday:{req_s}")

        if src is None:
            issues.append(f"row[{index}]: missing_or_invalid_embedded_date")
        else:
            src_s = src.isoformat()
            embedded.append(src_s)

        if req is not None and src is not None and req != src:
            issues.append(
                f"row[{index}]: manifest_embedded_date_mismatch:{req.isoformat()}!={src.isoformat()}"
            )

        if not digest or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
            issues.append(f"row[{index}]: missing_or_invalid_sha256")
        elif req is not None:
            prior = hashes_by_date.get(digest)
            if prior is not None and prior != req.isoformat():
                issues.append(f"row[{index}]: duplicate_payload_hash_across_dates:{prior}:{req.isoformat()}")
            else:
                hashes_by_date[digest] = req.isoformat()

    requested_counts = Counter(requested)
    embedded_counts = Counter(embedded)
    for d, count in requested_counts.items():
        if count > 1:
            issues.append(f"duplicate_requested_date:{d}:{count}")
    for d, count in embedded_counts.items():
        if count > 1:
            issues.append(f"duplicate_embedded_date:{d}:{count}")

    unique_requested = len(requested_counts)
    unique_embedded = len(embedded_counts)
    if len(rows) != expected_sessions:
        issues.append(f"record_count_mismatch:{len(rows)}!={expected_sessions}")
    if unique_requested != expected_sessions:
        issues.append(f"unique_requested_dates_mismatch:{unique_requested}!={expected_sessions}")
    if unique_embedded != expected_sessions:
        issues.append(f"unique_embedded_dates_mismatch:{unique_embedded}!={expected_sessions}")

    return {
        "status": "PASS" if not issues else "FAIL",
        "scope": "RESEARCH_ONLY_OFFLINE_DATE_SEMANTICS",
        "records": len(rows),
        "unique_requested_dates": unique_requested,
        "unique_embedded_dates": unique_embedded,
        "issues": issues,
        "production_eligible": False,
    }
