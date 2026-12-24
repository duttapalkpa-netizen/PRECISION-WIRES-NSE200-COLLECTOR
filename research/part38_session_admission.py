"""Fail-closed research-only admission gate; no acquisition, repair, or production hooks."""
from __future__ import annotations
from datetime import date
from hashlib import sha256
import re
from urllib.parse import urlparse

OFFICIAL_NSE_HOSTS = {"nsearchives.nseindia.com", "archives.nseindia.com", "www.nseindia.com"}

def _truth(value):
    return value is True

def evaluate_admission(raw: bytes, evidence: dict) -> dict:
    """Return ELIGIBLE only when every independent admission gate is evidenced PASS.

    A weekend date is not rejected solely by weekday: an independently verified
    NSE Capital Market special-live-session circular may establish that session.
    Missing evidence is BLOCKED; explicit contradictions/failures are REJECT.
    """
    gates = {}
    errors = []
    if not isinstance(raw, bytes) or not raw:
        gates["bytes_sha256"] = "FAIL"
        errors.append("raw bytes missing or invalid")
    else:
        actual = sha256(raw).hexdigest()
        expected = evidence.get("sha256")
        gates["bytes_sha256"] = "PASS" if expected == actual else ("FAIL" if expected else "BLOCKED")
        if gates["bytes_sha256"] != "PASS":
            errors.append("raw SHA-256 absent or mismatch")

    date_value = evidence.get("date1")
    try:
        parsed = date.fromisoformat(date_value) if isinstance(date_value, str) and re.fullmatch(r"\\d{4}-\\d{2}-\\d{2}", date_value) else None
    except ValueError:
        parsed = None
    gates["date1"] = "PASS" if parsed else ("FAIL" if date_value else "BLOCKED")
    if gates["date1"] != "PASS":
        errors.append("DATE1 missing or not strict ISO YYYY-MM-DD")

    filename_date = evidence.get("filename_date")
    gates["filename_date_consistency"] = (
        "PASS" if parsed and filename_date == parsed.isoformat()
        else ("FAIL" if parsed and filename_date else "BLOCKED")
    )
    if gates["filename_date_consistency"] != "PASS":
        errors.append("filename date missing or inconsistent with DATE1")

    gates["archive_member_integrity"] = "PASS" if _truth(evidence.get("archive_member_integrity")) else ("FAIL" if evidence.get("archive_member_integrity") is False else "BLOCKED")
    gates["source_provenance"] = "PASS" if _truth(evidence.get("provenance_verified")) else ("FAIL" if evidence.get("provenance_verified") is False else "BLOCKED")

    session = evidence.get("session_record") or {}
    session_url = urlparse(session.get("source_url", ""))
    official_host = (session_url.hostname or "").lower() in OFFICIAL_NSE_HOSTS
    session_ok = (
        session.get("evidence_status") == "CIRCULAR_VERIFIED"
        and session.get("segment") == "CAPITAL MARKET SEGMENT"
        and session.get("session_type") in {"REGULAR_LIVE_TRADING_SESSION", "SPECIAL_LIVE_TRADING_SESSION"}
        and official_host and session_url.scheme == "https"
        and session.get("date") == (parsed.isoformat() if parsed else None)
        and bool(session.get("circular_ref"))
    )
    explicit_session_fail = session.get("evidence_status") == "SESSION_NOT_OPEN"
    gates["authoritative_session"] = "PASS" if session_ok else ("FAIL" if explicit_session_fail else "BLOCKED")
    gates["session_identity"] = "PASS" if _truth(evidence.get("session_identity_verified")) else ("FAIL" if evidence.get("session_identity_verified") is False else "BLOCKED")

    for field, gate in (
        ("schema_ok", "schema"), ("duplicate_keys_clear", "duplicate_keys"),
        ("ohlc_ok", "ohlc"), ("pit_membership_verified", "pit_membership"),
        ("isin_continuity_verified", "isin_continuity"),
        ("permission_verified", "project_permission"),
        ("horizons_matured", "matured_horizons"),
    ):
        value = evidence.get(field)
        gates[gate] = "PASS" if _truth(value) else ("FAIL" if value is False else "BLOCKED")

    failed = [name for name, status in gates.items() if status == "FAIL"]
    blocked = [name for name, status in gates.items() if status == "BLOCKED"]
    if failed:
        status = "REJECT_QUARANTINE"
    elif blocked:
        status = "BLOCKED_UNKNOWN"
    else:
        status = "ELIGIBLE"
    return {"status": status, "gates": gates, "failed_gates": failed,
            "blocked_gates": blocked, "errors": errors,
            "weekday_is_not_session_proof": True,
            "weekend_special_session_override_requires_verified_circular": True}
