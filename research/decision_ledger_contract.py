"""Audit-only contract for a point-in-time, full-universe decision ledger.

This module defines the schema/validation boundary only. It does not alter or
invoke the production selector, RANKING_SCORE, CORE-672, or walk-forward engine.
"""
from __future__ import annotations

from collections import Counter

DECISION_COLUMNS = (
    "RUN_ID", "CUTOFF_DATE", "CUTOFF_ASOF_UTC",
    "SYMBOL", "ISIN", "SERIES",
    "UNIVERSE_STATUS", "UNIVERSE_SOURCE", "UNIVERSE_SOURCE_SHA256",
    "PRICE_SOURCE_FILE", "PRICE_SOURCE_SHA256", "PRICE_SOURCE_PUBLISHED_AT_UTC",
    "PRICE_SOURCE_RETRIEVED_AT_UTC",
    "DATA_STATUS", "FEATURE_STATUS", "HISTORY_DEPTH_AT_T",
    "ELIGIBILITY_STATUS", "EXCLUSION_REASON_CODES",
    "P5_H1", "P10_H3", "P20_H5", "WINNER_PROBABILITY",
    "READINESS", "NOT_YET_MOVED", "REPRICING_PRESSURE", "EXPANSION_READY",
    "EXHAUSTION", "STATE", "RANKING_SCORE", "RANK",
    "SELECTED_FLAG", "CONFIG_SHA256", "CODE_SHA256",
)

FILTER_COLUMNS = (
    "RUN_ID", "CUTOFF_DATE", "SYMBOL", "STEP_ID", "STEP_NAME",
    "FILTER_ID", "FILTER_NAME", "FILTER_STATUS", "EVIDENCE_VALUE",
    "EVIDENCE_UNIT", "SOURCE_FILE", "SOURCE_SHA256", "ASOF_UTC",
)

VALID_TRI_STATE = {"PASS", "FAIL", "UNKNOWN"}
VALID_ELIGIBILITY = {"INCLUDED", "EXCLUDED", "UNKNOWN"}
VALID_FILTER_STATUS = {"POSITIVE", "NEGATIVE", "UNKNOWN"}


def validate_decision_rows(rows):
    """Return fail-closed issues; missing provenance is never silently inferred."""
    issues = []
    keys = []
    for i, row in enumerate(rows):
        key = (row.get("CUTOFF_DATE"), row.get("SYMBOL"))
        keys.append(key)
        for col in ("RUN_ID", "CUTOFF_DATE", "SYMBOL", "CONFIG_SHA256", "CODE_SHA256"):
            if not str(row.get(col) or "").strip():
                issues.append(f"row[{i}]:missing_required:{col}")
        for col in ("CUTOFF_ASOF_UTC", "UNIVERSE_SOURCE", "UNIVERSE_SOURCE_SHA256",
                    "PRICE_SOURCE_FILE", "PRICE_SOURCE_SHA256",
                    "PRICE_SOURCE_PUBLISHED_AT_UTC", "PRICE_SOURCE_RETRIEVED_AT_UTC"):
            if not str(row.get(col) or "").strip():
                issues.append(f"row[{i}]:missing_provenance:{col}")
        for col in ("UNIVERSE_STATUS", "DATA_STATUS", "FEATURE_STATUS"):
            if row.get(col) not in VALID_TRI_STATE:
                issues.append(f"row[{i}]:invalid_or_missing_status:{col}")
        eligibility = row.get("ELIGIBILITY_STATUS")
        if eligibility not in VALID_ELIGIBILITY:
            issues.append(f"row[{i}]:invalid_or_missing_status:ELIGIBILITY_STATUS")
        if eligibility == "EXCLUDED" and not str(row.get("EXCLUSION_REASON_CODES") or "").strip():
            issues.append(f"row[{i}]:excluded_without_reason")
        if eligibility == "INCLUDED":
            if row.get("RANK") in (None, ""):
                issues.append(f"row[{i}]:included_without_rank")
            if row.get("SELECTED_FLAG") not in (True, False):
                issues.append(f"row[{i}]:included_without_selection_flag")
        if eligibility != "INCLUDED" and row.get("RANK") not in (None, ""):
            issues.append(f"row[{i}]:nonincluded_row_has_rank")
    counts = Counter(keys)
    for key, count in counts.items():
        if count > 1:
            issues.append(f"duplicate_cutoff_symbol:{key[0]}:{key[1]}:{count}")
    return {"status": "PASS" if not issues else "FAIL", "rows": len(rows), "issues": issues}


def validate_filter_rows(rows, expected_slots=672):
    """Validate long-form CORE-672 evidence without fabricating missing slots."""
    issues = []
    keys = []
    for i, row in enumerate(rows):
        keys.append((row.get("RUN_ID"), row.get("CUTOFF_DATE"), row.get("SYMBOL"),
                     row.get("STEP_ID"), row.get("FILTER_ID")))
        if row.get("FILTER_STATUS") not in VALID_FILTER_STATUS:
            issues.append(f"row[{i}]:invalid_or_missing_filter_status")
        if row.get("FILTER_STATUS") in {"POSITIVE", "NEGATIVE"} and row.get("EVIDENCE_VALUE") in (None, ""):
            issues.append(f"row[{i}]:classified_without_evidence_value")
        if row.get("FILTER_STATUS") == "UNKNOWN" and row.get("EVIDENCE_VALUE") not in (None, ""):
            issues.append(f"row[{i}]:unknown_with_unexplained_value")
    counts = Counter(keys)
    for key, count in counts.items():
        if count > 1:
            issues.append(f"duplicate_filter_slot:{key}:{count}")
    groups = {}
    for row in rows:
        group = (row.get("RUN_ID"), row.get("CUTOFF_DATE"), row.get("SYMBOL"))
        groups.setdefault(group, []).append(row)
    for group, group_rows in groups.items():
        if len(group_rows) != expected_slots:
            issues.append(f"filter_slot_count_mismatch:{group}:{len(group_rows)}!={expected_slots}")
        step_ids = {r.get("STEP_ID") for r in group_rows}
        filter_ids = {r.get("FILTER_ID") for r in group_rows}
        if expected_slots == 672 and (step_ids != set(range(1, 57)) or filter_ids != set(range(1, 13))):
            issues.append(f"core672_step_or_filter_coverage_mismatch:{group}")
    return {"status": "PASS" if not issues else "FAIL", "rows": len(rows), "issues": issues}
