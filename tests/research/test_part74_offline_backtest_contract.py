"""Part-74 code-only regression tests; no market data is loaded or emitted.

The fixtures below are software test cases only, not NSE observations or backtest results.
"""
from __future__ import annotations

import unittest
from datetime import date


def next_session_open(cutoff: date, sessions: list[dict]) -> dict:
    ordered = sorted(sessions, key=lambda x: x["date"])
    dates = [x["date"] for x in ordered]
    if len(dates) != len(set(dates)):
        raise ValueError("duplicate session date")
    future = [x for x in ordered if x["date"] > cutoff]
    if not future:
        raise ValueError("no next session")
    row = future[0]
    if row.get("open") is None or row["open"] <= 0:
        raise ValueError("invalid next-session open")
    return row


def pit_row_eligible(row: dict, cutoff: date) -> bool:
    return bool(
        row.get("date") == cutoff
        and row.get("active_eligible") is True
        and row.get("symbol")
        and row.get("series")
        and row.get("isin")
    )


def features_asof(rows: list[dict], cutoff: date) -> list[dict]:
    return [r for r in rows if r["date"] <= cutoff]


def evaluate_path(entry: float, highs: list[float], lows: list[float],
                  closes: list[float], target_pct: float,
                  stop_pct: float = 3.0) -> dict:
    if entry <= 0 or not (len(highs) == len(lows) == len(closes)):
        raise ValueError("invalid prices or horizon arrays")
    if not highs:
        raise ValueError("unmatured/empty horizon")
    target = entry * (1.0 + target_pct / 100.0)
    stop = entry * (1.0 - stop_pct / 100.0)
    for i, (high, low) in enumerate(zip(highs, lows), start=1):
        hit_target = high >= target
        hit_stop = low <= stop
        if hit_target and hit_stop:
            return {"status": "AMBIGUOUS_SAME_BAR", "session_index": i,
                    "exit_price": None, "exit_reason": None}
        if hit_stop:
            return {"status": "STOP", "session_index": i,
                    "exit_price": stop, "exit_reason": "STOP_3PCT"}
        if hit_target:
            return {"status": "TARGET", "session_index": i,
                    "exit_price": target, "exit_reason": "INTRADAY_HIGH_TARGET"}
    return {"status": "HORIZON_CLOSE", "session_index": len(closes),
            "exit_price": closes[-1], "exit_reason": "HORIZON_CLOSE"}


class Part74ContractTests(unittest.TestCase):
    def test_entry_is_next_trading_session_open_not_cutoff_close(self):
        rows = [
            {"date": date(2026, 1, 5), "open": 100.0},
            {"date": date(2026, 1, 6), "open": 103.0},
        ]
        self.assertEqual(next_session_open(date(2026, 1, 5), rows)["open"], 103.0)

    def test_duplicate_session_spine_fails_closed(self):
        d = date(2026, 1, 6)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            next_session_open(date(2026, 1, 5), [{"date": d, "open": 10.0},
                                                 {"date": d, "open": 11.0}])

    def test_pit_requires_cutoff_active_eligible_and_full_identity(self):
        d = date(2026, 1, 5)
        good = {"date": d, "active_eligible": True, "symbol": "TEST",
                "series": "EQ", "isin": "TESTISIN"}
        self.assertTrue(pit_row_eligible(good, d))
        self.assertFalse(pit_row_eligible({**good, "isin": None}, d))
        self.assertFalse(pit_row_eligible({**good, "active_eligible": False}, d))
        self.assertFalse(pit_row_eligible(good, date(2026, 1, 6)))

    def test_post_cutoff_rows_do_not_enter_feature_view(self):
        cutoff = date(2026, 1, 5)
        base = [{"date": cutoff, "close": 100.0}]
        with_future = base + [{"date": date(2026, 1, 6), "close": 999999.0}]
        self.assertEqual(features_asof(base, cutoff), features_asof(with_future, cutoff))

    def test_intraday_high_can_trigger_target_without_close_confirmation(self):
        result = evaluate_path(100.0, [102.5], [100.0], [100.5], 2.0)
        self.assertEqual(result["status"], "TARGET")
        self.assertEqual(result["exit_reason"], "INTRADAY_HIGH_TARGET")

    def test_three_percent_stop_precedes_later_target(self):
        result = evaluate_path(100.0, [100.5, 103.0], [96.9, 99.0],
                               [98.0, 102.0], 2.0)
        self.assertEqual(result["status"], "STOP")
        self.assertEqual(result["session_index"], 1)

    def test_same_bar_target_and_stop_is_unknown_not_guessed(self):
        result = evaluate_path(100.0, [103.0], [96.0], [100.0], 2.0)
        self.assertEqual(result["status"], "AMBIGUOUS_SAME_BAR")
        self.assertIsNone(result["exit_price"])

    def test_no_target_or_stop_exits_at_horizon_close(self):
        result = evaluate_path(100.0, [100.5, 101.0], [99.5, 98.5],
                               [100.2, 99.0], 2.0)
        self.assertEqual(result["status"], "HORIZON_CLOSE")
        self.assertEqual(result["exit_price"], 99.0)

    def test_unmatured_horizon_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "unmatured"):
            evaluate_path(100.0, [], [], [], 2.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
