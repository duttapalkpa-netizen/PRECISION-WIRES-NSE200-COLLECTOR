# PRECISION-WIRES Research Verification 106 — Part-88
Date: 19-Dec-2026 (Asia/Kolkata)
Title: Run #553 Dual-Population Producer Shadow — Real Artifact Execution
Scope: Isolated research-only sidecar. No production code change, workflow dispatch, merge or model/Engine rebuild.

## 1. Mandatory continuity preflight and prior-work reuse
- Re-read main Master Continuity Ledger through Part-87 and the Part-85/86/87 reports, QA and manifests. Reused exact Run #553 artifact and Part-63 Decimal metric-sidecar implementation pattern; did not repeat prior tests or rebuild Engines A–E/CORE-672.
- Exact source head: `bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd`; producer file blob: `d085f7a2d35a88b4c4eaba65144a429a06961b09`.
- Recovered existing workflow artifact #17138800063 / run #50098090645. ZIP SHA-256 independently recomputed locally: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- Reused embedded processed panel (510,916 rows; 200 distinct DATE labels), eligible universe CSV, selected predictions CSV and original metrics JSON. Input hashes match Part-63/85/86 records. No NSE data acquisition or panel rebuild.

## 2. Executed dual-population shadow
- Reconstructed the source's raw date-only cohort by sorting the original processed panel by SYMBOL/DATE, applying the exact source-head `shift(-1).rolling(h,min_periods=1).max()` future-high expression for h=1,3,5, and selecting the same 100 cutoff dates from the existing eligible-universe export.
- Raw date-only cohort: 265,522 rows. Exported eligible universe: 259,326 rows. Excluded difference: 6,196 rows. This reproduces the Part-83/85 population conservation.
- Calculated two separately labelled rows per target: `RAW_DATE_ONLY` and `ELIGIBLE_UNIVERSE`; no mixed denominator or merged aggregate.
- Reconstructed raw positives: +5 H+1 24,428; +10 H+3 10,916; +20 H+5 2,227. Eligible positives: 23,307 / 10,209 / 2,083. Selected TP: 693 / 1,265 / 563.
- Legacy original JSON Recall and Base Rate reproduce from RAW_DATE_ONLY 3/3 each; eligible-universe Recall and Base Rate parity remains 0/3 each. The original JSON remains quarantined for eligible-universe performance reporting.

## 3. Exact metric results
| Target | Population | Rows | Valid labels | Censored UNKNOWN | Positives | Selected | TP | FP | FN* | Precision | Recall | Base rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +5 H+1 | RAW_DATE_ONLY | 265,522 | 265,361 | 161 | 24,428 | 3,000 | 693 | 2,307 | 23,735 | 23.10% | 2.8369% | 9.2000% |
| +5 H+1 | ELIGIBLE_UNIVERSE | 259,326 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 | 23.10% | 2.9734% | 8.9928% |
| +10 H+3 | RAW_DATE_ONLY | 265,522 | UNKNOWN | UNKNOWN | 10,916 | 3,000 | 1,265 | 1,735 | 9,651 | 42.1667% | 11.5885% | 4.1111% |
| +10 H+3 | ELIGIBLE_UNIVERSE | 259,326 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 | 42.1667% | 12.3910% | 3.9367% |
| +20 H+5 | RAW_DATE_ONLY | 265,522 | UNKNOWN | UNKNOWN | 2,227 | 3,000 | 563 | 2,437 | 1,664 | 18.7667% | 25.2806% | 0.8387% |
| +20 H+5 | ELIGIBLE_UNIVERSE | 259,326 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 | 18.7667% | 27.0283% | 0.8032% |

`FN*` for RAW_DATE_ONLY is explicitly a raw-population arithmetic shadow (`positive_count − TP`), not a maturity-validated eligible-universe false-negative count. Raw H+3/H+5 valid/censor partitions remain UNKNOWN. H+1 censor rows remain UNKNOWN, not negative. Rates are exact Decimal strings; table values above are rounded for display only.

## 4. QA and reproducibility
- Input SHA-256: all four original inputs match the previously audited immutable hashes.
- Raw population reconstruction and 265,522 = 259,326 + 6,196 conservation: PASS.
- Target positive counts and selected TP counts: PASS for all three target/horizon pairs.
- Selected key inclusion and selected outcome equality against both raw and eligible populations: PASS (3,000/3,000).
- Integer identities: TP+FP=3,000 and TP+FN=positive_count for all six labelled rows: PASS.
- Exact Decimal rates serialized as strings; CSV and JSON generated from one six-row table and parse-back exact equality: PASS.
- H+1 valid+censored conservation: raw 265,361+161=265,522; eligible 259,174+152=259,326. Raw H+3/H+5 maturity is explicitly UNKNOWN.
- Local unit tests: 5/5 PASS. GitHub Actions CI: NOT RUN. No workflow dispatch.

## 5. Scope boundary and decision
- This implements the Part-86 proposal as a research-only sidecar; it does not rewrite the original metrics JSON or producer source.
- Does not resolve session-spine validity (188 distinct observed DATE1 sessions among 200 date labels), point-in-time membership/ISIN continuity, label maturity defects, forward-label semantics or leakage acceptance.
- Does not validate prospective 2%–20% mover accuracy or executable profitability. Fixed Rolling Backtest remains blocked until session-spine, PIT universe, label-maturity, leakage and full metric acceptance gates pass.
- No production change, no merge, no workflow dispatch, no selector/ranking change, no Engine A–E/CORE-672 rebuild. Spend ₹0; official/free sources only.

Decision: `PART88_REAL_RUN553_DUAL_POPULATION_SHADOW_EXECUTED__RAW_AND_ELIGIBLE_COUNTS_RECONCILED__DECIMAL_CSV_JSON_PARITY_PASS__LEGACY_JSON_ELIGIBLE_PARITY_REMAINS_FAIL_OPEN__NO_PRODUCTION_CHANGE`