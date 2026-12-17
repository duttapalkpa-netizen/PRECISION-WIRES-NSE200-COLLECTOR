# Research Verification 106 — Part-56
Date: 17-Dec-2026 (Asia/Kolkata)
Scope: Run #553 exact source identity and offline metric population reconciliation. Research-only; no production change.

## Exact run/source identity
- Run #553 / ID 50098090645 / attempt 1; workflow head SHA: bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd.
- Job 154462049784 (collect-and-test) SUCCESS; Checkout step SUCCESS.
- At the exact head, .github/workflows/nse_collector.yml uses actions/checkout@v4 without an explicit ref; the default event checkout is the run head.
- pipeline/walk_forward_backtest.py fetched at that exact SHA has blob SHA-1 d085f7a2d35a88b4c4eaba65144a429a06961b09, matching Part-55's inspected source. Source identity is confirmed.
- Workflow blob SHA-1 215374af536e9518c633f119c8eea481bfa1ec8a.
- Artifact 17138800063: 63,733,200 bytes; independent ZIP SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd matches GitHub digest.

## Confirmed root cause
- Source lines 687–689 export universe_pred and pred separately.
- Lines 697–705 count JSON TP from pred but calculate universe positives/base-rate from all_by_date, a raw date-only population, not the exported eligible universe.
- Exact artifact populations: raw date-only = 265,522 rows; exported eligible universe = 259,326 rows; difference = 6,196 rows. The exported universe applies feature availability and HISTORY_DEPTH_AT_T >= 20 eligibility.
- Therefore original JSON recall/base-rate denominators and CSV full-universe metrics use different populations. This is the confirmed mismatch mechanism.

## Target-wise eligible-population reconciliation
| Target | Universe rows | Valid labels | Censored UNKNOWN | Positives | TP | FP | FN | Precision | Recall | Base rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 259,326 | 259,174 | 152 | 23,307 | 693 | 2,307 | 22,614 | 23.10% | 2.9734% | 8.9928% |
| +10% H+3 | 259,326 | 259,326 | 0 | 10,209 | 1,265 | 1,735 | 8,944 | 42.1667% | 12.3910% | 3.9367% |
| +20% H+5 | 259,326 | 259,326 | 0 | 2,187 | 568 | 2,432 | 1,619 | 18.9333% | 25.9717% | 0.84334% |

- Original Run #553 JSON recall/base-rate differs for all three targets. Exact values and comparisons are in the accompanying CSV/JSON metric table.
- The 152 H+1 rows remain UNKNOWN_CENSORED_NO_NEXT_SESSION_ROW; they are not negatives. H+3/H+5 have zero missing labels.

## Shadow parity and acceptance
- Constructed one immutable 3-row target metric table from the exact universe and selected-prediction CSVs. Its CSV and JSON serializations round-trip identically at 1e-12 tolerance (shadow serialization PASS).
- This does not retroactively validate the original Run #553 JSON. Original JSON/CSV parity remains FAIL/OPEN.
- PASS: run head, job/checkout step, exact source blob, artifact SHA-256, denominator population mismatch, independent target reconciliation, shadow serialization.
- NOT DONE: source patch, fresh workflow run, production change, selector/ranking change. No workflow dispatch.
- Next: research-only shared metric-table builder, explicit per-target valid-label denominators and H+1 censor mask; assert TP+FP=selected, TP+FN=eligible positives and JSON/CSV denominator parity; then run bounded regression before V11.4 acceptance.

₹0; free official sources only; no external contact, synthetic market rows or fabricated timestamps. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.

Decision: PART56_RUN553_HEAD_AND_SOURCE_IDENTITY_CONFIRMED__6196_RAW_ROWS_OUTSIDE_EXPORTED_ELIGIBLE_UNIVERSE__JSON_DENOMINATOR_MISMATCH_CONFIRMED__SHADOW_METRIC_TABLE_SERIALIZATION_PARITY_PASS__ORIGINAL_JSON_CSV_PARITY_FAIL_OPEN__152_H1_CENSORED_ROWS_UNKNOWN__NO_PRODUCTION_CHANGE
