# PRECISION-WIRES V11.3 — Nightly Rotation Backtest & Research Performance Review
Date: 2026-12-22 (Asia/Kolkata)  
Review cutoff: after the 22-Dec cash session; NSE EOD page checked at 21:57 IST  
Mode: observation-only; ₹0; no production changes

## 1. Ultimate 2% / 5% / 10% / 15% / 20% Stock-Capture Alert

Only fully matured, independently reconciled unique-symbol outcomes qualify. No target passed that gate in this review.

| Target | Horizon | Matured unique hits | Eligible unique misses | Evaluated unique denominator | Capture rate | Signal rows | Status |
|---|---|---:|---:|---:|---:|---:|---|
| +2% | H+1 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | BLOCKED |
| +5% | H+1 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT VALIDATED |
| +10% | H+3 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT VALIDATED |
| +15% | H+5 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | BLOCKED |
| +20% | H+5 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT VALIDATED |

Intraday high-touch, close-to-close hit and executable trade win remain separate; none is certified here. The earlier 7-symbol shadow result (2% H+1 high-touch 4/7) is a dated shadow cohort only. Previous 5%/10%/20% diagnostics remain NOT VALIDATED. No unique-symbol capture rate is inferred from row-level outputs.

## 2. Three independent performance tracks

### A. V11.4 Historical Behavioural Selector — NOT VALIDATED / NOT ADMISSIBLE
Reused the scheduled workflow artifact #17544614270 (Run #621 / run ID 51051604098; job 157624869357). Artifact ZIP SHA-256 independently recomputed and matched GitHub digest: `0dbe768cea19d2656e43ddbedc031c9c72b0439fef30d6d5c5dbc5a86a130db0`.

The artifact's `walk_forward_metrics.json` reports 100 cutoffs (2026-07-29 through 2026-12-15), 3,000 Top-30 signal rows and 1,315 unique symbols:
- +5% H+1: precision 23.57%, recall 2.895%, derived F1 5.156%.
- +10% H+3: precision 42.53%, recall 11.648%, derived F1 18.287%.
- +20% H+5: precision 19.67%, recall 26.613%, derived F1 22.618%.
- +2% and +15%: not represented in this artifact's target set.
These are artifact-reported row diagnostics, not accepted V11.4 performance. The artifact does not supply independently reconciled TP/FP/FN denominators or confidence intervals. Do not compare them as an improvement over the 21-Dec report: methodology, candidate population and series are not proven identical.

Full-universe probability output: 260,521 rows, 2,934 symbols, 100 cutoffs; 148 missing H+1 future-high labels. Future-high maxima include 880.84% (H+1) and 1,478.77% (H+5); these are outlier-review flags, not asserted errors or winners. The processed market panel has 512,050 rows, 200 distinct DATE values (2026-03-18 to 2026-12-22), and 3,033 symbols. Coverage file has 3,033 symbols but 434 lack ISIN; all 3,033 use FIRST_OBSERVED_SESSION_PROXY as LISTING_DATE_SOURCE. The separate security_master.csv has 2,657 symbols. These identity/PIT gaps prevent full-universe acceptance.

### B. V11.3 Cost-aware Trade Replay — UNKNOWN / NOT_AUTHORIZED
No user-approved entry/exit/stop/circuit/position-size/overlap assumptions and no independently reconciled executable replay. Net return, win rate, expectancy, costs, profit factor and drawdown are not reported.

### C. Global Capital Rotation — PAUSED / BLOCKED
No GCR research, workflow or integration performed. Preserve existing GCR artifacts and reopening conditions unchanged.

## 3. Morning alert outcome review

The 22-Dec morning alert (cutoff 08:49:12 IST) contained five provisional names and zero hard-gate-qualified names. Its H+1 outcome is not mature until the next NSE session; all 2/5/10/15/20% watchlist outcomes remain PENDING. The 21-Dec morning alert's exact symbol/cutoff rows are not preserved in the repository report, so its H+1 review cannot be reconstructed without guessing.

The 22-Dec NSE All Reports page now lists a full 21-Dec EOD package, including `sec_bhavdata_full_21122026.csv`, `MTO_21122026.DAT`, surveillance and CM-MII files. However, the 22-Dec section still does not list a full EOD Bhavcopy/Security Deliverable package. Therefore the 22-Dec full-universe mover register and missed-winner audit remain BLOCKED. Secondary top-gainer pages are discovery leads only, not an official full-universe audit.

## 4. Next-session provisional shortlist (23-Dec-2026)

The Run #621 `provisional_top10.csv` was screened to retain the five highest-ranked rows whose existing state is EXPANSION_READY; rows labelled ALREADY_EXPANDED were not carried forward. Display ranks below are re-indexed for this observation-only shortlist, not a selector/ranking change. All five remain PROVISIONAL; no hard gate is passed. Artifact reference closes are not independently verified 22-Dec NSE EOD closes; exact quote timestamps are absent. Target-specific probabilities are UNKNOWN.

| Display rank (original score order) | Company / NSE symbol / ISIN | Artifact reference close (22-Dec; unverified) | Cutoff evidence in artifact | Main risk / invalidation |
|---|---|---:|---|---|
| 1 (orig. 1) | IIRM Holdings India Ltd — IIRM — INE670C01026 | ₹108.97 | Score 79.80; RVOL20 2.89; RS5 6.53; 20-session return +2.52%; delivery-20 average 73.07%; EXPANSION_READY; history depth 44 / DEVELOPING | Early-history and liquidity risk. NSE quote snapshot for 21-Dec showed close ₹102.96, impact cost 2.38 and fewer than 100 unique PAN traders in prior 30 days. Trend read invalidated by close below artifact EMA20 ₹106.82. |
| 2 (orig. 2) | Allcargo Terminals Ltd — ATL — INE0NN701020 | ₹24.78 | Score 79.26; RVOL20 12.35; RS5 5.50; 20-session return −1.59%; delivery-20 average 64.66%; EXPANSION_READY; history depth 200 / HIGH | No confirmed catalyst; thin traded-value risk. NSE 21-Dec quote showed close ₹23.19 and impact cost 0.48. Trend read invalidated by close below artifact EMA20 ₹24.43. |
| 3 (orig. 7) | SecMark Consultancy Ltd — SECMARK — INE0BTM01013 | ₹158.00 | Score 78.26; RVOL20 24.79; RS5 8.57; 20-session return +2.03%; delivery-20 average 74.51%; EXPANSION_READY; history depth 177 / MEDIUM-HIGH | Unusual-volume sustainability and liquidity/circuit status not verified. Trend read invalidated by close below artifact EMA20 ₹151.98. |
| 4 (orig. 8) | Vadilal Industries Ltd — VADILALIND — INE694D01016 | ₹7,725.00 | Score 77.97; RVOL20 3.65; RS5 7.54; 20-session return +12.07%; delivery-20 average 47.20%; EXPANSION_READY; history depth 200 / HIGH | Extended 20-session run; chase/gap risk. Trend read invalidated by close below artifact EMA20 ₹7,302.07. |
| 5 (orig. 9) | Juniper Hotels Ltd — JUNIPER — INE696F01016 | ₹227.45 | Score 77.67; RVOL20 2.08; RS5 11.90; 20-session return +14.89%; delivery-20 average 51.74%; EXPANSION_READY; history depth 200 / HIGH | Extended 20-session run and reversal risk. Trend read invalidated by close below artifact EMA20 ₹207.39. |

For every candidate: +2/+5/+10/+15/+20% target tier is UNVERIFIED at symbol level; calibrated probability UNKNOWN. Delivery figures above are 20-session averages, not today's delivery. Risk_GEO is UNKNOWN and macro/FII-DII modifier is negative in the artifact; the live 1-minute feed returned HTTP 403 (0 rows / 0 symbols). These blockers keep the entire shortlist provisional. No buy instruction.

## 5. Best 3 Stocks per Target

- Historical winners: +2%, +5%, +10%, +15%, +20% — UNKNOWN/BLOCKED; no independently reconciled unique-symbol matured ranking.
- Prospective candidates: the five names above are not target-specific Best-3 lists. Target-wise Best-3 remains UNKNOWN/BLOCKED because candidate-level matured outcome evidence and current official quote provenance are absent.

## 6. Selection Failure & Missed-Winner Root-Cause Audit

- 22-Dec alert false positives: PENDING; no H+1 maturity yet.
- 21-Dec alert outcomes: exact morning symbol/cutoff rows unavailable; no stock-level attribution.
- 22-Dec full-NSE EQ 2/5/10/15/20% mover register: BLOCKED; 22-Dec official full EOD package not listed at review time.
- Missed winners: UNKNOWN, not zero. PIT active/eligible membership and full-universe decision ledger remain NOT BUILT/BLOCKED. No filter/Engine blame without per-symbol decision traces.
- The official 21-Dec EOD package listing is now present; it is not substituted for 22-Dec outcomes.

## 7. Actual changes vs 21-Dec report

1. Part-82 verified the two remaining canonical raw members (2026-02-01 and 2026-11-08) by bytes, SHA-256 and DATE1, taking raw-member integrity to 200/200; original NSE retrieval receipt/source URL/publication timestamp remain unverified.
2. Part-83 confirmed the existing 200-session panel already includes those exact bytes; no rebuild was needed.
3. Part-85 added two source-confirmed current-symbol transitions (SHUKRAPHAR→SHUKRAMED, and VIRAT→BRAHMVIRAT); this did not establish historical per-session continuity.
4. Part-87 added two current-symbol ISIN anchors. Historical per-session ISIN acceptance remains 0; PIT active/eligible membership acceptance remains 0; 43 symbol-series pairs remain unresolved; MII DelFlg semantics remain UNKNOWN.
5. Run #621 produced a new 100-cutoff walk-forward artifact. Its ZIP digest was independently matched, but performance is not promoted because the raw source/vintage receipts, PIT identity/membership and production-path fold/label assertions remain incomplete.
6. Official NSE All Reports now lists the 21-Dec full EOD package; 22-Dec full EOD package remains absent at review time.

## 8. Prior lessons applied

| Lesson | Applied today | Result / blocker |
|---|---|---|
| PW-LSN-20261121-001 — forward-label horizon defect | Kept all Run #621 label metrics provisional | NOT VALIDATED; fold-level label acceptance still open |
| PW-LSN-20261123-001 — duplicate/invalid session spine | Rechecked 200 distinct DATE values in processed panel; did not equate this with source receipt acceptance | Diagnostic only; raw per-session provenance not embedded |
| PW-LSN-20261125-001 — full-universe PIT ledger absent | No missed-winner absence claim | BLOCKED; PIT ledger not built |
| PW-LSN-20261202-001 — PIT identity parity | Recorded 434 coverage symbols without ISIN and 43 unresolved historical pairs | BLOCKED |
| PW-LSN-20261207-001 — cutoff-time evidence only | Did not backdate post-close or secondary-only catalyst evidence | Applied; no causal claim |

The repeated live-feed 403 and Risk_GEO missing state are carried forward as known blockers; no new immutable lesson ID is assigned without proving that it is distinct from an existing registered lesson. No production research note or selector change was made.

## 9. Next 1–3 highest-value bounded actions

1. **22-Dec EOD receipt and universe reconciliation.** Acceptance: permitted official raw EQ Bhavcopy, delivery, surveillance, price-band and MII payloads with exact URL, retrieval/publication timestamps, bytes, SHA-256, schema and DATE1; reconcile all symbols/series/ISIN. Expected artifact: `universe_missed_winner_reconciliation.json`. Blocker: 22-Dec EOD package not listed yet; lawful access/receipt and PIT membership still unresolved.
2. **PIT identity and decision-ledger closure.** Acceptance: date-aligned official active/eligible membership plus exact SYMBOL+SERIES+ISIN joins, explicit unmatched/excluded denominators, and per-cutoff selector decision trace. Expected artifacts: `point_in_time_decision_ledger_audit.json` and `missed_winner_root_cause_audit.json`. Blocker: 43 unresolved symbol-series pairs, 434 missing ISINs in current coverage table, no accepted historical per-session identity continuity.
3. **Fold/label acceptance only after explicit test-only authorization.** Acceptance: directly test production-path PF07–PF12, per-fold label_available_at and strict training cutoff, independent H+1/H+3/H+5 masks, mutation invariance. Expected artifact: versioned fold/label QA. Blocker: Part-80 documents explicit authorization requirement; existing helper/calendar tests are reused, not repeated.

No new 120-minute workflow was dispatched. Run #621 itself took 11m54s, above the 10-minute bound; do not repeat it merely for a scorecard. No additional methodology is proposed beyond the proven source, PIT identity and fold/label gaps.

## 10. Persistence and invariants

- Workflow Run #621: 51051604098; job 157624869357; head commit 89ccaf1ff0f18ab0fd1692e24120a3d89b44a2ee; artifact #17544614270; ZIP SHA-256 `0dbe768cea19d2656e43ddbedc031c9c72b0439fef30d6d5c5dbc5a86a130db0`.
- Dataset SHA-256: `a31f95acc585f07998c3708087710bc3fa44145fff2331bfb3ab844ac10a4853`.
- Walk-forward metrics SHA-256: `636e61378f5316bd9e316f77136cd6cf3f8daf7fa05ec2c6c17321593adac7ac`.
- Provisional Top-10 SHA-256: `4b3f0467907966a0784851248098cfa05796880dc1a8befe29904ffd3e97c176`.
- Workflow head commit identifies code snapshot; separate config/code SHA-256 values are not asserted.
- No production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E or IPO-PLX V2.0 changes. No synthetic data, forward-fill, guessed mapping, fabricated timestamps or look-ahead.
