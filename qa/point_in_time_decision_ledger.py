"""Research-only QA for a point-in-time full-universe decision ledger.

This validates evidence completeness and state semantics. It does not calculate
signals, rank securities, or modify any production selector.
"""
from __future__ import annotations

from datetime import datetime, timezone
from math import isfinite
from typing import Iterable, Mapping

DECISION_KEY = ("cutoff_session", "symbol")
FILTER_KEY = ("cutoff_session", "symbol", "filter_id")
STATES = {"PASS", "FAIL", "UNKNOWN"}
FILTER_STATES = STATES | {"NOT_APPLICABLE"}
SELECTION_STATES = {"SELECTED", "NOT_SELECTED", "BLOCKED_UNKNOWN"}
REQUIRED_DECISION_FIELDS = {
    "cutoff_session", "symbol", "isin", "security_master_snapshot_sha256",
    "raw_dataset_sha256", "source_manifest_sha256", "source_vintage",
    "decision_asof_utc", "feature_max_source_timestamp_utc", "code_sha",
    "config_sha", "selector_id", "selector_version", "identity_status",
    "data_provenance_status", "universe_status", "eligibility_status",
    "eligibility_reason_code", "selection_status", "rank", "score",
    "selection_reason_code",
}
REQUIRED_FILTER_FIELDS = {
    "cutoff_session", "symbol", "filter_id", "filter_status",
    "observed_value", "threshold", "operator", "reason_code",
    "evidence_source_id", "source_timestamp_utc", "source_vintage",
    "source_sha256",
}


def _valid_sha(value: object) -> bool:
    s = str(value or "").strip().lower()
    return len(s) == 64 and all(c in "0123456789abcdef" for c in s)


def _timestamp(value: object):
    if value in (None, "", "UNKNOWN"):
        return None
    try:
        d = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if d.tzinfo is None or d.utcoffset() != timezone.utc.utcoffset(d):
            return None
        return d
    except (TypeError, ValueError):
        return None


def validate_audit_envelope(
    decisions: Iterable[Mapping[str, object]],
    filter_evidence: Iterable[Mapping[str, object]],
    expected_symbols_by_cutoff: Mapping[str, Iterable[str]] | None,
    membership_evidence_by_cutoff: Mapping[str, Mapping[str, object]] | None,
    required_filter_ids: Iterable[str],
) -> dict:
    """Validate dated universe evidence before row QA; never pass an empty universe."""
    ds, fs = list(decisions), list(filter_evidence)
    if not expected_symbols_by_cutoff:
        return {
            "status": "BLOCKED_UNKNOWN",
            "scope": "RESEARCH_ONLY_POINT_IN_TIME_LEDGER_ENVELOPE",
            "blocker_code": "UNIVERSE_MEMBERSHIP_UNKNOWN",
            "decision_rows": len(ds),
            "filter_evidence_rows": len(fs),
            "expected_universe_symbols": 0,
            "issues": ["expected_symbols_by_cutoff_missing_or_empty"],
            "production_eligible": False,
        }
    evidence_map = membership_evidence_by_cutoff or {}
    envelope_issues = []
    for cutoff, symbols in expected_symbols_by_cutoff.items():
        normalized = {str(s).strip().upper() for s in symbols if str(s).strip()}
        ev = evidence_map.get(str(cutoff))
        if not normalized:
            envelope_issues.append(f"empty_expected_universe:{cutoff}")
            continue
        if not isinstance(ev, Mapping):
            envelope_issues.append(f"membership_evidence_missing:{cutoff}")
            continue
        if ev.get("status") != "PASS":
            envelope_issues.append(f"membership_evidence_not_pass:{cutoff}")
        if str(ev.get("cutoff_session", "")) != str(cutoff):
            envelope_issues.append(f"membership_cutoff_mismatch:{cutoff}")
        if not _valid_sha(ev.get("source_sha256")):
            envelope_issues.append(f"membership_source_hash_invalid:{cutoff}")
        if not str(ev.get("source_url") or "").strip():
            envelope_issues.append(f"membership_source_url_missing:{cutoff}")
        if _timestamp(ev.get("retrieved_at_utc")) is None:
            envelope_issues.append(f"membership_retrieval_timestamp_invalid:{cutoff}")
    if envelope_issues:
        return {
            "status": "BLOCKED_UNKNOWN",
            "scope": "RESEARCH_ONLY_POINT_IN_TIME_LEDGER_ENVELOPE",
            "blocker_code": "UNIVERSE_MEMBERSHIP_UNKNOWN",
            "decision_rows": len(ds),
            "filter_evidence_rows": len(fs),
            "expected_universe_symbols": sum(
                len({str(s).strip().upper() for s in v if str(s).strip()})
                for v in expected_symbols_by_cutoff.values()
            ),
            "issues": envelope_issues,
            "production_eligible": False,
        }
    if not ds:
        return {
            "status": "FAIL",
            "scope": "RESEARCH_ONLY_POINT_IN_TIME_LEDGER_ENVELOPE",
            "blocker_code": "DECISION_ROWS_MISSING_AFTER_MEMBERSHIP_ACCEPTANCE",
            "decision_rows": 0,
            "filter_evidence_rows": len(fs),
            "expected_universe_symbols": sum(len(set(v)) for v in expected_symbols_by_cutoff.values()),
            "issues": ["zero_decision_rows_with_accepted_membership"],
            "production_eligible": False,
        }
    result = validate_decision_ledger(ds, fs, expected_symbols_by_cutoff, required_filter_ids)
    result["scope"] = "RESEARCH_ONLY_POINT_IN_TIME_LEDGER_ENVELOPE"
    result["membership_evidence_cutoffs"] = sorted(str(k) for k in expected_symbols_by_cutoff)
    result["production_eligible"] = False
    return result


def validate_decision_ledger(
    decisions: Iterable[Mapping[str, object]],
    filter_evidence: Iterable[Mapping[str, object]],
    expected_symbols_by_cutoff: Mapping[str, Iterable[str]],
    required_filter_ids: Iterable[str],
) -> dict:
    """Fail closed on missing symbol rows, duplicate keys, or incomplete evidence."""
    ds, fs = list(decisions), list(filter_evidence)
    issues = []
    required_filters = set(required_filter_ids)
    expected = {
        str(c): {str(s).strip().upper() for s in symbols}
        for c, symbols in expected_symbols_by_cutoff.items()
    }
    seen_decisions = set()
    observed_by_cutoff = {}
    for i, row in enumerate(ds):
        missing = REQUIRED_DECISION_FIELDS - set(row)
        if missing:
            issues.append(f"decision[{i}]:missing_fields:{','.join(sorted(missing))}")
            continue
        cutoff = str(row["cutoff_session"])
        symbol = str(row["symbol"]).strip().upper()
        key = (cutoff, symbol)
        if not symbol or key in seen_decisions:
            issues.append(f"decision[{i}]:blank_or_duplicate_key:{cutoff}:{symbol}")
        seen_decisions.add(key)
        observed_by_cutoff.setdefault(cutoff, set()).add(symbol)

        for field in ("identity_status", "data_provenance_status", "universe_status", "eligibility_status"):
            if row[field] not in STATES:
                issues.append(f"decision[{i}]:invalid_{field}:{row[field]}")
        if row["selection_status"] not in SELECTION_STATES:
            issues.append(f"decision[{i}]:invalid_selection_status:{row['selection_status']}")
        if row["identity_status"] == "PASS" and not str(row["isin"]).strip():
            issues.append(f"decision[{i}]:identity_pass_without_isin")
        if row["data_provenance_status"] == "PASS":
            for field in ("raw_dataset_sha256", "source_manifest_sha256", "code_sha", "config_sha"):
                if not _valid_sha(row[field]):
                    issues.append(f"decision[{i}]:provenance_pass_without_valid_{field}")
        decision_time = _timestamp(row["decision_asof_utc"])
        feature_time = _timestamp(row["feature_max_source_timestamp_utc"])
        if decision_time is None:
            issues.append(f"decision[{i}]:invalid_or_timezone_missing_decision_timestamp")
        if row["feature_max_source_timestamp_utc"] not in (None, "", "UNKNOWN"):
            if feature_time is None:
                issues.append(f"decision[{i}]:invalid_feature_timestamp")
            elif decision_time and feature_time > decision_time:
                issues.append(f"decision[{i}]:feature_timestamp_after_decision_asof")
        if row["selection_status"] == "SELECTED":
            if any(row[f] != "PASS" for f in ("identity_status", "data_provenance_status", "universe_status", "eligibility_status")):
                issues.append(f"decision[{i}]:selected_without_all_hard_gates_pass")
            try:
                if int(row["rank"]) < 1 or not isfinite(float(row["score"])):
                    raise ValueError
            except (TypeError, ValueError):
                issues.append(f"decision[{i}]:selected_without_valid_rank_and_score")
        if row["selection_status"] == "BLOCKED_UNKNOWN":
            if not any(row[f] == "UNKNOWN" for f in ("identity_status", "data_provenance_status", "universe_status", "eligibility_status")):
                issues.append(f"decision[{i}]:blocked_unknown_without_unknown_gate")

    for cutoff, symbols in expected.items():
        actual = observed_by_cutoff.get(cutoff, set())
        for symbol in sorted(symbols - actual):
            issues.append(f"missing_universe_symbol:{cutoff}:{symbol}")
        for symbol in sorted(actual - symbols):
            issues.append(f"unexpected_universe_symbol:{cutoff}:{symbol}")

    seen_filters = set()
    filter_symbols = {}
    for i, row in enumerate(fs):
        missing = REQUIRED_FILTER_FIELDS - set(row)
        if missing:
            issues.append(f"filter[{i}]:missing_fields:{','.join(sorted(missing))}")
            continue
        cutoff = str(row["cutoff_session"])
        symbol = str(row["symbol"]).strip().upper()
        fid = str(row["filter_id"])
        key = (cutoff, symbol, fid)
        if key in seen_filters:
            issues.append(f"filter[{i}]:duplicate_key:{cutoff}:{symbol}:{fid}")
        seen_filters.add(key)
        filter_symbols.setdefault((cutoff, symbol), set()).add(fid)
        status = row["filter_status"]
        if status not in FILTER_STATES:
            issues.append(f"filter[{i}]:invalid_status:{fid}:{status}")
        if status in {"UNKNOWN", "NOT_APPLICABLE"} and not str(row["reason_code"]).strip():
            issues.append(f"filter[{i}]:reason_required_for_{status}:{fid}")
        if status == "PASS" and not str(row["evidence_source_id"]).strip():
            issues.append(f"filter[{i}]:pass_without_evidence_source:{fid}")
        if status == "PASS" and not _valid_sha(row["source_sha256"]):
            issues.append(f"filter[{i}]:pass_without_source_sha256:{fid}")
        if row["source_timestamp_utc"] not in (None, "", "UNKNOWN"):
            if _timestamp(row["source_timestamp_utc"]) is None:
                issues.append(f"filter[{i}]:invalid_or_timezone_missing_source_timestamp:{fid}")

    for cutoff, symbols in expected.items():
        for symbol in symbols:
            actual = filter_symbols.get((cutoff, symbol), set())
            for fid in sorted(required_filters - actual):
                issues.append(f"missing_filter_evidence:{cutoff}:{symbol}:{fid}")
            for fid in sorted(actual - required_filters):
                issues.append(f"unexpected_filter_id:{cutoff}:{symbol}:{fid}")

    # A hard-gate failure dominates UNKNOWN; absent failures, any UNKNOWN blocks selection.
    filters_by_symbol = {}
    for row in fs:
        if all(k in row for k in FILTER_KEY):
            filters_by_symbol.setdefault((str(row["cutoff_session"]), str(row["symbol"]).upper()), []).append(row)
    decisions_by_key = {
        (str(r.get("cutoff_session")), str(r.get("symbol", "")).upper()): r for r in ds
    }
    for key, row in decisions_by_key.items():
        states = [x.get("filter_status") for x in filters_by_symbol.get(key, []) if x.get("filter_id") in required_filters]
        if "FAIL" in states and row.get("selection_status") == "SELECTED":
            issues.append(f"selected_despite_hard_filter_fail:{key[0]}:{key[1]}")
        unresolved = any(s in {"UNKNOWN", "NOT_APPLICABLE"} for s in states)
        if unresolved and "FAIL" not in states and row.get("selection_status") == "SELECTED":
            issues.append(f"selected_despite_unresolved_hard_filter:{key[0]}:{key[1]}")
        if unresolved and "FAIL" not in states and row.get("selection_status") != "BLOCKED_UNKNOWN":
            issues.append(f"unresolved_hard_filter_not_blocked:{key[0]}:{key[1]}")

    return {
        "status": "PASS" if not issues else "FAIL",
        "scope": "RESEARCH_ONLY_POINT_IN_TIME_LEDGER_QA",
        "decision_rows": len(ds),
        "filter_evidence_rows": len(fs),
        "expected_universe_symbols": sum(len(v) for v in expected.values()),
        "required_filter_ids": sorted(required_filters),
        "issues": issues,
        "production_eligible": False,
    }
