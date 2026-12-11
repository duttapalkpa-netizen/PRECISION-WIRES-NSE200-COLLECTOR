"""Versioned, research-only bridge from legacy CORE-672 records to PIT-DL-CANONICAL/1.0.

The adapter never invents provenance or turns diagnostic outcomes into hard gates.
CORE-672 evidence remains a separate diagnostic surface because the canonical
filter schema has no STEP_ID dimension.
"""
from __future__ import annotations

CANONICAL_VERSION = "PIT-DL-CANONICAL/1.0"
LEGACY_FILTER_STATES = {"POSITIVE", "NEGATIVE", "UNKNOWN"}


def audit_envelope(expected_symbols_by_cutoff, decisions):
    """Classify completeness separately from row validation; empty is not success."""
    rows = list(decisions)
    if expected_symbols_by_cutoff is None:
        return {"status": "BLOCKED_UNKNOWN", "reason_code": "UNIVERSE_MEMBERSHIP_UNKNOWN",
                "decision_rows": len(rows), "universe_symbols": None}
    expected = {str(k): {str(s).strip().upper() for s in v}
                for k, v in expected_symbols_by_cutoff.items()}
    count = sum(len(v) for v in expected.values())
    if count == 0:
        return {"status": "BLOCKED_UNKNOWN", "reason_code": "EMPTY_EXPECTED_UNIVERSE_NOT_PROVEN",
                "decision_rows": len(rows), "universe_symbols": 0}
    if not rows:
        return {"status": "BLOCKED_UNKNOWN", "reason_code": "ZERO_ROW_AUDIT",
                "decision_rows": 0, "universe_symbols": count}
    return {"status": "READY_FOR_ROW_QA", "reason_code": "DATED_UNIVERSE_DECLARED",
            "decision_rows": len(rows), "universe_symbols": count}


def map_eligibility(legacy_status, universe_status, exclusion_reason=None):
    """Conservative mapping; unsupported or conflicting legacy states stay UNKNOWN."""
    if legacy_status == "EXCLUDED" and str(exclusion_reason or "").strip():
        return "FAIL"
    if legacy_status == "INCLUDED" and universe_status == "PASS":
        return "PASS"
    return "UNKNOWN"


def adapt_core672_diagnostics(rows):
    """Preserve all 56x12 slots and legacy tri-state labels without hard-gate coercion."""
    out = []
    seen = set()
    for row in rows:
        step, filt = row.get("STEP_ID"), row.get("FILTER_ID")
        if not isinstance(step, int) or not 1 <= step <= 56:
            raise ValueError("STEP_ID_OUT_OF_RANGE")
        if not isinstance(filt, int) or not 1 <= filt <= 12:
            raise ValueError("FILTER_ID_OUT_OF_RANGE")
        status = row.get("FILTER_STATUS")
        if status not in LEGACY_FILTER_STATES:
            raise ValueError("INVALID_LEGACY_FILTER_STATUS")
        key = (row.get("RUN_ID"), row.get("CUTOFF_DATE"), row.get("SYMBOL"), step, filt)
        if key in seen:
            raise ValueError("DUPLICATE_CORE672_COMPOSITE_SLOT")
        seen.add(key)
        out.append({
            "run_id": row.get("RUN_ID"), "cutoff_date": row.get("CUTOFF_DATE"),
            "symbol": row.get("SYMBOL"), "step_id": step, "filter_id": filt,
            "diagnostic_status": status, "evidence_value": row.get("EVIDENCE_VALUE"),
            "source_file": row.get("SOURCE_FILE"), "source_sha256": row.get("SOURCE_SHA256"),
            "asof_utc": row.get("ASOF_UTC"), "canonical_hard_gate": False,
            "mapping_status": "UNMAPPED_DIAGNOSTIC_PRESERVED",
        })
    return out
