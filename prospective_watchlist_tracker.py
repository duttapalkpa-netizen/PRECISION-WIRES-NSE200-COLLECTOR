#!/usr/bin/env python3
"""Audit-only prospective ledger. Requires a hash-verified official NSE session spine."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import pandas as pd

PICKS_DEFAULT = Path("outputs/prospective/latest_picks.csv")
PRICES_DEFAULT = Path("data/processed/nse_eq_200_sessions.csv")
LEDGER_DEFAULT = Path("outputs/prospective/watchlist_ledger.csv")
SESSIONS_DEFAULT = Path("data/reference/nse_trading_sessions.csv")
SESSION_MANIFEST_DEFAULT = Path("data/reference/nse_trading_sessions_manifest.json")
SELECTORS = {"CURRENT_WINNER_PROB", "P10_P20_MEAN"}
KEY = ["CUT_OFF", "SYMBOL", "SELECTOR"]
OUTCOME_COLUMNS = [
    "T1_HIGH_PCT", "T3_HIGH_PCT", "T5_HIGH_PCT",
    "T5_H1_HIT", "T10_H3_HIT", "T20_H5_HIT",
    "MATURED_T1", "MATURED_T3", "MATURED_T5",
    "T1_OUTCOME_LAST_DATE", "T3_OUTCOME_LAST_DATE", "T5_OUTCOME_LAST_DATE",
    "OUTCOME_LAST_DATE",
]
COLUMNS = [
    "CUT_OFF", "SYMBOL", "SELECTOR", "WATCH_RANK", "BASE_RANK",
    "SELECTION_SCORE_VALUE", "PICK_SOURCE_SHA256", *OUTCOME_COLUMNS,
]

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def load_session_spine(path: Path, manifest_path: Path) -> list[pd.Timestamp]:
    if not path.is_file() or not manifest_path.is_file():
        raise SystemExit("BLOCKED: official NSE session spine or manifest missing")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"BLOCKED: session manifest unreadable: {exc}")
    required = {"calendar_type", "version", "source", "source_url", "retrieved_at", "sha256"}
    if required - set(manifest):
        raise SystemExit("BLOCKED: session manifest missing provenance fields")
    if str(manifest["calendar_type"]).lower() != "official_nse":
        raise SystemExit("BLOCKED: calendar is not declared official_nse")
    source_url = str(manifest["source_url"]).strip().lower()
    if not (source_url.startswith("https://www.nseindia.com/") or
            source_url.startswith("https://nsearchives.nseindia.com/")):
        raise SystemExit("BLOCKED: session spine source is not an approved official NSE domain")
    if not str(manifest["version"]).strip() or not str(manifest["retrieved_at"]).strip():
        raise SystemExit("BLOCKED: session manifest version/retrieval timestamp is empty")
    actual_hash = sha256_file(path)
    if str(manifest["sha256"]).lower() != actual_hash:
        raise SystemExit("BLOCKED: session spine SHA-256 does not match manifest")
    try:
        frame = pd.read_csv(path)
        if "DATE" not in frame.columns or frame.empty:
            raise ValueError("DATE column missing or empty")
        dates = pd.to_datetime(frame["DATE"], errors="raise").dt.normalize()
    except Exception as exc:
        raise SystemExit(f"BLOCKED: session spine invalid: {exc}")
    if dates.duplicated().any():
        raise SystemExit("BLOCKED: duplicate dates in session spine")
    if not dates.is_monotonic_increasing:
        raise SystemExit("BLOCKED: session spine is not strictly chronological")
    return list(dates)

def outcome(prices: pd.DataFrame, cutoff: str, symbol: str,
            sessions: list[pd.Timestamp]) -> dict:
    ct = pd.to_datetime(cutoff, errors="raise").normalize()
    if ct not in sessions:
        raise ValueError(f"cutoff {cutoff} is not in official session spine")
    d = prices[prices["SYMBOL"].astype(str).str.upper().eq(str(symbol).upper())].copy()
    if d.empty:
        return {}
    d["DATE"] = pd.to_datetime(d["DATE"], errors="raise").dt.normalize()
    if d["DATE"].duplicated().any():
        raise ValueError(f"duplicate price date for {symbol}")
    if not d["DATE"].is_monotonic_increasing:
        raise ValueError(f"out-of-order price rows for {symbol}")
    if not d["DATE"].isin(sessions).all():
        raise ValueError(f"non-session price row for {symbol}")
    rows = d.set_index("DATE")
    if ct not in rows.index:
        return {}
    close = pd.to_numeric(pd.Series([rows.loc[ct, "CLOSE_PRICE"]]), errors="coerce").iloc[0]
    if pd.isna(close) or close <= 0:
        raise ValueError(f"invalid cutoff close for {symbol}")
    start = sessions.index(ct)
    result = {}
    for h in (1, 3, 5):
        expected = sessions[start + 1:start + h + 1]
        if len(expected) != h or any(day not in rows.index for day in expected):
            result[f"MATURED_T{h}"] = False
            result[f"T{h}_HIGH_PCT"] = None
            continue
        highs = pd.to_numeric(rows.loc[expected, "HIGH_PRICE"], errors="coerce")
        if highs.isna().any() or (highs <= 0).any():
            raise ValueError(f"invalid HIGH_PRICE within T{h} horizon for {symbol}")
        pct = float((highs.max() / close - 1.0) * 100.0)
        result[f"T{h}_HIGH_PCT"] = pct
        result[f"MATURED_T{h}"] = True
        result[f"T{h}_OUTCOME_LAST_DATE"] = expected[-1].date().isoformat()
        hit_col, threshold = {1: ("T5_H1_HIT", 5.0), 3: ("T10_H3_HIT", 10.0),
                              5: ("T20_H5_HIT", 20.0)}[h]
        result[hit_col] = pct >= threshold
    if result.get("MATURED_T5"):
        result["OUTCOME_LAST_DATE"] = result["T5_OUTCOME_LAST_DATE"]
    return result

def run_tracker(picks_path=PICKS_DEFAULT, prices_path=PRICES_DEFAULT,
                ledger_path=LEDGER_DEFAULT, sessions_path=SESSIONS_DEFAULT,
                sessions_manifest_path=SESSION_MANIFEST_DEFAULT):
    picks_path, prices_path, ledger_path, sessions_path, sessions_manifest_path = map(
        Path, (picks_path, prices_path, ledger_path, sessions_path, sessions_manifest_path))
    sessions = load_session_spine(sessions_path, sessions_manifest_path)
    for path in (picks_path, prices_path):
        if not path.is_file():
            raise SystemExit(f"Required input missing: {path}")
    picks = pd.read_csv(picks_path, dtype={"SYMBOL": str, "SELECTOR": str})
    prices = pd.read_csv(prices_path, dtype={"SYMBOL": str})
    need_picks = {"CUT_OFF", "SYMBOL", "SELECTOR", "WATCH_RANK", "BASE_RANK", "SELECTION_SCORE_VALUE"}
    need_prices = {"DATE", "SYMBOL", "CLOSE_PRICE", "HIGH_PRICE"}
    if need_picks - set(picks.columns):
        raise SystemExit(f"Picks missing columns: {sorted(need_picks - set(picks.columns))}")
    if need_prices - set(prices.columns):
        raise SystemExit(f"Prices missing columns: {sorted(need_prices - set(prices.columns))}")
    picks["CUT_OFF"] = pd.to_datetime(picks["CUT_OFF"], errors="raise").dt.date.astype(str)
    picks = picks[picks["SELECTOR"].isin(SELECTORS)].copy()
    if picks.empty:
        raise SystemExit("No rows for frozen selectors CURRENT_WINNER_PROB / P10_P20_MEAN")
    if picks.duplicated(KEY).any():
        raise SystemExit("Duplicate pick keys in latest picks input")
    prices["SYMBOL"] = prices["SYMBOL"].astype(str).str.upper()
    prices["DATE"] = pd.to_datetime(prices["DATE"], errors="raise").dt.normalize()
    src_hash = sha256_file(picks_path)
    additions = []
    for r in picks.to_dict("records"):
        additions.append({
            "CUT_OFF": r["CUT_OFF"], "SYMBOL": str(r["SYMBOL"]).upper(), "SELECTOR": r["SELECTOR"],
            "WATCH_RANK": int(r["WATCH_RANK"]), "BASE_RANK": int(r["BASE_RANK"]),
            "SELECTION_SCORE_VALUE": float(r["SELECTION_SCORE_VALUE"]), "PICK_SOURCE_SHA256": src_hash,
        })
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    ledger = pd.read_csv(ledger_path, dtype={"CUT_OFF": str, "SYMBOL": str, "SELECTOR": str}) if ledger_path.exists() else pd.DataFrame(columns=COLUMNS)
    for c in COLUMNS:
        if c not in ledger.columns:
            ledger[c] = pd.NA
    ledger = ledger[COLUMNS]
    if not ledger.empty and ledger.duplicated(KEY).any():
        raise SystemExit("Existing ledger has duplicate keys; refusing to mutate")
    existing = set(map(tuple, ledger[KEY].astype(str).to_numpy())) if not ledger.empty else set()
    appended = [r for r in additions if tuple(str(r[k]) for k in KEY) not in existing]
    if appended:
        ledger = pd.concat([ledger, pd.DataFrame(appended)], ignore_index=True)
    # Legacy outcomes lack calendar proof; invalidate and recompute them against this spine.
    for col in OUTCOME_COLUMNS:
        ledger[col] = pd.NA
    for ix, row in ledger.iterrows():
        try:
            result = outcome(prices, str(row["CUT_OFF"]), str(row["SYMBOL"]), sessions)
        except ValueError as exc:
            raise SystemExit(f"BLOCKED: {exc}")
        for col, value in result.items():
            ledger.at[ix, col] = value
    ledger = ledger[COLUMNS].sort_values(KEY).reset_index(drop=True)
    ledger.to_csv(ledger_path, index=False)
    unresolved = {f"T{h}": int(ledger[f"MATURED_T{h}"].astype(str).str.lower().ne("true").sum()) for h in (1, 3, 5)}
    print(f"LEDGER={ledger_path} rows={len(ledger)} appended={len(appended)} unresolved={unresolved}")
    return ledger

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--picks", default=str(PICKS_DEFAULT))
    p.add_argument("--prices", default=str(PRICES_DEFAULT))
    p.add_argument("--ledger", default=str(LEDGER_DEFAULT))
    p.add_argument("--sessions", default=str(SESSIONS_DEFAULT))
    p.add_argument("--sessions-manifest", default=str(SESSION_MANIFEST_DEFAULT))
    a = p.parse_args()
    run_tracker(a.picks, a.prices, a.ledger, a.sessions, a.sessions_manifest)

if __name__ == "__main__":
    main()
