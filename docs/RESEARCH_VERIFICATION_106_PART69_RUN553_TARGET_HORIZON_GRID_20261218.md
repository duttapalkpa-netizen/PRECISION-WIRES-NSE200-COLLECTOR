# PRECISION-WIRES Research Verification 106 — Part-69
Date: 18-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Scope: Existing Run #553 — target-wise +2/+5/+10/+15/+20% outcome grid across H+1/H+3/H+5; research-only.

## 1. Mandatory continuity preflight and PASS reuse
- Re-read main Master Continuity Ledger through Part-67 (pre-Part-69 blob `b578c7aad1c7f3df69afbd3b5c5bca68feeebf08`).
- Reused Run #553 (`50098090645`), artifact `17138800063`, original source ZIP and Part-63/64 exact-Decimal metric validation. Part-64 dedicated CI `50235522357` remains 7/7 PASS and was not rerun.
- Reused original artifact files; no NSE acquisition, no new dataset build, no 200-session rebuild, no Engine A–E/CORE-672 rerun, no workflow dispatch, no selector/production modification.
- Part-68 report was not present at the expected GitHub path and was not assumed complete; Part-69 records its own independent source/evidence boundary.

## 2. Source identity and structural QA
- Source run `50098090645`; artifact `17138800063`; ZIP size `63,733,200` bytes; independently recomputed ZIP SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- Universe file `outputs/backtest/walk_forward_universe_probabilities.csv`: `259,326` rows, `259,326` unique (CUT_OFF,SYMBOL) keys, `100` cutoffs. Internal file SHA-256 `4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af`.
- Prediction file `outputs/backtest/walk_forward_predictions.csv`: `3,000` rows, `3,000` unique keys. Internal file SHA-256 `5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227`.
- Selected join `3,000/3,000`; exactly 30 selected rows for each of 100 cutoffs. All 3,000 selected rows have valid H+1/H+3/H+5 labels.
- H+1 universe contains 152 missing forward labels; they remain UNKNOWN. H+3/H+5 contain no missing forward labels in this artifact.

## 3. Outcome definition and method
- Outcomes use `FUT1_HIGH_PCT`, `FUT3_HIGH_PCT`, `FUT5_HIGH_PCT`. The source `future_outcomes()` implementation defines each as the maximum HIGH over the next 1/3/5 sessions divided by cutoff CLOSE minus one. These are cumulative high-touch outcomes, not close-to-close returns and not guaranteed executable fills.
- Every threshold is compared using exact `Decimal(raw CSV token) >= Decimal(target)`; no binary-float rounding. Universe positives and Top-30 TP/FP/FN are calculated separately for each of 15 cells.
- The same existing overall `WINNER_PROBABILITY_PCTL` Top-30 selection is evaluated against all 15 outcomes. The artifact only supplies model probabilities for +5 H+1, +10 H+3 and +20 H+5. This is a retrospective outcome grid, NOT 15 target-specific models or 15 independently optimized rankings.

## 4. Full 15-cell results
| Target | Valid universe | Winners | Top-30 TP | FP | FN | Precision | Recall | Base rate | Lift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +2% H1 | 259,174 | 104,700 | 1,943 | 1,057 | 102,757 | 64.77% | 1.86% | 40.40% | 1.60x |
| +5% H1 | 259,174 | 23,307 | 693 | 2,307 | 22,614 | 23.10% | 2.97% | 8.99% | 2.57x |
| +10% H1 | 259,174 | 4,138 | 152 | 2,848 | 3,986 | 5.07% | 3.67% | 1.60% | 3.17x |
| +15% H1 | 259,174 | 1,586 | 61 | 2,939 | 1,525 | 2.03% | 3.85% | 0.61% | 3.32x |
| +20% H1 | 259,174 | 55 | 6 | 2,994 | 49 | 0.20% | 10.91% | 0.02% | 9.42x |
| +2% H3 | 259,326 | 182,902 | 2,935 | 65 | 179,967 | 97.83% | 1.60% | 70.53% | 1.39x |
| +5% H3 | 259,326 | 59,571 | 2,523 | 477 | 57,048 | 84.10% | 4.24% | 22.97% | 3.66x |
| +10% H3 | 259,326 | 10,209 | 1,265 | 1,735 | 8,944 | 42.17% | 12.39% | 3.94% | 10.71x |
| +15% H3 | 259,326 | 3,034 | 540 | 2,460 | 2,494 | 18.00% | 17.80% | 1.17% | 15.39x |
| +20% H3 | 259,326 | 594 | 246 | 2,754 | 348 | 8.20% | 41.41% | 0.23% | 35.80x |
| +2% H5 | 259,326 | 208,439 | 2,974 | 26 | 205,465 | 99.13% | 1.43% | 80.38% | 1.23x |
| +5% H5 | 259,326 | 94,767 | 2,817 | 183 | 91,950 | 93.90% | 2.97% | 36.54% | 2.57x |
| +10% H5 | 259,326 | 22,191 | 1,928 | 1,072 | 20,263 | 64.27% | 8.69% | 8.56% | 7.51x |
| +15% H5 | 259,326 | 6,866 | 1,038 | 1,962 | 5,828 | 34.60% | 15.12% | 2.65% | 13.07x |
| +20% H5 | 259,326 | 2,083 | 563 | 2,437 | 1,520 | 18.77% | 27.03% | 0.80% | 23.36x |

## 5. Interpretation and limitations
- Best measured lift within this fixed Top-30 cohort is +20% H+3 (35.80x), but its precision is 8.20% and it is based on 246 hits among 3,000 selected rows; it is not evidence of a validated +20% prospective signal. H+5 +20% precision is 18.77%, recall 27.03%, lift 23.36x.
- +2% H+1 has 64.77% precision but 40.40% universe base rate and only 1.60x lift; the high hit fraction alone is not strong discrimination. +2% H+3/H+5 are extremely common cumulative high-touch outcomes and must not be interpreted as likely executable trades.
- The fixed Top-30 selection has low full-universe recall for many cells because only 3,000 of 259,326 eligible rows are selected. The grid describes this fixed cohort, not a replacement ranking.
- No slippage, liquidity/circuit constraints, entry price, stop, or trade-cost replay is included. High-touch does not equal close-to-close or realized profit.
- The artifact's 200 DATE values are not a fresh acceptance of 200 valid NSE sessions/PIT membership. Prior session-spine concerns remain. V11.4 remains NOT_VALIDATED; prospective 2–20% mover selection is NOT ESTABLISHED.

## 6. QA and reproducibility
- Focused QA: 10/10 checks PASS. See `qa/results/part69_run553_target_horizon_grid_qa_20261218.json`.
- Canonical table: `research/results/part69_run553_target_horizon_grid.csv`.
- Canonical evidence JSON: `research/results/part69_run553_target_horizon_grid.json`.
- Reproducible research-only script: `research/part69_run553_horizon_grid.py`.
- SHA-256 manifest: `qa/results/part69_run553_target_horizon_grid_manifest_20261218.json`.

## 7. Decision
`PART69_RUN553_REUSED__15_TARGET_HORIZON_OUTCOME_CELLS_EXACT_DECIMAL_PASS__152_H1_UNKNOWN_PRESERVED__3000_OF_3000_SELECTED_JOIN_PASS__FIXED_OVERALL_TOP30_RETROSPECTIVE_GRID_ONLY__NO_TARGET_SPECIFIC_MODEL_CLAIM__V11_4_NOT_VALIDATED__NO_PRODUCTION_OR_ENGINE_CHANGE`.

Controls: ₹0; free official-source project constraints retained; no synthetic rows, fabricated timestamps, paid APIs, external contact, production integration, or Engine A–E/CORE-672 rebuild. UNKNOWN is neither PASS nor FAIL.
