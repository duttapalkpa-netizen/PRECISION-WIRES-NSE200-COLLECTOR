"""Research-only exact exchange-session forward labels.

This module consumes an already available processed panel and a frozen set of
(CUT_OFF, SYMBOL[, SERIES]) keys. It performs no collection, model fitting,
ranking, NSE access, or production imports.

A label is MATURED_VALID only when every one of the next h dates on the
exchange-wide session spine exists for that exact security identity and has a
finite HIGH_PRICE. Missing sessions are UNKNOWN_CENSORED; later observations
never slide into a missing date.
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
    return out


def build_exact_forward_labels(panel: pd.DataFrame,
                                cutoffs: pd.DataFrame,
                                horizons=(1, 3, 5)) -> pd.DataFrame:
    """Return one exact forward-label row per cutoff/security/horizon.

    Required panel columns: SYMBOL, DATE, HIGH_PRICE, CLOSE_PRICE. SERIES is
    used when present; otherwise it is treated as the single identity series.
    Required cutoff columns: CUT_OFF, SYMBOL; SERIES is optional only when a
    symbol maps to exactly one series in the panel.
    """
    required_panel = {"SYMBOL", "DATE", "HIGH_PRICE", "CLOSE_PRICE"}
    required_cutoffs = {"CUT_OFF", "SYMBOL"}
    if not required_panel.issubset(panel.columns):
        raise AssertionError(f"panel missing columns: {sorted(required_panel-set(panel.columns))}")
    if not required_cutoffs.issubset(cutoffs.columns):
        raise AssertionError(f"cutoffs missing columns: {sorted(required_cutoffs-set(cutoffs.columns))}")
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

    spine = sorted(p["DATE"].unique().tolist())
    spine_index = {date: i for i, date in enumerate(spine)}
    if len(spine_index) != len(spine):
        raise AssertionError("duplicate exchange session date")

    high_map, close_map = {}, {}
    cols = p[["SYMBOL", "SERIES", "DATE", "HIGH_PRICE", "CLOSE_PRICE"]]
    for symbol, series, date, high_raw, close_raw in cols.itertuples(index=False, name=None):
        key = (symbol, series, date)
        high_map[key] = None if pd.isna(high_raw) or str(high_raw).strip() == "" else _dec(high_raw, "HIGH_PRICE")
        close_map[key] = None if pd.isna(close_raw) or str(close_raw).strip() == "" else _dec(close_raw, "CLOSE_PRICE")

    output = []
    for cutoff, symbol, series in c[["CUT_OFF", "SYMBOL", "SERIES"]].itertuples(index=False, name=None):
        if cutoff not in spine_index:
            raise AssertionError(f"cutoff not on exchange session spine: {cutoff}")
        key = (symbol, series, cutoff)
        if key not in close_map:
            raise AssertionError(f"cutoff security row missing from panel: {key}")
        close = close_map[key]
        if close is None or close <= 0:
            raise AssertionError(f"invalid cutoff close for {key}: {close}")
        base = spine_index[cutoff]
        for h in horizons:
            future_dates = spine[base + 1:base + h + 1]
            highs = [high_map.get((symbol, series, date)) for date in future_dates]
            full = len(future_dates) == h and len(highs) == h and all(v is not None for v in highs)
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
                "OBSERVED_FUTURE_SESSIONS": sum(v is not None for v in highs),
                "MATURITY_STATUS": status,
                "FUTURE_MAX_HIGH": high_text,
                "FUTURE_HIGH_PCT": pct_text,
            })
    return pd.DataFrame(output)
