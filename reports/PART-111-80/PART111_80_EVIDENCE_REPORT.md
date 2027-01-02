# PRECISION-WIRES V11.3 — PART-111/80
Date: 2027-01-02 (Asia/Kolkata) | Cost: ₹0

## Objective
Test whether regime-aware signal-family selection learned only from the first 70 chronological cutoffs generalizes to the last 30 cutoffs, using a fixed 30-candidate budget per cutoff. This is an offline historical holdout diagnostic, not a live or prospective scanner.

## Preflight and authorization boundary
- Main Continuity Ledger `main` blob SHA-1: `92a3862099ed25c23267b5158388dfd802251fec`; latest recorded entry remains PART-111/64. PART-111/65–79 have not been reconciled into main.
- G0 `config/permissions/nse_research_permission.json` blob SHA-1: `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision `BLOCKED`; approval provenance `UNVERIFIED`; authorized entity, datasets, purposes, retrieval modes and workflow scopes are empty.
- Only retained Run #553 and PART-111/66 corrected forward-label-v2 were used. No new NSE retrieval, endpoint probe, workflow dispatch, training, cost-aware replay, production edit or spend.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged.

## Data and integrity
- Run #553 ZIP: 63,733,200 bytes; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`; ZIP integrity PASS.
- Daily panel: 510,916 rows; cutoff-symbol universe: 259,326 rows; corrected labels: 259,326 rows; 100 cutoff dates.
- Universe/label join is one-to-one; existing stored baseline has exactly 30 predictions per cutoff.
- First 70 chronological cutoffs form the training period; final 30 form the untouched historical holdout period.
- Every compared family uses cutoff-only features. Future labels are used only for evaluation. Rolling volume/high references exclude the cutoff bar.

## Method
Seven predefined signal families were evaluated: RVOL_SIGNAL, PRICE_STRUCTURE, BREAKOUT_20D, VOLUME_PLUS_STRUCTURE, PREBREAKOUT, TRIPLE_CONFIRMATION and EARLY_ACCUMULATION_PROXY. Each family forms a fixed Top-30 per cutoff by family membership, then existing RANKING_SCORE, WINNER_PROBABILITY and SYMBOL tie-breaks.

Two diagnostic selection schemes were tested:
1. Target/horizon-specific family selection: choose the best family inside each regime using first70 precision for each target/horizon; evaluate that selected family on last30. This is deliberately identified as a high-flexibility/overfit-prone diagnostic.
2. Robust one-family-per-regime selection: choose a single family per breadth regime using the mean first70 precision delta across +2% and +5% at H+1/H+3/H+5; freeze that choice and evaluate all +2/+5/+10/+20/+50 targets and H+1/H+3/H+5 on last30. This is the primary holdout test.

## Robust one-family-per-regime selection
| Regime | Family selected using first70 | Training mean precision delta |
|---|---|---:|
| BROAD_RISK_OFF | RVOL_SIGNAL | -0.178 pp |
| BROAD_RISK_ON | RVOL_SIGNAL | +0.449 pp |
| MIXED_BREADTH | TRIPLE_CONFIRMATION | +0.819 pp |

## Primary holdout results — robust frozen family selection
| Target | Horizon | Adaptive precision | Baseline precision | Δ precision (pp) | Δ TP | Δ FP | Recovered baseline misses |
|---|---|---:|---:|---:|---:|---:|---:|
| +2% | H+1 | 64.63% | 66.74% | -2.113 | -19 | +19 | 94 |
| +2% | H+3 | 78.29% | 79.40% | -1.105 | -13 | +9 | 124 |
| +2% | H+5 | 83.01% | 83.65% | -0.640 | -9 | +5 | 130 |
| +5% | H+1 | 23.36% | 24.69% | -1.335 | -12 | +12 | 30 |
| +5% | H+3 | 43.98% | 45.91% | -1.931 | -19 | +15 | 60 |
| +5% | H+5 | 52.21% | 54.11% | -1.907 | -19 | +15 | 71 |
| +10% | H+1 | 5.56% | 5.56% | 0.000 | 0 | 0 | 8 |
| +10% | H+3 | 13.50% | 13.44% | +0.060 | 0 | -4 | 23 |
| +10% | H+5 | 19.93% | 21.08% | -1.150 | -11 | +7 | 27 |
| +20% | H+1 | 0.22% | 0.22% | 0.000 | 0 | 0 | 0 |
| +20% | H+3 | 2.92% | 3.36% | -0.435 | -4 | 0 | 4 |
| +20% | H+5 | 4.98% | 5.52% | -0.541 | -5 | +1 | 8 |
| +50% | H+1 | 0.00% | 0.00% | 0.000 | 0 | 0 | 0 |
| +50% | H+3 | 0.11% | 0.11% | +0.001 | 0 | -4 | 0 |
| +50% | H+5 | 0.45% | 0.56% | -0.111 | -1 | -3 | 0 |

## Key findings
- The frozen regime-aware family selector failed to beat baseline precision in all six primary +2%/+5% holdout cells: 0/6 positive precision deltas.
- +2% precision fell by 0.640–2.113 percentage points; +5% precision fell by 1.335–1.931 percentage points.
- At +5% H+1, 30 baseline misses were recovered, but TP fell by 12 and FP rose by 12; recovered misses do not imply net improvement.
- At +5% H+3, 60 baseline misses were recovered, but TP fell by 19 and FP rose by 15.
- At +5% H+5, 71 baseline misses were recovered, but TP fell by 19 and FP rose by 15.
- Target/horizon-specific family selection looked somewhat better for +2% (aggregate precision deltas +0.111, -0.224, +0.131 pp at H+1/H+3/H+5), but degraded +5% materially (-9.292, -9.405, -1.907 pp). The contrast shows high selection sensitivity and argues against promoting those results.
- The experiment does not establish a prospective edge, and the 100-cutoff historical window is not an independent real-time test.

## Acceptance
- Retained-source integrity and exact joins: PASS_DIAGNOSTIC.
- First70-only selection and last30 evaluation separation: PASS_DIAGNOSTIC.
- Robust +2%–+5% holdout improvement: NOT ACHIEVED / HOLD.
- False-positive control: NOT ACHIEVED for +5% under the adaptive family selector.
- Prospective detection capability: NOT PROVEN.
- PIT identity: NOT PROVEN.
- G0: BLOCKED / approval provenance UNVERIFIED.
- Production: UNCHANGED.

## Next highest-impact task
Do not tune again against the same last30. Resolve G0 and PIT identity with documentary evidence, then obtain an authorized, timestamped prospective observation window. If authorization remains unavailable, continue only bounded retrospective diagnostics and retain HOLD.
