# PRECISION-WIRES V11.3 — PART-111/47
Date: 2027-01-01 (Asia/Kolkata)
Priority: 90/100 (priority estimate, not measured)
Scope: Existing retained Run #553 V11.4 diagnostic only; no data collection, workflow, backtest, replay, production edit or refit. Cost ₹0.

## Preflight
Main Ledger contains PART-111/46 exact original-artifact reconciliation. G0 permission register remains BLOCKED; approval provenance is UNVERIFIED; no datasets, purposes, retrieval modes, workflow refs or checkout refs are authorized. Library PART-111/45 and /46 evidence inspected. Prior PASS work was not repeated.

## New reproducible research output
Using the already reconciled PART-111/46 row-level counts, calculate the fraction of all universe-positive labels that sit in the 332 unscorable (blank RANKING_SCORE) rows:
score-null missed-winner share = score-null positive labels / all universe positive labels × 100.
This is a label-coverage diagnostic, not a new model score or accuracy estimate.

| Target | Horizon | Universe positives | Score-null positives | Missed-winner share |
|---:|:---:|---:|---:|---:|
| +2% | H+1 | 104,700 | 144 | 0.137536% |
| +3% | H+1 | 62,153 | 105 | 0.168938% |
| +5% | H+1 | 23,307 | 48 | 0.205947% |
| +2% | H+3 | 182,902 | 250 | 0.136685% |
| +3% | H+3 | 129,736 | 202 | 0.155701% |
| +5% | H+3 | 59,571 | 114 | 0.191368% |
| +2% | H+5 | 208,439 | 282 | 0.135291% |
| +3% | H+5 | 166,015 | 246 | 0.148179% |
| +5% | H+5 | 94,767 | 167 | 0.176222% |

Across all nine cells, 332 unscorable rows contain 144–282 positive labels depending on target/horizon; their share of universe positives ranges 0.135291%–0.205947%. This quantifies the winner-label exposure hidden by score-null eligibility. It does not imply those rows would be selected after a fix.

## Error and safe correction
Root cause carried forward from PART-111/43: history depth 20 is admitted although pct_change(20) needs 21 observations. Keep the 20-period definition unchanged; mark rows unscorable until depth ≥21. Do not shorten the period, impute, or alter production scoring. The diagnostic shows the missed-winner share is small but non-zero; no predictive accuracy improvement is established.

## Boundaries
The denominator and confusion counts are from the retained Run #553 V11.4 Historical Winner Separation Top-30 panel, not V11.3 Production Selector. PIT/ISIN admission is not established. FP/FN remain diagnostic only. No authorized backtest/replay was run. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR remain unchanged.

Decision: PART111_47_SCORE_NULL_MISSED_WINNER_SHARE_REPRODUCED__9_OF_9_CELLS__0_135291_TO_0_205947_PCT__ROOT_CAUSE_DEPTH20_VS_PCT_CHANGE20__NO_ACCURACY_LIFT_CLAIM__V11_4_DIAGNOSTIC_ONLY__G0_BLOCKED__INR0
