"""Research-only exact exchange-session forward labels with an explicit calendar.

No collection, model fitting, ranking, NSE access, or production imports.
The caller must supply an independently verified ordered exchange-session spine.
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
import pandas as pd


def _dec(value, field: str) -> Decimal:
    try:
        out = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        raise AssertionError(f"invalid {field}: {value!r}")
    if not out.is_finite():
        raise AssertionError(f"non-finite {field}: {value!r}")
    if out <= 0:
        raise AssertionError(f"non-positive {field}: {value!r}")
    return out


def build_exact_forward_labels(
    panel: pd.DataFrame,
    cutoffs: pd.DataFrame,
    exchange_sessions,
    horizons=(1, 3, 5),
) -> pd.DataFrame:
    """Build labels against an explicit, ordered, independent session spine.

    exchange_sessions must be a sequence of canonical YYYY-MM-DD session dates
    from an independently verified exchange calendar. It is never inferred
    from panel dates. A whole-date panel omission therefore remains a missing
    session row and cannot compress a horizon.

    Required panel columns: SYMBOL, DATE, HIGH_PRICE, CLOSE_PRICE.
    Optional SERIES is part of security identity when present.
    Required cutoff columns: CUT_OFF, SYMBOL; optional SERIES.
    """
    required_panel = {"SYMBOL", "DATE", "HIGH_PRICE", "CLOSE_PRICE"}
    required_cutoffs = {"CUT_OFF", "SYMBOL"}
    if not required_panel.issubset(panel.columns):
        raise AssertionError(f"panel missing columns: {sorted(required_panel-set(panel.columns))}")
    if not required_cutoffs.issubset(cutoffs.columns):
        raise AssertionError(f"cutoffs missing columns: {sorted(required_cutoffs-set(cutoffs.columns))}")
    if exchange_sessions is None:
        raise AssertionError("independent exchange_sessions is required")
    spine = [str(d) for d in list(exchange_sessions)]
    if not spine:
        raise AssertionError("exchange session spine is empty")
    if len(set(spine)) != len(spine):
        raise AssertionError("duplicate exchange session date")
    if spine != sorted(spine):
        raise AssertionError("exchange session spine must be strictly ascending")
    if any(len(d) != 10 or d[4] != "-" or d[7] != "-" for d in spine):
        raise AssertionError("exchange session dates must use YYYY-MM-DD")
    if not horizons or any(not isinstance(h, int) or h < 1 for h in horizons):
        raise AssertionError("horizons must be positive integers")
    if len(set(horizons)) != len(horizons):
        raise AssertionError("duplicate horizons")

    p, c = panel.copy(), cutoffs.copy()
    p["SYMBOL"], p["DATE"] = p["SYMBOL"].astype(str), p["DATE"].astype(str)
    if "SERIES" not in p.columns:
        p["SERIES"] = "__SINGLE_SERIES__"
    p["SERIES"] = p["SERIES"].astype(str)
    c["SYMBOL"], c["CUT_OFF"] = c["SYMBOL"].astype(str), c["CUT_OFF"].astype(str)
    if "SERIES" not in c.columns:
        series_per_symbol = p.groupby("SYMBOL")["SERIES"].nunique()
        ambiguous = [s for s in c["SYMBOL"].unique()
                     if int(series_per_symbol.get(s, 0)) > 1]
        if ambiguous:
            raise AssertionError(f"cutoff SERIES required for multi-series symbols: {ambiguous[:5]}")
        symbol_series = p.groupby("SYMBOL")["SERIES"].first().to_dict()
        c["SERIES"] = c["SYMBOL"].map(symbol_series)
    c["SERIES"] = c["SERIES"].astype(str)

    if p.duplicated(["SYMBOL", "SERIES", "DATE"]).any():
        raise AssertionError("duplicate panel SYMBOL+SERIES+DATE key")
    if c.duplicated(["CUT_OFF", "SYMBOL", "SERIES"]).any():
        raise AssertionError("duplicate cutoff key")
    outside = sorted(set(p["DATE"]) - set(spine))
    if outside:
        raise AssertionError(f"panel contains dates outside exchange spine: {outside[:5]}")

    spine_index = {date: i for i, date in enumerate(spine)}
    high_map, close_map = {}, {}
    for symbol, series, date, high_raw, close_raw in p[
        ["SYMBOL", "SERIES", "DATE", "HIGH_PRICE", "CLOSE_PRICE"]
    ].itertuples(index=False, name=None):
        key = (symbol, series, date)
        high_map[key] = None if pd.isna(high_raw) or str(high_raw).strip() == "" else _dec(high_raw, "HIGH_PRICE")
        close_map[key] = None if pd.isna(close_raw) or str(close_raw).strip() == "" else _dec(close_raw, "CLOSE_PRICE")

    output = []
    for cutoff, symbol, series in c[["CUT_OFF", "SYMBOL", "SERIES"]].itertuples(index=False, name=None):
        if cutoff not in spine_index:
            raise AssertionError(f"cutoff not on independent exchange session spine: {cutoff}")
        key = (symbol, series, cutoff)
        if key not in close_map:
            raise AssertionError(f"cutoff security row missing from panel: {key}")
        close = close_map[key]
        if close is None:
            raise AssertionError(f"cutoff close missing for {key}")
        base = spine_index[cutoff]
        for h in horizons:
            future_dates = spine[base + 1:base + h + 1]
            security_rows = [((symbol, series, date) in high_map) for date in future_dates]
            highs = [high_map.get((symbol, series, date)) for date in future_dates]
            non_null_high_count = sum(v is not None for v in highs)
            full = (
                len(future_dates) == h
                and len(security_rows) == h
                and all(security_rows)
                and non_null_high_count == h
            )
            if full:
                future_high = max(highs)
                pct = (future_high / close - Decimal("1")) * Decimal("100")
                status = "MATURED_VALID"
                pct_text = format(pct, "f")
                high_text = format(future_high, "f")
            else:
                status = "UNKNOWN_CENSORED"
                pct_text = None
                high_text = None
            output.append({
                "CUT_OFF": cutoff,
                "SYMBOL": symbol,
                "SERIES": series,
                "HORIZON_SESSIONS": h,
                "EXPECTED_FUTURE_SESSIONS": h,
                "OBSERVED_SECURITY_ROWS": sum(security_rows),
                "NON_NULL_FUTURE_HIGH_COUNT": non_null_high_count,
                "MATURITY_STATUS": status,
                "FUTURE_MAX_HIGH": high_text,
                "FUTURE_HIGH_PCT": pct_text,
            })
    return pd.DataFrame(output)
