# PRECISION-WIRES V11.3 — PART-111/44
Date: 2027-01-01 (Asia/Kolkata)
Priority: 100/100 — offline QA regression and denominator-impact quantification
Mode: retained Run #553 artifact only; ₹0; no new collection, dispatch, backtest, replay, or production edit.

## 1. Preflight and permission boundary
- PART-111/43 root-cause verification is reused; it is not repeated as a new discovery.
- Live main Continuity Ledger blob: 3b514ad03dd480cc26c0aa65e184c228c5975b5f.
- Live G0 permission register blob: ef9df10bd657a27adca5735e6e30a6572a2a5881; decision BLOCKED; approval provenance UNVERIFIED; no datasets, purposes, retrieval modes, workflow refs, or checkout refs authorized.
- Work is strictly offline and diagnostic. No production edit, score rewrite, workflow dispatch, backtest, or replay.

## 2. Source integrity
- GitHub Actions Run #553 / artifact #17138800063.
- ZIP bytes: 63,733,200; SHA-256: b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd.
- ZIP member integrity: PASS.
- Processed panel: 510,916 rows; full universe: 259,326 rows; selected predictions: 3,000 unique CUT_OFF+SYMBOL keys.

## 3. Offline feature-window regression
- RET20 = CLOSE_PRICE.pct_change(20) * 100 requires 21 observations, while eligibility admits HISTORY_DEPTH_AT_T >= 20.
- Independently reconstructed within-symbol session depth and joined by exact CUT_OFF+SYMBOL.
- Blank RANKING_SCORE rows: 332; exact matches: 332; unmatched: 0.
- All 332 rows have history depth 20; none appears in selected Top-30.
- Regression PASS. Safest fail-closed handling: classify depth-20 rows as unscorable for this score path until depth >=21. Do not change pct_change(20) to pct_change(19), and do not impute.

## 4. Denominator impact (descriptive only)
- Universe: 259,326; sensitivity denominator after excluding 332 unscorable rows: 258,994.
- Excluded share: 0.128024% of universe.
- All 332 rows have labels at H+1, H+3 and H+5. Excluded positive counts:

| Target | H+1 | H+3 | H+5 |
|---|---:|---:|---:|
| +2% | 144 | 250 | 282 |
| +3% | 105 | 202 | 246 |
| +5% | 48 | 114 | 167 |

- Full exact denominator and negative-label counts are in PART111_44_DENOMINATOR_IMPACT.csv.
- This is denominator sensitivity / error attribution only, not a revised performance report. Eligibility changes require a separately authorized, independently governed metric rerun.

## 5. Acceptance and limits
- Offline regression: PASS.
- Denominator impact: QUANTIFIED_DESCRIPTIVELY.
- Predictive accuracy improvement: NOT PROVEN.
- Score rewrite / production edit: NOT APPLIED.
- Backtest / replay: NOT AUTHORIZED / NOT RUN.
- G0: BLOCKED; PIT/ISIN acceptance: NOT ESTABLISHED.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2 remain unchanged.
- Spend: ₹0.

Decision: PART111_44_OFFLINE_FEATURE_WINDOW_REGRESSION_PASS__332_OF_332_DEPTH20_UNSCORABLE__DENOMINATOR_SENSITIVITY_QUANTIFIED__NO_ACCURACY_LIFT_CLAIM__G0_BLOCKED__NO_PRODUCTION_CHANGE.
