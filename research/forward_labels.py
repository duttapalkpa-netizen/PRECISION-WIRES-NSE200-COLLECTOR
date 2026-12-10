"""Research-only exact forward labels; not wired into production or existing backtests.

Rows must be normalized NSE symbol/date observations. The supplied session spine
must already be independently accepted from an official exchange calendar/source.
A missing symbol row on any expected session leaves that horizon immature; it is
never skipped in favor of the next available symbol row.
"""
from datetime import date
from math import isfinite


def _iso(value):
    return date.fromisoformat(str(value)[:10]).isoformat()


def calculate_forward_labels(rows, sessions, horizons=(1, 3, 5)):
    """Return copied rows with exact-session high-touch and terminal-close labels.

    Required row keys: SYMBOL, DATE, HIGH_PRICE, CLOSE_PRICE.
    Required sessions: strictly increasing, unique ISO dates.
    Emits MATURED_T{h}, T{h}_HIGH_PCT, T{h}_CLOSE_PCT and
    T{h}_OUTCOME_LAST_DATE for every requested horizon.
    """
    session_dates = [_iso(value) for value in sessions]
    if not session_dates or session_dates != sorted(set(session_dates)):
        raise ValueError("session spine must be non-empty, unique and strictly increasing")
    if any(not isinstance(h, int) or h < 1 for h in horizons):
        raise ValueError("horizons must be positive integers")

    session_index = {value: i for i, value in enumerate(session_dates)}
    by_symbol = {}
    normalized_rows = []

    for row in rows:
        symbol = str(row.get("SYMBOL", "")).strip().upper()
        if not symbol:
            raise ValueError("blank symbol")
        observed_date = _iso(row["DATE"])
        if observed_date not in session_index:
            raise ValueError(f"non-session price row: {symbol} {observed_date}")
        bucket = by_symbol.setdefault(symbol, {})
        if observed_date in bucket:
            raise ValueError(f"duplicate symbol/date: {symbol} {observed_date}")
        bucket[observed_date] = row
        normalized_rows.append((row, symbol, observed_date))

    output = []
    for row, symbol, cutoff in normalized_rows:
        try:
            base_close = float(row["CLOSE_PRICE"])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"invalid cutoff close: {symbol} {cutoff}") from exc
        if not isfinite(base_close) or base_close <= 0:
            raise ValueError(f"invalid cutoff close: {symbol} {cutoff}")

        result = dict(row)
        bucket = by_symbol[symbol]
        start = session_index[cutoff]

        for horizon in horizons:
            expected = session_dates[start + 1:start + horizon + 1]
            complete = len(expected) == horizon and all(d in bucket for d in expected)
            result[f"MATURED_T{horizon}"] = bool(complete)
            if not complete:
                result[f"T{horizon}_HIGH_PCT"] = None
                result[f"T{horizon}_CLOSE_PCT"] = None
                result[f"T{horizon}_OUTCOME_LAST_DATE"] = None
                continue

            try:
                highs = [float(bucket[d]["HIGH_PRICE"]) for d in expected]
                terminal_close = float(bucket[expected[-1]]["CLOSE_PRICE"])
            except (TypeError, ValueError, KeyError) as exc:
                raise ValueError(f"invalid forward price: {symbol} T{horizon}") from exc
            if (not all(isfinite(value) and value > 0 for value in highs)
                    or not isfinite(terminal_close) or terminal_close <= 0):
                raise ValueError(f"invalid forward price: {symbol} T{horizon}")

            result[f"T{horizon}_HIGH_PCT"] = (max(highs) / base_close - 1.0) * 100.0
            result[f"T{horizon}_CLOSE_PCT"] = (terminal_close / base_close - 1.0) * 100.0
            result[f"T{horizon}_OUTCOME_LAST_DATE"] = expected[-1]
        output.append(result)

    return output
