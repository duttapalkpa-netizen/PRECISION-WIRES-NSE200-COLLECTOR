# PRECISION-WIRES V11.3 — Research Verification 107, Part-10
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Scope:** Research-only exact exchange-session label acceptance contract for the frozen January-2026 Week-2 Fixed Rolling Backtest. No Engine A–E / CORE-672 rebuild; no production code change.

## Decision
`PART10_EXACT_SESSION_LABEL_CONTRACT_DEFINED_RESEARCH_ONLY__OFFICIAL_RAW_0_OF_30__PIT_AND_VINTAGE_BLOCKED__BACKTEST_NOT_RUN`

## 1. Continuity preflight and reuse
- Re-read the main Master Continuity Ledger, Part-9 report and QA, and Part-8 fixed-window report/addendum.
- Searched Library for the frozen Jan-2026 raw session set, dated PIT MII/security identity, and immutable Run #416 H+5 reconciliation evidence. No qualifying new January raw payload, PIT vintage evidence, or Run #416 immutable artifacts surfaced.
- Reused frozen 30-session scope, Part-8 source-code static finding, Part-9 seven-file Git blob audit and prior raw-session acquisition results. No duplicate Engine A–E, CORE-672, canonical 200-session panel or Part-88 work.

## 2. Part-10 source verification
- Re-fetched `pipeline/walk_forward_backtest.py` from the default branch. Git blob SHA-1: `d085f7a2d35a88b4c4eaba65144a429a06961b09`, matching the Part-8 recorded source identity.
- Current `future_outcomes()` still constructs each horizon from per-symbol `shift(-1)` followed by `rolling(h, min_periods=1).max()`. It does not explicitly join observations to an exchange-wide T+1…T+h session spine, and permits partial non-null windows.
- Consequence: missing middle sessions for an individual symbol can compress the effective horizon; incomplete future windows can still yield numeric labels. This is a label-validity defect, not evidence of profitable or unprofitable trades.
- Rechecked the already identified official public NSE symbol-change CSV URL once through the available web reader; it was not accessible through that reader. Exact indexed searches for January 2026 daily Full Bhavcopy/MII filenames returned no results. These are retrieval limitations only, not proof that files do not exist. No guessed URL or mirror was used.

## 3. Exact-session label contract (research-only; no implementation)
### 3.1 Session spine
1. Build one authoritative, ordered exchange-wide trading-session calendar from the original official NSE daily report evidence covering the complete window.
2. Store each session's official date, source filename/URL as actually observed, retrieval timestamp and timezone semantics, byte count, SHA-256, embedded DATE1 and QA disposition.
3. A symbol's missing row must remain missing/UNKNOWN. Never compress time with per-symbol row shifts, forward-fill, synthetic rows or date relabelling.

### 3.2 Cutoff and horizon mapping
For a cutoff session T, map H+1, H+3 and H+5 to the first, third and fifth subsequent dates in the exchange-wide session spine—not the next 1/3/5 rows for that symbol.
- H+1 window: exactly [T+1].
- H+3 window: exactly [T+1, T+2, T+3].
- H+5 window: exactly [T+1, T+2, T+3, T+4, T+5].
- Every required session must be within the observed source boundary and have valid symbol-level evidence. If any required session is absent, unresolved, invalid, or lacks a defensible official non-trading/status record, label is UNKNOWN/CENSORED; do not calculate a partial maximum.
- For valid fully observed windows, calculate target touch from the maximum HIGH_PRICE over exactly those sessions relative to cutoff CLOSE_PRICE. Preserve a separately defined close-based outcome only if the study specification explicitly requires it.

### 3.3 Point-in-time eligibility and training
- Determine symbol eligibility, SYMBOL/SERIES/ISIN identity and corporate-action continuity as of cutoff T using dated, cutoff-available official evidence.
- Require at least 20 verified prior exchange sessions for feature history; per-symbol gaps cannot be silently counted as observed sessions.
- A training row is usable at cutoff T only when its complete label horizon has matured strictly before T and all identity/source-vintage gates pass.
- Keep RAW_DATE_ONLY and ELIGIBLE_UNIVERSE populations separate. UNKNOWN identity or membership is not silently included as eligible or treated as a negative outcome.

### 3.4 Required invariant tests before any execution
- **Calendar mapping:** synthetic test fixture only in unit tests (never in research data) proves H+1/H+3/H+5 use exchange session indexes, including weekends/holidays.
- **Missing middle session:** deleting one symbol-session row must yield UNKNOWN/CENSORED, not a shorter compressed horizon.
- **Partial maturity:** last 1–4 future sessions must not create H+5 numeric labels.
- **Boundary maturity:** no cutoff can be evaluated until all five subsequent exchange sessions are observed and verified.
- **Identity:** symbol rename, series change, ISIN change, suspension and relisting must not be silently joined across identities.
- **Leakage:** feature rows use information available no later than T; model training includes only labels matured before T; evaluation outcomes never enter fit/calibration.
- **Population conservation:** raw rows = eligible + excluded + unresolved, with explicit reasons and integer counts.
- **Serialization:** CSV/JSON values and counts match exactly using Decimal-safe comparison; include explicit numerator, denominator and NULL/UNKNOWN counts.
- **Target reporting:** report 2%, 5%, 10%, 15%, 20% separately by H+1/H+3/H+5 where fully matured; gross target-touch must remain separate from cost-aware replay.

These are proposed acceptance tests only. No code was changed and no tests were run in Part-10.

## 4. Frozen January-2026 Week-2 gate status
| Gate | Current status |
|---|---|
| Frozen scope: 20 warm-up + 5 cutoffs + 5 forward sessions | PASS (reused) |
| Original official NSE raw files | 0/30 — BLOCKED |
| Per-session SHA-256 / embedded DATE1 / schema QA | NOT RUN |
| Date-aligned PIT MII membership and SYMBOL/SERIES/ISIN continuity | NOT ESTABLISHED |
| Exchange-wide session spine | NOT ACCEPTED |
| Exact matured H+1/H+3/H+5 labels | NOT RUN |
| Source vintage / cutoff availability | UNKNOWN |
| Run #416 H+5 JSON/CSV 613 vs 616 reconciliation | OPEN |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| Prospective 2%–20% mover performance | UNKNOWN / NOT ACCEPTED |

## 5. Priority and next action
- **100/100:** obtain the actual date-selected official NSE All Reports responses and all 30 original frozen-session files with retrieval receipts; independently hash and validate embedded dates/schema; establish dated PIT MII/identity.
- Only after those gates pass, implement and test the exact-session label contract in a separately authorized research-only branch, reconcile H+5 immutable artifacts, then run the frozen window.
- Do not run the backtest on the current canonical panel or partial data; do not change production ranking/selector.

## 6. Invariants
₹0 spend; free official sources only; no paid APIs, external contact, guessed URL, mirror substitution, synthetic research rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling, workflow dispatch, merge or production integration. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
