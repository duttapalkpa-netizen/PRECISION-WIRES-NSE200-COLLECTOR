# GCR Continuation 496 — RBI Turnover Confounder Suitability Audit
Date: 2026-12-08 (Asia/Kolkata)
Scope: Existing UAE crude event-study only; HPCL 2026-06-11, IOC 2026-07-29, HPCL 2026-08-13. Research-only.

## Preflight and immutable reuse
- Reopened current Master Continuity Ledger through C495 and C495 report.
- Reused C485 event-study data, C490 H0 reconciliation, C491 confounder audit, C492 UAE workbook audit, C493 FX/TIA audit, C494 RBI archive/methodology audit and C495 RBI turnover observations; no PASS work rerun.
- Inspected Library file GCR_UAE_EVENT_MARKET_ADJUSTED_RETURNS_20261208.csv (9 rows: 3 event anchors × BPCL/IOC/HINDPETRO) and exact C495 CSV/report read-back.
- No workflow dispatch, raw NSE recollection, paid source, PR merge, production integration or frozen-invariant change.

## C495 event-date turnover evidence reused
All values are provisional published RBI observations, USD million:
| Event date | Merchant FCY/INR spot P−S | Inter-bank FCY/INR spot P−S |
|---|---:|---:|
| 2026-06-11 | -1,168 | +1,109 |
| 2026-07-29 | +357 | +651 |
| 2026-08-13 | -991 | +879 |
These are arithmetic differences in transaction turnover, not exchange-rate changes, capital-flow direction or currency positioning. RBI releases were published after the corresponding event dates.

## Suitability assessment
- Variable identity: PASS as official RBI event-date daily FX transaction-turnover context (provisional published-page observation).
- Descriptive annotation: SUITABLE. It can be retained alongside the existing event anchors as retrospective event-day FX-market-activity context.
- Point-in-time predictor: NOT SUITABLE. Publication lag means the observations were not available at event time.
- Statistical confounder adjustment / causal coefficient: NOT AUTHORIZED. There are only three event-level turnover observations for three distinct event anchors; the 9 stock rows do not create 9 independent turnover observations. The current event-study CSV has no matched daily turnover series for each H+1/H+3/H+5 window, no defined control-panel turnover observations, and no raw turnover download bytes/hash.
- Adjacent-window expansion: NOT JUSTIFIED by the evidence currently specified in C495. No pre-specified adjacent-window definition was present in the C495 handoff; therefore no arbitrary ±1/±3/±5-day window was invented or collected.
- FX-rate adjustment: BLOCKED / NOT_TESTED. C493/C494 daily FBIL raw rate gaps remain unchanged.
- UAE-specific TIA extraction receipt: NOT_CAPTURED; unchanged.

## Decision
Keep C495 turnover as a separately labelled retrospective descriptive covariate/context field. Do not subtract, regress, weight, impute, or promote it as an FX-rate proxy; do not use it to claim causal adjustment or event-time predictability. No adjacent-window data acquisition is warranted unless the frozen C491 design is explicitly reopened with a documented, pre-specified window and matching control observations. C485 event-study outputs remain descriptive, not causal.

## Acceptance
- C495 event-date turnover evidence reuse: PASS.
- Confounder-candidate semantic classification: PASS.
- Descriptive context suitability: PASS_WITH_LIMITS.
- Point-in-time predictor suitability: NOT_SUITABLE.
- Statistical adjustment / causal impact: UNKNOWN / NOT_TESTED / NOT_AUTHORIZED.
- Adjacent-window expansion: NOT_REQUIRED_AT_THIS_STAGE.
- Overall GCR: PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.

## Next action
Do not repeat C485–C495. Resume only on a new evidence trigger: official daily FBIL raw bytes for the three event dates or a user-provided UAE-specific TIA extraction receipt/original export manifest. Preserve all source distinctions and frozen invariants.

₹0; official/free sources only; no fabricated rows/timestamps, proxy substitution, CAPTCHA bypass, paid source, production integration or external contact. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN neither PASS nor FAIL.
