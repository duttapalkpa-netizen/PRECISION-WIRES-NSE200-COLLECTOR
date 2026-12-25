"""Research-only eligible-population metric contract for Part-58.

Never imported by the production selector or walk-forward backtest.
CSV decimal text is compared with Decimal so values immediately below a
threshold are not rounded across it by a parser.
"""
from __future__ import annotations
from decimal import Decimal, InvalidOperation
from typing import Iterable, Mapping

TARGETS = (
    ("T5_H1", "FUT1_HIGH_PCT", Decimal("5")),
    ("T10_H3", "FUT3_HIGH_PCT", Decimal("10")),
    ("T20_H5", "FUT5_HIGH_PCT", Decimal("20")),
)


def _value(value):
    if value is None:
        return None
    raw = str(value).strip()
    if raw.lower() in {"", "nan", "none", "null"}:
        return None
    try:
        out = Decimal(raw)
    except InvalidOperation as exc:
        raise ValueError(f"invalid outcome value: {value!r}") from exc
    if not out.is_finite():
        return None
    return out


def build_eligible_metric_rows(eligible_universe: Iterable[Mapping],
                               selected_predictions: Iterable[Mapping], *, targets=TARGETS):
    """Compute recall/base rate on the exact eligible universe, never raw all_by_date."""
    universe = list(eligible_universe)
    selected = list(selected_predictions)
    if not universe or not selected:
        raise ValueError("eligible universe and selected predictions must be non-empty")

    def keyed(rows, label):
        result = {}
        for row in rows:
            if not row.get("CUT_OFF") or not row.get("SYMBOL"):
                raise ValueError(f"{label} row missing CUT_OFF/SYMBOL")
            key = (str(row["CUT_OFF"]), str(row["SYMBOL"]))
            if key in result:
                raise ValueError(f"duplicate {label} key: {key}")
            result[key] = row
        return result

    u = keyed(universe, "eligible universe")
    s = keyed(selected, "selected")
    extra = set(s) - set(u)
    if extra:
        raise ValueError(f"selected keys outside eligible universe: {sorted(extra)[:3]}")

    output = []
    for target, column, threshold in targets:
        uvals = [_value(row.get(column)) for row in universe]
        svals = [_value(row.get(column)) for row in selected]
        for key, selected_row in s.items():
            if _value(selected_row.get(column)) != _value(u[key].get(column)):
                raise ValueError(f"selected outcome differs from eligible-universe row for {target}: {key}")
        valid = [v for v in uvals if v is not None]
        if any(v is None for v in svals):
            raise ValueError(f"selected row has censored/unknown label for {target}")
        positives = sum(v >= threshold for v in valid)
        tp = sum(v >= threshold for v in svals)
        selected_rows = len(selected)
        valid_rows = len(valid)
        censored = len(universe) - valid_rows
        fp = selected_rows - tp
        fn = positives - tp
        if tp > positives:
            raise ValueError(f"selected TP exceeds eligible positives for {target}")
        output.append({
            "target": target, "universe_rows": len(universe),
            "valid_label_rows": valid_rows, "censored_unknown_rows": censored,
            "universe_positives": positives, "selected_rows": selected_rows,
            "tp": tp, "fp": fp, "fn": fn,
            "precision": tp / selected_rows if selected_rows else None,
            "recall": tp / positives if positives else None,
            "base_rate": positives / valid_rows if valid_rows else None,
        })
    return output
