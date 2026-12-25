# PRECISION-WIRES V11.3 — Part-57 Run #553 Artifact Recheck and Metric Correction
Date: 21-Dec-2026 (Asia/Kolkata)
Scope: Revalidate Part-57 research-only metric contract against the exact immutable Run #553 artifact; correct a prior T20_H5 aggregate-count transcription error.
Status: PARTIAL_PASS_ARTIFACT_RECOMPUTATION_AND_REGRESSION_PASS__ORIGINAL_JSON_ELIGIBLE_PARITY_FAIL_OPEN
Decision: PART57_RECHECK_EXACT_RUN553_ARTIFACT_SHA_PASS__ELIGIBLE_COUNTS_RECOMPUTED__PART56_T20_COUNTS_CORRECTED__4_OF_4_TESTS_PASS__JSON_RECALL_BASE_RATE_PARITY_FAIL_OPEN__V11_4_NOT_VALIDATED

## 1. Continuity and source integrity
- Reused Part-56 Run #553 identity: Run 553 / ID 50098090645 / attempt 1 / head bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd; artifact ID 17138800063.
- Downloaded the exact original GitHub Actions artifact ZIP #17138800063. Size: 63,733,200 bytes. Independently computed SHA-256: b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd, exactly matching Part-56/37 recorded digest.
- ZIP CRC/integrity check PASS. Reused the artifact's original walk_forward_universe_probabilities.csv (259,326 rows), walk_forward_predictions.csv (3,000 rows) and walk_forward_metrics.json. No fresh workflow run, no data rebuild and no NSE acquisition.
- Unique (CUT_OFF,SYMBOL) keys: 259,326/259,326 in universe and 3,000/3,000 in selected predictions; every selected key exists in the eligible universe.

## 2. Corrected eligible-population metrics
Labels are recomputed from the exact artifact FUTx_HIGH_PCT columns using thresholds +5% H+1, +10% H+3 and +20% H+5. Blank outcome values remain censored UNKNOWN, not negative.

| Target | Universe | Valid | Censored UNKNOWN | Positives | Selected | TP | FP | FN | Precision | Eligible recall | Eligible base rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| T5_H1 | 259,326 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 | 23.1000% | 2.9734% | 8.9928% |
| T10_H3 | 259,326 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 | 42.1667% | 12.3910% | 3.9367% |
| T20_H5 | 259,326 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 | 18.7667% | 27.0283% | 0.8032% |

Integer conservation passed for all targets:
- valid_label_rows + censored_unknown_rows = universe_rows;
- TP + FP = selected_rows;
- TP + FN = eligible universe positives.
H+1's 152 rows remain UNKNOWN_CENSORED_NO_NEXT_SESSION_ROW; no reclassification to negative.

## 3. Part-56 / original Part-57 T20_H5 correction
The earlier Part-56 immutable metric table and Part-57 test fixture used T20_H5 values 2,187 positives / 568 TP / 2,432 FP / 1,619 FN. Those four values do not match the exact artifact CSV.
Correct artifact-derived values are 2,083 positives / 563 TP / 2,437 FP / 1,520 FN. The original artifact JSON precision is 0.1876666667, which matches 563/3,000; it does not match the earlier erroneous 568/3,000 fixture.
This correction is bounded to the Part-56/57 research metric evidence. The original Run #553 artifact and JSON were not edited.

## 4. Original JSON denominator diagnosis
The original Run #553 JSON precision values match selected CSV precision for all three targets.
Its recall and base-rate values do not match the eligible-universe CSV. They reconcile instead to the independently documented raw date-only population of 265,522 rows:
- T5_H1 JSON-implied raw positives: 24,428; JSON recall = 693/24,428; JSON base rate = 24,428/265,522.
- T10_H3 JSON-implied raw positives: 10,916; JSON recall = 1,265/10,916; JSON base rate = 10,916/265,522.
- T20_H5 JSON-implied raw positives: 2,227; JSON recall = 563/2,227; JSON base rate = 2,227/265,522.
This is consistent with Part-56's source-code finding that original JSON denominators used all_by_date (raw date-only population), while exported universe CSV uses eligible universe_pred. Therefore original JSON/eligible CSV recall and base-rate parity remains FAIL/OPEN. The corrected eligible metrics are a separate, consistent shadow table; they do not retroactively validate the original JSON.

## 5. Corrective implementation and tests
- Corrected qa/test_part57_metric_contract.py to use the exact artifact-derived T20_H5 counts; added explicit assertions for H5 recall, FP and FN.
- Added research/part57_run553_artifact_audit.py: offline-only ZIP SHA-256/CRC, exact-member parsing, row/key uniqueness, selected-subset check, per-target valid/censored/positive/TP/FP/FN recomputation, and original JSON denominator diagnosis. It is not imported by production.
- Existing research/part57_metric_contract.py remains research-only and is not wired into production selector/backtest.
- Local isolated unittest run: 4/4 PASS. The artifact audit itself executed successfully against the exact downloaded original ZIP.
- Corrected metric CSV/JSON were regenerated from the same canonical integer counts.

## 6. Acceptance and limits
PASS:
- exact Run #553 artifact identity/hash and ZIP integrity;
- eligible universe / selected prediction row counts and key reconciliation;
- recomputed integer metrics and count conservation;
- 152 H+1 censored UNKNOWN preserved;
- corrected T20_H5 counts;
- 4/4 focused research-only regression tests;
- same canonical rows serialized to corrected CSV and JSON.

Still OPEN / NOT VALIDATED:
- original Run #553 JSON recall/base-rate parity against eligible CSV;
- source pipeline integration (not authorized and not performed);
- fresh reproducible end-to-end backtest;
- V11.4 validation and all independent PIT/session-spine/source-permission gates.
No workflow dispatch, no production change, no Engine A–E / CORE-672 rebuild, no selector/ranking change, no synthetic market rows, no fabricated timestamps, no external contact, ₹0.

Protected invariants unchanged: Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0. UNKNOWN is neither PASS nor FAIL.

Decision: PART57_RECHECK_EXACT_RUN553_ARTIFACT_SHA_PASS__ELIGIBLE_COUNTS_RECOMPUTED__PART56_T20_COUNTS_CORRECTED__4_OF_4_TESTS_PASS__JSON_RECALL_BASE_RATE_PARITY_FAIL_OPEN__V11_4_NOT_VALIDATED
