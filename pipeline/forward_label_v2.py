"""Research-only, calendar-keyed forward outcome labels. No production imports."""
from __future__ import annotations

from collections import defaultdict
from datetime import date
from math import isfinite
from typing import Iterable, Mapping, Any

HORIZONS = (1, 3, 5)


def build_forward_labels(
    rows: Iterable[Mapping[str, Any]],
    session_dates: Iterable[str],
    evaluation_date: str,
    *,
    security_key: str = "security_id",
) -> list[dict[str, Any]]:
    """Create per-security/cutoff H+1/H+3/H+5 labels on an explicit session spine.

    Input rows must already be point-in-time identity-matched and price-basis
    validated. Required booleans source_valid, identity_valid and
    action_adjustment_valid must be True; absent/false values fail closed.
    Duplicate security/session rows are quarantined, never silently selected.
    The function produces labels only; it does not compute performance metrics.
    """
    sessions = list(session_dates)
    if not sessions or sessions != sorted(set(sessions)):
        raise ValueError("session_dates must be non-empty, unique, and ascending")
    date.fromisoformat(evaluation_date)
    if any(date.fromisoformat(x) >= date.fromisoformat(y)
           for x, y in zip(sessions, sessions[1:])):
        raise ValueError("session_dates must be strictly ascending ISO dates")

    by_key: dict[tuple[str, str], list[Mapping[str, Any]]] = defaultdict(list)
    securities = set()
    for row in rows:
        sid = row.get(security_key)
        dt = row.get("session_date")
        if not sid or dt not in sessions:
            raise ValueError("every row needs a known security key and session_date")
        date.fromisoformat(dt)
        by_key[(str(sid), dt)].append(row)
        securities.add(str(sid))

    out: list[dict[str, Any]] = []
    for sid in sorted(securities):
        for i, cutoff in enumerate(sessions):
            base_rows = by_key.get((sid, cutoff), [])
            if not base_rows:
                continue
            base = base_rows[0]
            for h in HORIZONS:
                result = {
                    "security_id": sid,
                    "cutoff": cutoff,
                    "horizon": h,
                    "expected_sessions": sessions[i + 1:i + h + 1],
                    "maturity_state": "MATURED_VALID",
                    "high_return_pct": None,
                    "terminal_close_return_pct": None,
                    "reason": None,
                }
                if len(base_rows) != 1:
                    result.update(maturity_state="QUARANTINED_CONFLICT", reason="DUPLICATE_CUTOFF_ROW")
                    out.append(result)
                    continue
                if len(result["expected_sessions"]) != h:
                    result.update(maturity_state="IMMATURE_FUTURE", reason="SESSION_SPINE_NOT_LONG_ENOUGH")
                    out.append(result)
                    continue
                expected = result["expected_sessions"]
                if date.fromisoformat(expected[-1]) > date.fromisoformat(evaluation_date):
                    result.update(maturity_state="IMMATURE_FUTURE", reason="HORIZON_END_AFTER_EVALUATION_DATE")
                    out.append(result)
                    continue
                future = []
                failed = None
                for session in expected:
                    matches = by_key.get((sid, session), [])
                    if len(matches) > 1:
                        failed = ("QUARANTINED_CONFLICT", "DUPLICATE_FORWARD_ROW")
                        break
                    if not matches:
                        failed = ("INCOMPLETE_SOURCE", "MISSING_EXPECTED_SECURITY_SESSION")
                        break
                    r = matches[0]
                    if r.get("source_valid") is not True:
                        failed = ("INCOMPLETE_SOURCE", "SOURCE_NOT_VALIDATED")
                        break
                    if r.get("identity_valid") is not True:
                        failed = ("IDENTITY_UNRESOLVED", "SECURITY_IDENTITY_NOT_VALIDATED")
                        break
                    if r.get("action_adjustment_valid") is not True:
                        failed = ("ACTION_ADJUSTMENT_UNRESOLVED", "PRICE_BASIS_NOT_VALIDATED")
                        break
                    high, close = r.get("high_price"), r.get("close_price")
                    if not _positive_finite(high) or not _positive_finite(close):
                        failed = ("INCOMPLETE_SOURCE", "INVALID_REQUIRED_PRICE")
                        break
                    future.append(r)
                if failed:
                    result.update(maturity_state=failed[0], reason=failed[1])
                    out.append(result)
                    continue
                if (base.get("source_valid") is not True or
                    base.get("identity_valid") is not True or
                    base.get("action_adjustment_valid") is not True or
                    not _positive_finite(base.get("close_price"))):
                    result.update(maturity_state="INCOMPLETE_SOURCE", reason="INVALID_CUTOFF_REFERENCE_PRICE_OR_PROVENANCE")
                    out.append(result)
                    continue
                ref = float(base["close_price"])
                result["high_return_pct"] = (max(float(r["high_price"]) for r in future) / ref - 1.0) * 100.0
                result["terminal_close_return_pct"] = (float(future[-1]["close_price"]) / ref - 1.0) * 100.0
                out.append(result)
    return out


def _positive_finite(value: Any) -> bool:
    try:
        x = float(value)
        return isfinite(x) and x > 0
    except (TypeError, ValueError):
        return False
