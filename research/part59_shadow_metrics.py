"""Part-59 research-only shadow metrics; production pipeline is untouched."""
from __future__ import annotations
from research.part58_metric_population_contract import TARGETS, build_eligible_metric_rows


def _keyed(rows, label):
    out = {}
    for row in rows:
        if not row.get("CUT_OFF") or not row.get("SYMBOL"):
            raise ValueError(f"{label} row missing CUT_OFF/SYMBOL")
        key = (str(row["CUT_OFF"]), str(row["SYMBOL"]))
        if key in out:
            raise ValueError(f"duplicate {label} key: {key}")
        out[key] = row
    return out


def build_shadow_metrics_report(raw_date_population, eligible_universe,
                                selected_predictions, *, targets=TARGETS):
    """Keep raw diagnostics separate; eligible population is the primary denominator."""
    raw = list(raw_date_population)
    eligible = list(eligible_universe)
    selected = list(selected_predictions)
    if not raw or not eligible or not selected:
        raise ValueError("raw, eligible, and selected populations must be non-empty")
    raw_by_key = _keyed(raw, "raw")
    eligible_by_key = _keyed(eligible, "eligible")
    selected_by_key = _keyed(selected, "selected")

    missing_raw = set(eligible_by_key) - set(raw_by_key)
    if missing_raw:
        raise ValueError(f"eligible keys absent from raw population: {sorted(missing_raw)[:3]}")
    for key, row in eligible_by_key.items():
        for _, column, _ in targets:
            if str(row.get(column, "")) != str(raw_by_key[key].get(column, "")):
                raise ValueError(f"raw/eligible outcome drift for {key}, {column}")
    outside_eligible = set(selected_by_key) - set(eligible_by_key)
    if outside_eligible:
        raise ValueError(f"selected keys outside eligible universe: {sorted(outside_eligible)[:3]}")

    raw_metrics = build_eligible_metric_rows(raw, selected, targets=targets)
    eligible_metrics = build_eligible_metric_rows(eligible, selected, targets=targets)
    rows = []
    for raw_row, eligible_row in zip(raw_metrics, eligible_metrics):
        if raw_row["target"] != eligible_row["target"]:
            raise AssertionError("target order mismatch")
        rows.append({
            "target": eligible_row["target"],
            "raw_diagnostic": raw_row,
            "eligible_primary": eligible_row,
            "parity": {
                "selected_precision_equal": raw_row["precision"] == eligible_row["precision"],
                "recall_denominator_equal": raw_row["universe_positives"] == eligible_row["universe_positives"],
                "base_rate_denominator_equal": raw_row["valid_label_rows"] == eligible_row["valid_label_rows"],
            },
        })
    return {
        "contract": "PART59_SHADOW_METRICS_V1",
        "primary_population": "eligible_scanner_universe",
        "diagnostic_population": "raw_date_only_population_not_comparable_as_scanner_recall",
        "raw_rows": len(raw),
        "eligible_rows": len(eligible),
        "raw_rows_outside_eligible": len(raw) - len(eligible),
        "eligible_keys_subset_of_raw": True,
        "selected_rows": len(selected),
        "targets": rows,
    }
