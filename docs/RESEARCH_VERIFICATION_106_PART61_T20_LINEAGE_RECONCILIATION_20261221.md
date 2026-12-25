# PRECISION-WIRES V11.3 — Part-61 T20_H5 Lineage Reconciliation
Date: 21-Dec-2026 (Asia/Kolkata)

Status: ROOT_CAUSE_NARROWED__ORIGINAL_ARTIFACT_INTERNAL_CSV_JSON_DIVERGENCE_CONFIRMED__PART58_T20_COUNT_NOT_REPRODUCED

## Continuity / immutable source
Re-read Master Continuity Ledger, Part-60 report and QA, Part-58 reconciliation, and original Run #553 artifact. Reused ZIP artifact #17138800063 / Run #50098090645 without rebuilding the dataset.
ZIP size: 63,733,200 bytes.
SHA-256: b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd (exact match).

## Exact artifact-internal recomputation
From archived outputs/backtest/walk_forward_universe_probabilities.csv (the full eligible x population written by the run after the exact cutoff filter):
- Rows: 259,326; unique CUT_OFF+SYMBOL keys: 259,326.
- T5_H1 positives: 23,307.
- T10_H3 positives: 10,209.
- T20_H5 positives: 2,187.

From archived outputs/backtest/walk_forward_predictions.csv:
- Rows: 3,000; unique CUT_OFF+SYMBOL keys: 3,000.
- Selected TP: T5_H1 693; T10_H3 1,265; T20_H5 568.
- All 3,000 selected keys join to the universe file; every matched FUT5_HIGH_PCT value is identical. No selected outcome drift.

Independent recomputation from archived data/processed/nse_eq_200_sessions.csv over the same 100 cutoff dates:
- Raw date-only rows: 265,522.
- Raw positives: T5_H1 24,428; T10_H3 10,916; T20_H5 2,227.
- Raw T20 positives minus eligible universe positives = 40, consistent with 40 positive rows being outside x, not 144.

## Original JSON contradiction
Archived outputs/backtest/walk_forward_metrics.json records:
- T20_H5 precision 0.1876666667, implying 563/3,000 selected TP.
- T20_H5 recall 0.2528064661, which equals 563/2,227 raw positives.
- T20_H5 base rate 0.0083872523, which equals 2,227/265,522 raw rows.
But the paired prediction CSV has 568 T20_H5 TP, and the paired eligible universe CSV has 2,187 T20_H5 positives. Therefore the original JSON is not internally reconciled to the archived prediction/universe CSV pair. Its precision numerator is 563, while the prediction CSV numerator is 568; its recall/base-rate use raw date-only denominator (2,227 / 265,522).

## Part-58 accepted-count discrepancy
Part-58 reconciliation records 2,083 eligible positives and 563 selected TP. Neither T20 value is reproduced by the exact archived eligible universe/prediction CSV pair (2,187 and 568). Part-58's 2,083/563 values must remain historical claims pending source-row lineage; they are not independently confirmed by this Part-61 audit. Part-60's 2,187/568 recomputation is confirmed by direct count and key/value join.

## Decision and boundaries
Part-61 confirms the artifact-internal CSV/JSON divergence and narrows the 104-positive / 5-TP discrepancy: the 104-positive difference is between Part-58's unreproduced 2,083 and the exact eligible CSV's 2,187; the 5-TP difference is between original JSON-implied 563 and prediction CSV's 568. The exact historical source of the stale/alternate JSON numerator cannot be identified from the retained outputs alone.
Do not promote a corrected V11.4 metric table yet. Preserve original JSON and CSV unchanged. Do not overwrite Part-58 historical record. No production selector, RANKING_SCORE, +1 PRESSURE_FADE, Engine A–E, CORE-672, or original artifact changed. No workflow dispatch, no NSE acquisition, no external contact, ₹0 spend.

## Next exact action
Part-62: inspect the exact Run #553 execution log/step outputs or an independently retained pre-serialization dataframe/QA snapshot, if available, to establish why JSON metrics counted 563 while archived prediction CSV counts 568. If no such retained evidence exists, formally mark the original JSON T20_H5 metric as unreconciled/NOT_ACCEPTED and use only independently reproducible CSV-derived metrics with explicit provenance; do not infer a hidden row set.

Decision: PART61_CONFIRMED_ARTIFACT_CSV_JSON_T20_H5_DIVERGENCE__ELIGIBLE_CSV_2187_POSITIVES__PREDICTION_CSV_568_TP__JSON_IMPLIES_563_TP_AND_RAW_DENOMINATORS__PART58_2083_NOT_REPRODUCED__NO_METRIC_PROMOTION
