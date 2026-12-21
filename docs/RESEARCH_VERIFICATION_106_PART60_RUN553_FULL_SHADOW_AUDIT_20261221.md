# PRECISION-WIRES V11.3 — Part-60 Run #553 Full Shadow Metrics Execution Audit
Date: 21-Dec-2026 (Asia/Kolkata)

Status: BLOCKED_FAIL_CLOSED__IMMUTABLE_ARCHIVE_HASH_VERIFIED__INDEPENDENT_RECOMPUTATION_DOES_NOT_RECONCILE_WITH_PART58_ACCEPTED_COUNTS

## Scope and continuity
Re-read the Master Continuity Ledger, Part-59 report, QA, manifest, implementation and tests; re-read Part-58 population reconciliation. Downloaded the exact original GitHub Actions artifact #17138800063 from Run #553 / ID 50098090645. No Engine A–E, CORE-672, historical dataset rebuild, new NSE acquisition, or production change.

## Immutable artifact verification
- ZIP bytes: 63,733,200
- ZIP SHA-256: b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd
- ZIP integrity/listing: 25 files; extraction succeeded.
- The artifact hash exactly matches the previously recorded immutable Run #553 hash.

## Full-artifact execution attempt
- Reconstructed date-only raw population from archived data/processed/nse_eq_200_sessions.csv using the 100 cutoff dates in archived walk_forward_predictions.csv.
- Used archived outputs/backtest/walk_forward_universe_probabilities.csv (259,326 rows) as the candidate eligible population and archived walk_forward_predictions.csv (3,000 rows) as selected predictions.
- Reconstructed raw date-only rows: 265,522; eligible file rows: 259,326; difference: 6,196. Key subset check passed.
- T5_H1 and T10_H3 eligible positive/selected TP counts matched Part-58.
- T20_H5 did NOT reconcile: this execution calculated 2,187 eligible positives and 568 selected TP, while the accepted Part-58 reconciliation records 2,083 eligible positives and 563 selected TP. The raw T20_H5 positives did match at 2,227.
- Therefore the candidate eligible CSV cannot yet be accepted as the exact Part-58 eligible denominator/outcome population for T20_H5. A passing subset/key check is insufficient to override this discrepancy.

## Decision / safety
Part-59 full-artifact shadow metrics are NOT accepted. No new precision/recall/base-rate table is promoted. Do not change Part-58 accepted figures or original JSON. Do not alter production selector, RANKING_SCORE, +1 PRESSURE_FADE, Engine A–E or CORE-672. ₹0 spend; no workflow dispatch; no new NSE acquisition; no external contact.

## Exact next action
Perform a T20_H5-only lineage reconciliation between:
1. Part-58 accepted 2,083 eligible positives / 563 selected TP,
2. archived walk_forward_universe_probabilities.csv outcome values,
3. archived walk_forward_predictions.csv selected outcome values, and
4. the exact historical x filter (non-null TOMORROW_EXPANSION_SCORE and HISTORY_DEPTH_AT_T >=20) at each cutoff.
Identify the 104-positive / 5-selected-TP divergence by CUT_OFF+SYMBOL keys and label values. Only then rerun Part-59 shadow report. Keep the original artifact immutable.

Decision: PART60_FAIL_CLOSED__ARCHIVE_HASH_PASS__T5_T10_RECONCILED__T20_H5_ELIGIBLE_LINEAGE_MISMATCH_OPEN__NO_METRICS_PROMOTION__NO_PRODUCTION_CHANGE
