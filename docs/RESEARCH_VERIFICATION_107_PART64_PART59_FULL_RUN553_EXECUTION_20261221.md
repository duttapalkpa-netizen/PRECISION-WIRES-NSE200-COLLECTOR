# PRECISION-WIRES V11.3 — Part-64 Part-59 full Run #553 artifact execution

Date: 21-Dec-2026 (Asia/Kolkata)
Status: PASS — Part-59 shadow metrics executed against the immutable full Run #553 artifact; no production change.

## Continuity preflight and scope
- Re-read the Master Continuity Ledger through Part-63 and the Part-59 implementation, unit tests, QA, and report.
- The ledger explicitly recorded that Part-59 had only been exercised with synthetic unit-test fixtures and had NOT been executed against the full Run #553 artifact. This was the highest-priority unfinished item.
- Reused Run #553 / workflow run ID `50098090645` / artifact ID `17138800063`; ZIP size `63,733,200` bytes; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd` independently verified after download.
- Reused the persisted eligible universe CSV (`259,326` rows) and selected predictions CSV (`3,000` rows). Reconstructed the raw date-only population from the same archived processed NSE dataset by applying the exact `all_by_date = df[df[DATE].isin(cutoffs)]` cutoff selection and the walk-forward future-high outcome calculation; no new source acquisition or synthetic rows.
- The raw population contains 265,522 unique `CUT_OFF+SYMBOL` keys across 100 cutoffs. Eligible keys are a subset of raw; selected keys are a subset of eligible.

## Full-artifact Part-59 execution
The repository Part-59 module (`research/part59_shadow_metrics.py`) and Part-58 Decimal-safe metric contract were executed on the complete populations. All shared raw/eligible outcomes matched; duplicate keys, selected-outside-eligible, and outcome drift checks were enforced.

| Target | Population | Rows | Valid labels | UNKNOWN/censored | Positives | Selected TP | FP | FN | Precision | Recall | Base rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| T5_H1 | Raw diagnostic | 265,522 | 265,361 | 161 | 24,428 | 693 | 2,307 | 23,735 | 23.10% | 2.8369% | 9.2056% |
| T5_H1 | Eligible primary | 259,326 | 259,174 | 152 | 23,307 | 693 | 2,307 | 22,614 | 23.10% | 2.9734% | 8.9928% |
| T10_H3 | Raw diagnostic | 265,522 | 265,522 | 0 | 10,916 | 1,265 | 1,735 | 9,651 | 42.1667% | 11.5885% | 4.1111% |
| T10_H3 | Eligible primary | 259,326 | 259,326 | 0 | 10,209 | 1,265 | 1,735 | 8,944 | 42.1667% | 12.3910% | 3.9367% |
| T20_H5 | Raw diagnostic | 265,522 | 265,522 | 0 | 2,227 | 563 | 2,437 | 1,664 | 18.7667% | 25.2806% | 0.8387% |
| T20_H5 | Eligible primary | 259,326 | 259,326 | 0 | 2,083 | 563 | 2,437 | 1,520 | 18.7667% | 27.0283% | 0.8032% |

## Interpretation and acceptance
- Selected precision is exactly equal between raw and eligible populations for all three targets because the same selected 3,000 rows are used and all selected outcomes reconcile to the eligible universe.
- Recall and base-rate denominators intentionally differ between raw diagnostic and eligible primary populations. The raw figures MUST NOT be presented as scanner recall. The eligible population is the only primary scanner denominator.
- Part-58 exact-decimal accepted positives / selected TP are reproduced: T5_H1 `23,307 / 693`; T10_H3 `10,209 / 1,265`; T20_H5 `2,083 / 563`.
- T5_H1 has 152 eligible and 161 raw censored/UNKNOWN labels; UNKNOWN remains neither PASS nor FAIL and is excluded from valid-label denominators.
- Part-59 module executed successfully on the full archive. The five existing isolated regression tests were also run: 5/5 PASS.
- No metric is promoted to validated V11.4 performance. The corrected 200-session semantic spine, PIT membership/ISIN, and source-permission gates remain OPEN/BLOCKED. Existing Run #553 historical labels remain constrained by those gates.

## Preservation
- No workflow dispatch, fresh backtest, NSE acquisition, 200-session rebuild, production integration, selector/ranking/threshold change, Engine A–E or CORE-672 rebuild, external contact, or spend. ₹0.
- Original Run #553 artifact and all prior accepted evidence remain immutable. No prior Part-58/62/63 results overwritten.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engine A–E, CORE-672 and IPO-PLX V2.0 unchanged.

## Reproducibility evidence
- Raw reconstructed date-only CSV: `run553_raw_date_only_population_reconstructed.csv`; 265,522 rows; SHA-256 `99da02bf94c374e855dcc928a105eb08cb0274fd841952e5aaa41b15a5cd3034`.
- Full shadow metrics JSON: `part64_part59_full_run553_shadow_metrics.json`; SHA-256 `819916bc2caf9728f224cac04cacc080700be217112cfaadc0058bb0a57ca2fb`.
- Original artifact ZIP SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- Reconstruct raw population from archived `data/processed/nse_eq_200_sessions.csv` using the 100 `CUT_OFF` values in `walk_forward_universe_probabilities.csv`; sort by `SYMBOL, DATE`; calculate `FUT{1,3,5}_HIGH_PCT` with the pipeline's groupwise `HIGH_PRICE.shift(-1).rolling(h, min_periods=1).max()` formula; retain every source row on those cutoff dates. Feed raw rows, persisted eligible CSV, and persisted predictions CSV to `build_shadow_metrics_report`.

Decision: `PART64_PART59_FULL_RUN553_ARTIFACT_EXECUTION_PASS__265522_RAW_259326_ELIGIBLE_3000_SELECTED__ALL_SHARED_OUTCOMES_RECONCILED__PRECISION_PARITY_3_OF_3__NO_PRODUCTION_CHANGE`.
