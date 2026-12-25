# Research Verification 106 — Part-54
Date: 17-Dec-2026 (Asia/Kolkata)
Scope: bounded reconciliation of Run #553 V11.4 100-cutoff walk-forward labels and JSON/CSV metrics. No selector or production modification.

## 1. Mandatory continuity preflight and PASS reuse
- Re-read Master Continuity Ledger through Part-53 (current pre-Part-54 blob 89c4e970b4cf9e3fcce8f8a880de348900263c59), Part-53 report/QA/manifest, and 17-Dec Nightly Rotation Backtest Review.
- Reused Adaptive Run #553 / ID 50098090645, artifact #17138800063; Part-47/48/52/53 evidence and 17-Dec EOD data were not re-collected.
- Downloaded artifact ZIP integrity PASS: 25 entries, no corrupt member, 63,733,200 bytes; SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd, matching prior GitHub digest.
- No 200-session rebuild, CORE-672/Engines A–E rerun, workflow dispatch, NSE collection, or production change.

## 2. Exact input provenance
- outputs/backtest/walk_forward_metrics.json: 5,285 bytes; SHA-256 51149e9ba05313016394058cf81c6a3675ece739b3c52fcec600f7c570d5bc3a.
- outputs/backtest/walk_forward_predictions.csv: 1,649,668 bytes; SHA-256 5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227.
- outputs/backtest/walk_forward_universe_probabilities.csv: 106,295,295 bytes; SHA-256 4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af.
- data/processed/nse_eq_200_sessions.csv: 84,697,808 bytes; SHA-256 bfe1c0ae7d89c977d3ec32f85af83379ff85394473f2ce5b1ce99e94acfd32dd.
- data/processed/symbol_session_coverage.csv: 359,311 bytes; SHA-256 0b69ec78d8a1d3dc679734784bc7f3e0a94aa703f53b8c7fa971f6099e61eb7d.

## 3. H+1 missing-label root-cause boundary
- Full-universe export: 259,326 rows, 2,931 unique symbols, 100 cutoffs. H+1 FUT1_HIGH_PCT is null on 152 rows (0.0586% of universe rows), spanning 59 cutoffs and 152 distinct symbols.
- All 152 missing-label symbol/cutoff pairs have no record for the immediately following trading session in the processed 200-session panel; each symbol's LAST_OBSERVED_SESSION equals its cutoff date. This is an observed source-panel coverage/right-censoring condition. Why those symbols cease appearing (suspension, delisting, no trade, or source omission) is not established and remains UNKNOWN.
- These 152 rows are not in the selected 3,000 prediction rows. Selected predictions join to the full-universe export 3,000/3,000 by CUT_OFF+SYMBOL; FUT1/FUT3/FUT5 label values match exactly and have zero nulls in selected rows.
- Therefore the 152 rows must not be labelled as negative H+1 outcomes. H+1 universe recall denominator must use only valid labels unless a verified subsequent-session outcome is recovered. H+3/H+5 labels are complete in this export.

## 4. Recomputed metric reconciliation from the exact exported rows
Method: each cutoff contributes 30 selected prediction rows (3,000 total). Positive label = future maximum high return >= target. TP = selected positive rows; FP = selected negative rows; FN = valid full-universe positive rows not selected. Precision=TP/(TP+FP); recall=TP/(TP+FN). Missing labels are excluded from the relevant target's eligible denominator, never imputed as failures.

| Target | Valid universe | Universe positives | TP | FP | FN | CSV precision | CSV recall | JSON precision | JSON recall |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 259,174 | 23,307 | 693 | 2,307 | 22,614 | 23.10% | 2.9734% | 23.10% | 2.8369% |
| +10% H+3 | 259,326 | 10,209 | 1,265 | 1,735 | 8,944 | 42.1667% | 12.3910% | 42.1667% | 11.5885% |
| +20% H+5 | 259,326 | 2,187 | 568 | 2,432 | 1,619 | 18.9333% | 25.9717% | 18.7667% | 25.2806% |

- JSON precision matches CSV for +5 H+1 and +10 H+3, but not +20 H+5 (JSON implies 563 TP vs 568 in CSV).
- JSON recall mismatches CSV for all three targets. JSON recall values imply positive denominators of 24,428 (+5), 10,916 (+10), and a non-integer 2,246.78 if using the CSV TP count for +20; the exported universe's valid positive counts are 23,307 / 10,209 / 2,187.
- JSON base rates also do not reconcile to this universe export: JSON 9.2000% / 4.1111% / 0.8387%; exact CSV valid-label rates 8.9928% / 3.9367% / 0.8433%.
- The 152 H+1 censored rows cannot explain the H+3/H+5 recall and +20 precision mismatches. The cause of the JSON/CSV metric vintage or denominator mismatch is UNKNOWN; no speculative correction or source promotion is made.
- +2% and +15% targets are not configured in this Run #553 probability-metric JSON; no validated estimates for those targets are claimed.

## 5. Acceptance and decision
- PASS: artifact ZIP integrity and source hashes; 3,000/3,000 selected-key joins; selected-row label parity; exact 152-row H+1 missing-label census and coverage-boundary finding; independently recomputed target metrics from exported CSV rows.
- FAIL / OPEN: JSON/CSV metric parity (all recall fields and +20 precision/base-rate mismatch); 152 H+1 universe labels are right-censored; cause of metric vintage mismatch UNKNOWN.
- Run #553 remains EXPLORATORY / NOT VALIDATED. No confidence intervals accepted; no selector ranking or threshold change; no claim of validated prospective 2%–20% capture.
- Required follow-up: reconcile the metric generator's exact TP/FP/FN and eligible-universe snapshot against the two exported CSVs, then regenerate JSON and CSV from one immutable metric table. Add a test that fails the run if any target-wise TP/FP/FN, denominator, or base-rate parity differs. Separately retain H+1 censored rows as UNKNOWN_CENSORED_NO_NEXT_SESSION_ROW, not negatives.
- ₹0; no paid API, external contact, synthetic labels, fabricated timestamps, workflow dispatch or production change. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
Decision: PART54_RUN553_ARTIFACT_PASS__152_H1_LABELS_CENSORED_BY_ABSENT_NEXT_SESSION_ROWS__SELECTED_LABEL_JOIN_3000_OF_3000_PASS__CSV_METRICS_RECOMPUTED__JSON_CSV_PARITY_FAIL_OPEN__V11_4_NOT_VALIDATED__NO_PRODUCTION_CHANGE.
