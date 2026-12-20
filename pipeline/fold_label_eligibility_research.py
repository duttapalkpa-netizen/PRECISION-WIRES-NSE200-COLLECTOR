"""Research-only fold eligibility and per-horizon target classification.

This module is intentionally not imported by production walk-forward code.
Synthetic rows belong only in isolated unit tests.
"""
from __future__ import annotations

from datetime import date, datetime
from math import isfinite
from typing import Any, Iterable, Mapping


def _date(value: Any, field: str) -> date:
    if not isinstance(value, str):
        raise ValueError(f"{field} must be an ISO date string")
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"{field} must be an ISO date string") from exc


def _timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        return None
    return parsed


def evaluate_fold_horizon(
    *,
    fold_cutoff: str,
    fold_cutoff_at: str,
    horizon: int,
    expected_sessions: Iterable[str],
    observations: Iterable[Mapping[str, Any]],
    feature_vintage_timestamps: Iterable[str],
    threshold_pct: float,
) -> dict[str, Any]:
    """Return a fail-closed, per-horizon fold label.

    A valid label requires exactly H distinct expected exchange sessions,
    one validated observation per expected session, label_end_session < T,
    every observation availability timestamp <= T, and every feature/source
    vintage timestamp <= T. Rows outside the exact expected-session set are
    ignored, so later mutations cannot change an already closed fold.
    """
    if horizon not in (1, 3, 5):
        raise ValueError("horizon must be one of 1, 3, 5")
    cutoff = _date(fold_cutoff, "fold_cutoff")
    cutoff_ts = _timestamp(fold_cutoff_at)
    if cutoff_ts is None or cutoff_ts.date() != cutoff:
        raise ValueError("fold_cutoff_at must be a timezone-aware timestamp on fold_cutoff")
    expected = list(expected_sessions)
    expected_dates = [_date(x, "expected_session") for x in expected]
    if len(expected) != horizon or expected_dates != sorted(set(expected_dates)):
        raise ValueError("expected_sessions must contain exactly H unique ascending dates")
    if not isfinite(float(threshold_pct)):
        raise ValueError("threshold_pct must be finite")

    label_end = expected_dates[-1]
    base = {
        "horizon": horizon,
        "fold_cutoff": fold_cutoff,
        "label_end_session": expected[-1],
        "state": "MATURED_VALID",
        "target": None,
        "reason": None,
    }
    if label_end >= cutoff:
        base.update(state="POST_CUTOFF", reason="LABEL_END_NOT_STRICTLY_BEFORE_FOLD_CUTOFF")
        return base

    # Ignore revisions first published after this fold cutoff. They must not
    # retroactively change the training label for an already closed fold.
    rows_by_session: dict[str, list[Mapping[str, Any]]] = {}
    expected_set = set(expected)
    for row in observations:
        session = row.get("session_date")
        if session in expected_set:
            rows_by_session.setdefault(str(session), []).append(row)

    eligible_by_session: dict[str, list[Mapping[str, Any]]] = {}
    post_cutoff_seen = False
    for session, session_rows in rows_by_session.items():
        for row in session_rows:
            available_at = _timestamp(row.get("available_at"))
            if available_at is None:
                base.update(state="AVAILABILITY_UNKNOWN", reason="LABEL_AVAILABILITY_TIMESTAMP_UNKNOWN")
                return base
            if available_at > cutoff_ts:
                post_cutoff_seen = True
                continue
            eligible_by_session.setdefault(session, []).append(row)

    counts = [len(eligible_by_session.get(session, [])) for session in expected]
    if sum(counts) == 0:
        if post_cutoff_seen:
            base.update(state="POST_CUTOFF", reason="LABEL_PUBLISHED_AFTER_FOLD_CUTOFF")
        else:
            base.update(state="IMMATURE_FUTURE", reason="NO_FUTURE_OBSERVATIONS")
        return base
    if any(count != 1 for count in counts):
        if post_cutoff_seen and any(count == 0 for count in counts):
            base.update(state="POST_CUTOFF", reason="EXPECTED_LABEL_ONLY_AVAILABLE_AFTER_FOLD_CUTOFF")
        else:
            base.update(state="INCOMPLETE_SOURCE", reason="MISSING_OR_DUPLICATE_EXPECTED_SESSION")
        return base

    selected = [eligible_by_session[session][0] for session in expected]
    if any(row.get("source_valid") is not True for row in selected):
        base.update(state="INCOMPLETE_SOURCE", reason="SOURCE_NOT_VALIDATED")
        return base
    if any(row.get("identity_valid") is not True for row in selected):
        base.update(state="IDENTITY_UNRESOLVED", reason="SECURITY_IDENTITY_NOT_VALIDATED")
        return base
    if any(row.get("action_adjustment_valid") is not True for row in selected):
        base.update(state="ACTION_ADJUSTMENT_UNRESOLVED", reason="PRICE_BASIS_NOT_VALIDATED")
        return base

    availability = [_timestamp(row.get("available_at")) for row in selected]
    if any(ts is None for ts in availability):
        base.update(state="AVAILABILITY_UNKNOWN", reason="LABEL_AVAILABILITY_TIMESTAMP_UNKNOWN")
        return base
    if any(ts > cutoff_ts for ts in availability if ts is not None):
        base.update(state="POST_CUTOFF", reason="LABEL_PUBLISHED_AFTER_FOLD_CUTOFF")
        return base

    vintages = list(feature_vintage_timestamps)
    parsed_vintages = [_timestamp(ts) for ts in vintages]
    if not parsed_vintages or any(ts is None for ts in parsed_vintages):
        base.update(state="AVAILABILITY_UNKNOWN", reason="FEATURE_VINTAGE_TIMESTAMP_UNKNOWN")
        return base
    if any(ts > cutoff_ts for ts in parsed_vintages if ts is not None):
        base.update(state="POST_CUTOFF", reason="FEATURE_VINTAGE_AFTER_FOLD_CUTOFF")
        return base

    returns = []
    for row in selected:
        value = row.get("high_return_pct")
        try:
            number = float(value)
        except (TypeError, ValueError):
            base.update(state="INCOMPLETE_SOURCE", reason="INVALID_OUTCOME_VALUE")
            return base
        if not isfinite(number):
            base.update(state="INCOMPLETE_SOURCE", reason="INVALID_OUTCOME_VALUE")
            return base
        returns.append(number)

    maximum = max(returns)
    base.update(target=int(maximum >= float(threshold_pct)), outcome_return_pct=maximum)
    return base
