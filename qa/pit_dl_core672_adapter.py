"""Explicit research-only adapter from legacy CORE-672 diagnostics to PIT-DL-CANONICAL/1.0.

No implicit status conversion is performed. A mapping table must be supplied by
an approved, versioned decision; otherwise canonical filter status stays UNKNOWN.
"""
from __future__ import annotations

from collections import Counter
from typing import Mapping, Iterable

CANONICAL_FILTER_STATES = {"PASS", "FAIL", "UNKNOWN", "NOT_APPLICABLE"}
LEGACY_STATES = {"POSITIVE", "NEGATIVE", "UNKNOWN"}


def _valid_sha(value: object) -> bool:
    s = str(value or "").strip().lower()
    return len(s) == 64 and all(c in "0123456789abcdef" for c in s)


def validate_core672_composite_slots(rows: Iterable[Mapping[str, object]]) -> dict:
    """Require 56x12 unique STEP_ID/FILTER_ID composite slots per run/cutoff/symbol."""
    data = list(rows)
    issues = []
    seen = set()
    groups = {}
    for i, row in enumerate(data):
        try:
            step, filt = int(row.get("STEP_ID")), int(row.get("FILTER_ID"))
        except (TypeError, ValueError):
            issues.append(f"row[{i}]:invalid_step_or_filter_id")
            continue
        if step not in range(1, 57) or filt not in range(1, 13):
            issues.append(f"row[{i}]:step_or_filter_out_of_range:{step}:{filt}")
            continue
        group = (row.get("RUN_ID"), row.get("CUTOFF_DATE"), str(row.get("SYMBOL", "")).strip().upper())
        key = group + (step, filt)
        if key in seen:
            issues.append(f"duplicate_composite_slot:{key}")
        seen.add(key)
        groups.setdefault(group, set()).add((step, filt))
        if row.get("FILTER_STATUS") not in LEGACY_STATES:
            issues.append(f"row[{i}]:invalid_legacy_filter_status")
    for group, slots in groups.items():
        if len(slots) != 672:
            issues.append(f"composite_slot_count_mismatch:{group}:{len(slots)}!=672")
    return {"status": "PASS" if not issues else "FAIL", "groups": len(groups),
            "rows": len(data), "issues": issues, "production_eligible": False}


def adapt_legacy_filter_rows(
    rows: Iterable[Mapping[str, object]],
    status_mapping: Mapping[str, str] | None = None,
) -> dict:
    """Convert rows without losing diagnostic identity or silently guessing status."""
    data = list(rows)
    mapping = dict(status_mapping or {})
    invalid = {k: v for k, v in mapping.items()
               if k not in LEGACY_STATES or v not in CANONICAL_FILTER_STATES}
    if invalid:
        raise ValueError(f"invalid_status_mapping:{invalid}")
    output = []
    issues = []
    for i, row in enumerate(data):
        try:
            step, filt = int(row["STEP_ID"]), int(row["FILTER_ID"])
        except (KeyError, TypeError, ValueError):
            issues.append(f"row[{i}]:missing_or_invalid_step_filter_id")
            continue
        legacy = row.get("FILTER_STATUS")
        if legacy not in LEGACY_STATES:
            issues.append(f"row[{i}]:invalid_legacy_filter_status")
            continue
        mapped = mapping.get(str(legacy), "UNKNOWN")
        reason = "EXPLICIT_VERSIONED_MAPPING" if str(legacy) in mapping else "LEGACY_MAPPING_NOT_CONFIGURED"
        source_hash = row.get("SOURCE_SHA256")
        source_file = str(row.get("SOURCE_FILE") or "").strip()
        if mapped == "PASS" and (not _valid_sha(source_hash) or not source_file):
            mapped = "UNKNOWN"
            reason = "PASS_MAPPING_WITHOUT_SOURCE_PROVENANCE"
        if mapped == "UNKNOWN" and not reason:
            reason = "LEGACY_STATUS_UNKNOWN"
        output.append({
            "cutoff_session": str(row.get("CUTOFF_DATE") or ""),
            "symbol": str(row.get("SYMBOL") or "").strip().upper(),
            "filter_id": f"S{step:02d}:F{filt:02d}",
            "filter_status": mapped,
            "observed_value": row.get("EVIDENCE_VALUE"),
            "threshold": None,
            "operator": None,
            "reason_code": reason,
            "evidence_source_id": source_file or None,
            "source_timestamp_utc": row.get("ASOF_UTC") or None,
            "source_vintage": row.get("PRICE_SOURCE_FILE") or None,
            "source_sha256": source_hash if _valid_sha(source_hash) else None,
            "step_id": step,
            "legacy_filter_id": filt,
            "legacy_filter_status": legacy,
            "run_id": row.get("RUN_ID"),
            "adapter_version": "PIT-DL-CORE672-ADAPTER/1.0",
        })
    return {
        "status": "PASS" if not issues else "FAIL",
        "adapter_version": "PIT-DL-CORE672-ADAPTER/1.0",
        "rows": output,
        "issues": issues,
        "mapping_applied": sorted(mapping.items()),
        "unmapped_legacy_statuses": sorted({r.get("FILTER_STATUS") for r in data
                                            if r.get("FILTER_STATUS") in LEGACY_STATES
                                            and r.get("FILTER_STATUS") not in mapping}),
        "production_eligible": False,
    }
