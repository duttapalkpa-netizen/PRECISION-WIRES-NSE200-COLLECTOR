# PRECISION-WIRES V11.3 — PART-111/68
Date: 2027-01-02 | ₹0 | Offline retrospective diagnostic only

## Preflight and permission boundary
- Main Continuity Ledger freshly fetched from `main`: blob `92a3862099ed25c23267b5158388dfd802251fec`; latest main-ledger entry remains PART-111/64. PART-111/65–67 are in Library/QA branches but not merged into main ledger.
- G0 permission record blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`: decision BLOCKED; approval provenance UNVERIFIED; datasets, purposes, retrieval modes and workflow scopes empty.
- Used retained Run #553 archive only, byte-for-byte verified. No new NSE collection, endpoint probe, workflow dispatch, model training, formal backtest/replay, live scan or production change.

## Source integrity and population
- ZIP bytes: 63,733,200; SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`; ZIP integrity PASS.
- Daily panel: 510,916 rows; labels: 259,326 cutoff-symbol rows; one-to-one join: 259,326; feature-valid: 248,239; history-incomplete excluded: 11,087.
- Cutoffs: 100 from 2026-07-24 through 2026-12-10. The last cutoff is historical, not live. The new relaxed diagnostic rules flag 203 historical rows: 41 Early Accumulation RVOL≥1.0, 72 Pre-breakout RVOL≥1.0 within 5%, 61 Pre-breakout RVOL≥1.2 within 3%, and 29 Triple Confirmation.
- Features are cutoff-time only: RVOL20 = cutoff volume / mean of prior 20 observed sessions; bullish structure = Close > EMA20 > EMA50; breakout uses previous 20 observed highs. No forward feature inputs.

## New threshold sweep
- RVOL thresholds: 1.0, 1.2, 1.5, 2.0, 2.5, 3.0.
- Pre-breakout distance bands: 1%, 3%, 5% below prior 20-session high.
- Outcomes: +2% H+1/H+3/H+5, +5% H+1/H+3/H+5, and +10/+20/+50% H+5.
- For every cell, TP/FP/FN/TN, Precision, Recall and false-positive rate are recorded in `PART111_68_RVOL_THRESHOLD_SWEEP.csv`.

## Key result: Early Accumulation, +5% H+5
| RVOL threshold | Signals | TP | FP | FN | Precision | Recall | FP rate |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.0 | 16,103 | 5,273 | 10,830 | 72,130 | 32.75% | 6.81% | 67.25% |
| 1.2 | 12,074 | 4,046 | 8,028 | 73,357 | 33.51% | 5.23% | 66.49% |
| 1.5 | 8,236 | 2,846 | 5,390 | 74,557 | 34.56% | 3.68% | 65.44% |
| 2.0 | 5,018 | 1,794 | 3,224 | 75,609 | 35.75% | 2.32% | 64.25% |
| 2.5 | 3,413 | 1,248 | 2,165 | 76,155 | 36.57% | 1.61% | 63.43% |
| 3.0 | 2,499 | 905 | 1,594 | 76,498 | 36.21% | 1.17% | 63.79% |

- Lowering RVOL threshold from 1.5 to 1.0 recovers 2,427 additional +5% H+5 winners (TP +85.3%) and raises recall from 3.68% to 6.81% (+85.3% relative), while precision falls 1.81 percentage points and FP count rises by 5,440. This is a recall/precision trade-off, not an unqualified improvement.
- RVOL 2.5 has the highest precision in this grid (36.57%) but only 1.61% recall. It is not selected as a production threshold.

## Temporal stability check
The first 70 cutoff dates and last 30 cutoff dates were separately summarized for Early Accumulation +5% H+5. For RVOL 1.0, precision/recall are 34.38%/7.78% in the first 70 cutoffs and 29.01%/5.10% in the last 30. This deterioration warns that the all-period threshold association is not stable; no held-out/prospective proof exists. Full results: `PART111_68_TEMPORAL_STABILITY.csv`. Re-running the script reproduced the sweep and temporal CSV deterministically.

## Acceptance
- RVOL × pre-breakout-distance threshold grid: PASS_DIAGNOSTIC.
- Missed-winner/false-positive trade-off quantified: PASS_DIAGNOSTIC.
- Temporal stability: quantified; deterioration observed.
- Prospective lead time, validated predictive lift, executable returns and live Radar: NOT ESTABLISHED.
- PIT identity: NOT PROVEN; PART-111/66 found 35,400 rows missing static ISIN and historical PIT continuity unproven.
- G0 BLOCKED; Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged; ₹0.

Decision: `PART111_68_RVOL_THRESHOLD_SWEEP_PASS_DIAGNOSTIC__RECALL_GAIN_WITH_PRECISION_TRADEOFF__TEMPORAL_DETERIORATION_OBSERVED__NO_PROSPECTIVE_PROOF__G0_BLOCKED__PRODUCTION_UNCHANGED__INR0`