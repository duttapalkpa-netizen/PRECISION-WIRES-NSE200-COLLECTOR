# PRECISION-WIRES V11.3 — Part-58 Original JSON Denominator Root-Cause Closure
Date: 21-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

Status: ROOT_CAUSE_CONFIRMED__ELIGIBLE_POPULATION_CONTRACT_AND_REGRESSION_PASS__PRODUCTION_UNCHANGED
Decision: PART58_JSON_RECALL_BASE_RATE_POPULATION_MISMATCH_ROOT_CAUSE_CONFIRMED__6196_RAW_ROWS_OUTSIDE_ELIGIBLE_SCANNER_UNIVERSE__ELIGIBLE_METRIC_CONTRACT_6_OF_6_TESTS_PASS__ORIGINAL_JSON_PRESERVED__NO_PRODUCTION_CHANGE

## 1. Continuity preflight and immutable source
- Re-read Master Continuity Ledger through Part-57; current ledger blob before Part-58: 895e0876fdec5749580ea7075545f6e56382da84.
- Reused Part-57 report, QA, exact Run #553 artifact audit, corrected T20_H5 metrics, and prior 4/4 metric-contract tests. No Engine A–E, CORE-672, production selector, or 200-session dataset rebuild.
- Re-downloaded original Run #553 / ID 50098090645 / attempt 1 / head bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd / artifact #17138800063. ZIP size 63,733,200 bytes; SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd matches the accepted digest. ZIP CRC/integrity PASS. Original artifact remains immutable.

## 2. Exact source-code root cause
The original pipeline/walk_forward_backtest.py builds each cutoff's scanner-eligible x using:
1. df[df["DATE"]==dt].dropna(subset=["TOMORROW_EXPANSION_SCORE"]);
2. x[x["HISTORY_DEPTH_AT_T"].fillna(0)>=20].
It appends rows from this filtered x into universe_predictions, later saved as walk_forward_universe_probabilities.csv (259,326 rows).

The metrics block then creates a different population:
all_by_date=df[df["DATE"].isin(pd.to_datetime(cutoffs))].copy()
without reapplying either eligibility filter. It counts universe positives and computes base_rate=universe/len(all_by_date) from all date-only rows, while numerator hits comes from selected Top-30 pred rows generated from eligible x.

This is a confirmed denominator-population mismatch in reporting, not a selector ranking change. Original JSON precision is selected TP / 3,000 and matches the prediction CSV; original JSON recall/base rate combine selected eligible TP with positives and rows from the wider raw date-only population.

## 3. Reproduced population reconciliation from original artifact
- Raw date-only population across the 100 evaluated cutoffs: 265,522 rows.
- Exact eligible scanner universe in the artifact: 259,326 rows.
- Raw rows outside eligible universe: 6,196 (2.333% of raw date-only rows); all 259,326 eligible (CUT_OFF,SYMBOL) keys are a subset of the raw date-only keys.
- Reproduced exact source eligibility sequence from the retained 200-session raw file and pipeline feature formulas: 1,278 rows have missing TOMORROW_EXPANSION_SCORE; 4,918 further rows have a non-null score but HISTORY_DEPTH_AT_T < 20. Total excluded = 6,196. The 100 cutoff dates each have exclusions (23–183 per cutoff; mean 61.96).
- Original all_by_date raw-positive counts and eligible-universe positive counts:
  * T5_H1: raw positives 24,428 / eligible positives 23,307; raw H+1 valid rows 265,361 / eligible valid rows 259,174; eligible H+1 censored UNKNOWN 152.
  * T10_H3: raw positives 10,916 / eligible positives 10,209.
  * T20_H5: raw positives 2,227 / eligible positives 2,083.
- Selected TP counts, read from exact prediction CSV decimal text: 693 / 1,265 / 563. Decimal-safe threshold comparison was used; it preserves values immediately below +20% and avoids parser-rounding false positives.
- All original JSON recall/base-rate values reconcile to raw date-only population; all original JSON precision values reconcile to selected predictions. This establishes the root cause conclusively.

## 4. Correct denominator contract for research reporting
For each horizon, calculate from the exact same scanner-eligible universe that produced candidate probabilities:
- universe_rows: eligible universe_pred rows;
- valid_label_rows: eligible rows with a mature, valid outcome;
- censored_unknown_rows: eligible rows with a missing/incomplete outcome; never recode as a loss;
- universe_positives: threshold hits among valid eligible labels;
- selected_rows: Top-30 predictions, all required to be a subset of eligible keys;
- TP/FP/FN: selected hits / selected non-hits / eligible positives not selected;
- precision=TP/selected_rows;
- recall=TP/universe_positives;
- base_rate=universe_positives/valid_label_rows.
Raw date-only population metrics may be retained as a separately named descriptive diagnostic, but must never be mixed into eligible scanner recall/base rate. Original Run #553 JSON is preserved unchanged; corrected eligible metrics remain a research-only shadow result, not a retroactive rewrite of Run #553.

## 5. Research-only implementation and tests
- Added research/part58_metric_population_contract.py. It enforces unique CUT_OFF+SYMBOL keys, selected-subset membership, exact selected-vs-universe outcome equality, selected-label maturity, UNKNOWN censor preservation, and Decimal-safe thresholds.
- Added qa/test_part58_metric_population_contract.py. Six isolated unit tests PASS: eligible denominator/UNKNOWN handling, decimal threshold boundary, out-of-universe selected key rejection, duplicate key rejection, selected UNKNOWN rejection, and selected outcome drift rejection.
- Existing Production Selector, ranking, pipeline/walk_forward_backtest.py, RANKING_SCORE, +1 PRESSURE_FADE and Engine A–E are not edited or imported by this research-only helper.
- Executed the new helper against all 259,326 eligible universe CSV rows and all 3,000 selected prediction rows from the original artifact ZIP: REAL_ARTIFACT_CONTRACT PASS; all three eligible metrics exactly reproduce the accepted Part-57 shadow table, and selected precision matches original JSON for all targets.
- No GitHub Actions workflow dispatched; no fresh backtest, no market-data rebuild, no NSE acquisition, no external contact, and ₹0 spend.

## 6. Corrected eligible metrics (reused from Part-57 exact artifact audit)
| Target | Eligible rows | Valid | UNKNOWN | Positives | Selected | TP | FP | FN | Precision | Eligible recall | Eligible base rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| T5_H1 | 259,326 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 | 23.1000% | 2.9734% | 8.9928% |
| T10_H3 | 259,326 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 | 42.1667% | 12.3910% | 3.9367% |
| T20_H5 | 259,326 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 | 18.7667% | 27.0283% | 0.8032% |

## 7. Acceptance and remaining limits
PASS: exact original artifact identity/hash and ZIP integrity; source-code denominator mismatch identified; 265,522 raw rows vs 259,326 eligible rows reconciled; 6,196 exclusions reproduced and split by source eligibility conditions; original JSON recall/base rate reconciled to raw date-only population; research-only eligible metric contract added; 6/6 isolated tests PASS; UNKNOWN censoring preserved.
NOT DONE / NOT VALIDATED: production metrics block not changed and requires explicit approval before production integration; no new Run #553 artifact generated; original JSON remains immutable; V11.4 not validated; full 200-session session-spine, PIT membership/ISIN, source-permission and fixed rolling-backtest gates remain blocked/unknown. No 2%–20% profitability or predictive-performance guarantee is claimed.

Protected invariants unchanged: Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0. ₹0. UNKNOWN is neither PASS nor FAIL.

Decision: PART58_JSON_RECALL_BASE_RATE_POPULATION_MISMATCH_ROOT_CAUSE_CONFIRMED__6196_RAW_ROWS_OUTSIDE_ELIGIBLE_SCANNER_UNIVERSE__ELIGIBLE_METRIC_CONTRACT_6_OF_6_TESTS_PASS__ORIGINAL_JSON_PRESERVED__NO_PRODUCTION_CHANGE
