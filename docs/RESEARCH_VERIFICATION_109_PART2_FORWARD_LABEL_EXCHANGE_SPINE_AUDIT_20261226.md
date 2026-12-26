# PRECISION-WIRES V11.3 — Research Verification 109, Part-2
Date: 26-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Exact-session forward-label exchange-spine integrity audit

Decision: PART109_2_LABEL_BUILDER_HAS_UNSAFE_PANEL_DERIVED_SESSION_SPINE__NO_METRICS_PROMOTED

## 1. Continuity and scope
- Continued from Part-109/1 branch `research/part109-1-mii-archive-variant-receipt-audit-20261226`; reused its report and ledger findings.
- Re-read the Part-83 research-only label builder and its nine regression tests from branch `research/part83-session-spine-label-audit-20261225`.
- Source: `research/part83_exact_session_forward_labels.py`, blob SHA-1 `4d07a7e6f27aa24ebdd6fad8aca2a4410d52f82b`.
- Tests: `qa/test_part83_exact_session_forward_labels.py`, blob SHA-1 `9519af318f9776cf5874463a1099cac5ac330124`.
- This is a static/control-flow audit of research-only code. No NSE data access, collection, raw-file processing, PIT join, backtest, workflow dispatch, selector change or production integration was performed.

## 2. Existing controls confirmed
The implementation uses Decimal arithmetic, excludes cutoff-day high from the future maximum, uses exact future positions, isolates SERIES, rejects duplicate panel/cutoff keys, fails on missing cutoff rows, and censors a horizon when a required security HIGH_PRICE is absent. The nine existing regression tests cover these behaviours, including one-security missing-middle-session censoring and no-lookahead.

## 3. Critical defect — exchange session spine is inferred from panel dates
The implementation sets `spine = sorted(p["DATE"].unique().tolist())`. Therefore the exchange-wide session spine is not an independent calendar input; it is inferred from whichever dates happen to occur in the processed panel.

If an actual exchange session is absent for every symbol in the panel (for example, a whole-date ingestion gap), that date disappears from `spine`. Later dates are then compressed together. A horizon can be marked `MATURED_VALID` using the next h dates present in the panel even though those are not the next h actual exchange sessions. This can create false maturity and incorrect H+1/H+3/H+5 labels.

The existing missing-middle-session regression does not detect this case because the test deliberately retains symbol B on every date, so the panel-derived spine still contains the missing date for symbol A.

Required correction before any metric use: supply an explicit, independently validated exchange-session spine to the builder (or an equivalent immutable calendar object); reject panel dates outside it; require every cutoff and every future session to be present in that spine; and add a regression where a valid session is absent for all symbols in the panel but present in the explicit spine. The horizon must be censored, never compressed.

## 4. Additional semantic issue
`OBSERVED_FUTURE_SESSIONS` currently counts non-null HIGH_PRICE values, not observed security rows or actual exchange sessions. The field name overstates what is measured. Rename it to `NON_NULL_FUTURE_HIGH_COUNT` or separately report expected session count, security-row count, and non-null high count.

The builder also checks finiteness but does not reject zero/negative future HIGH_PRICE values. Add positive-price validation or explicitly censor/reject invalid OHLC rows under the project data contract before accepting labels.

## 5. QA / acceptance
- Static source review: PASS (source and test identities read from GitHub).
- Existing nine regression cases: prior ledger records PASS; not rerun in this part.
- Whole-date exchange-session omission regression: MISSING / NOT_TESTED; defect demonstrated by direct control-flow analysis.
- Exchange-session spine authority: NOT_ESTABLISHED by this function.
- Part-83 processed-panel metrics: DIAGNOSTIC_ONLY; no promotion.
- PIT membership, source/vintage, per-session ISIN continuity: BLOCKED.
- Fixed Rolling Backtest and matured H+1/H+3/H+5 stock-capture acceptance: NOT_VALIDATED.
- Final Acceptance: BLOCKED.

## 6. Part-109/2 outcome and next action
The audit itself is complete and has identified a high-impact correctness defect. The existing label builder must not be treated as a certified fixed-session label engine until the explicit exchange-spine correction and regression pass. Next permissible work is an isolated research-only patch and regression suite using an already-held, independently verified session calendar; if no authoritative calendar artifact is available, the patch can be tested with synthetic fixtures only for code behaviour, while all real-market metrics remain NOT_VALIDATED. No synthetic market observations may be introduced.

## 7. Invariants
₹0; public/free official sources only; no fabricated data, guessed mappings, forward-fill, proxy promotion or look-ahead. No institutional application or outbound contact. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 × 12), IPO-PLX V2 and separate GCR remain unchanged. UNKNOWN is neither PASS nor FAIL.
