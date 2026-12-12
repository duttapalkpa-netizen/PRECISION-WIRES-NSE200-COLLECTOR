"""Versioned, research-only adapter from legacy CORE-672 diagnostics to PIT-DL.

No selector, ranking, trade, or production hard-gate behavior is implemented.
Every diagnostic remains non-gating unless a separately approved versioned
allow-list is introduced in a future change.
"""
from __future__ import annotations

from datetime import datetime, timezone
from itertools import product
from typing import Iterable, Mapping

ADAPTER_ID = "CORE672-PITDL-ADAPTER/1.0"
CANONICAL_CONTRACT_ID = "PIT-DL-CANONICAL/1.0"
EXPECTED_SLOT_COUNT = 56 * 12
STATUS_MAP = {"POSITIVE": "PASS", "NEGATIVE": "FAIL", "UNKNOWN": "UNKNOWN"}
REQUIRED_LEGACY_FIELDS = {
    "RUN_ID", "CUTOFF_DATE", "SYMBOL", "STEP_ID", "FILTER_ID",
    "FILTER_STATUS", "EVIDENCE_VALUE", "EVIDENCE_UNIT", "SOURCE_FILE",
    "SOURCE_SHA256", "ASOF_UTC",
}


def _valid_sha(value: object) -> bool:
    value = str(value or "").strip().lower()
    return len(value) == 64 and all(c in "0123456789abcdef" for c in value)


def _valid_utc(value: object) -> bool:
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return parsed.tzinfo is not None and parsed.utcoffset() == timezone.utc.utcoffset(parsed)
    except (TypeError, ValueError):
        return False


def _slot_id(step_id: int, filter_id: int) -> str:
    return f"CORE672:S{step_id:02d}:F{filter_id:02d}"


def build_mapping_table() -> list[dict]:
    """Return the deterministic 672-slot mapping; all slots are diagnostic-only."""
    return [
        {
            "step_id": step_id,
            "legacy_filter_id": filter_id,
            "canonical_filter_id": _slot_id(step_id, filter_id),
            "status_mapping": dict(STATUS_MAP),
            "hard_gate": False,
            "adapter_id": ADAPTER_ID,
        }
        for step_id, filter_id in product(range(1, 57), range(1, 13))
    ]


def adapt_core672_filter_rows(
    rows: Iterable[Mapping[str, object]],
    source_vintage_by_cutoff: Mapping[str, str],
) -> dict:
    """Convert legacy diagnostic rows without losing status or slot identity.

    source_vintage_by_cutoff must contain an explicit source vintage for each
    cutoff. It is never inferred from cutoff date, run ID, or ASOF_UTC.
    """
    source_rows = list(rows)
    issues: list[str] = []
    output: list[dict] = []
    if not source_rows:
        issues.append("zero_diagnostic_rows")
    seen: set[tuple[str, str, int, int]] = set()
    slots_by_symbol: dict[tuple[str, str], set[tuple[int, int]]] = {}

    for index, row in enumerate(source_rows):
        missing = REQUIRED_LEGACY_FIELDS - set(row)
        if missing:
            issues.append(f"row[{index}]:missing_legacy_fields:{','.join(sorted(missing))}")
            continue

        cutoff = str(row["CUTOFF_DATE"]).strip()
        symbol = str(row["SYMBOL"]).strip().upper()
        try:
            step_id = int(row["STEP_ID"])
            filter_id = int(row["FILTER_ID"])
        except (TypeError, ValueError):
            issues.append(f"row[{index}]:invalid_slot_id")
            continue
        if not (1 <= step_id <= 56 and 1 <= filter_id <= 12):
            issues.append(f"row[{index}]:slot_out_of_range:{step_id}:{filter_id}")
            continue
        if not symbol:
            issues.append(f"row[{index}]:blank_symbol")
            continue

        key = (cutoff, symbol, step_id, filter_id)
        if key in seen:
            issues.append(f"row[{index}]:duplicate_composite_slot:{cutoff}:{symbol}:{step_id}:{filter_id}")
            continue
        seen.add(key)
        slots_by_symbol.setdefault((cutoff, symbol), set()).add((step_id, filter_id))

        legacy_status = str(row["FILTER_STATUS"]).strip().upper()
        if legacy_status not in STATUS_MAP:
            issues.append(f"row[{index}]:invalid_legacy_filter_status:{legacy_status}")
            continue
        canonical_status = STATUS_MAP[legacy_status]

        vintage = str(source_vintage_by_cutoff.get(cutoff, "")).strip()
        if not vintage:
            issues.append(f"row[{index}]:explicit_source_vintage_missing:{cutoff}")
        source_file = str(row["SOURCE_FILE"] or "").strip()
        if not source_file:
            issues.append(f"row[{index}]:source_file_missing")
        source_sha = str(row["SOURCE_SHA256"] or "").strip()
        if not _valid_sha(source_sha):
            issues.append(f"row[{index}]:source_sha256_missing_or_invalid")
        asof = str(row["ASOF_UTC"] or "").strip()
        if not asof:
            issues.append(f"row[{index}]:source_timestamp_missing")
        elif not _valid_utc(asof):
            issues.append(f"row[{index}]:source_timestamp_invalid_or_not_utc")
        if legacy_status == "UNKNOWN" and row["EVIDENCE_VALUE"] not in (None, ""):
            issues.append(f"row[{index}]:unknown_with_unexplained_evidence_value")

        output.append({
            "cutoff_session": cutoff,
            "symbol": symbol,
            "filter_id": _slot_id(step_id, filter_id),
            "filter_status": canonical_status,
            "observed_value": row["EVIDENCE_VALUE"],
            "threshold": None,
            "operator": None,
            "reason_code": f"LEGACY_{legacy_status}",
            "evidence_source_id": source_file,
            "source_timestamp_utc": asof or None,
            "source_vintage": vintage or "UNKNOWN",
            "source_sha256": source_sha,
            "step_id": step_id,
            "legacy_filter_id": filter_id,
            "legacy_filter_status": legacy_status,
            "legacy_evidence_unit": row["EVIDENCE_UNIT"],
            "legacy_run_id": str(row["RUN_ID"]),
            "adapter_id": ADAPTER_ID,
            "hard_gate": False,
        })

    expected_slots = set(product(range(1, 57), range(1, 13)))
    for (cutoff, symbol), actual_slots in sorted(slots_by_symbol.items()):
        missing_slots = sorted(expected_slots - actual_slots)
        if missing_slots:
            issues.append(
                f"incomplete_672_slots:{cutoff}:{symbol}:"
                f"present={len(actual_slots)}:missing={len(missing_slots)}"
            )

    if len(output) != len(source_rows):
        issues.append(f"row_count_mismatch:input={len(source_rows)}:output={len(output)}")
    return {
        "status": "PASS" if not issues else "FAIL",
        "adapter_id": ADAPTER_ID,
        "canonical_contract_id": CANONICAL_CONTRACT_ID,
        "input_rows": len(source_rows),
        "output_rows": len(output),
        "symbol_cutoff_groups": len(slots_by_symbol),
        "expected_slots_per_group": EXPECTED_SLOT_COUNT,
        "hard_gate_count": 0,
        "production_eligible": False,
        "issues": issues,
        "filter_evidence": output,
    }
