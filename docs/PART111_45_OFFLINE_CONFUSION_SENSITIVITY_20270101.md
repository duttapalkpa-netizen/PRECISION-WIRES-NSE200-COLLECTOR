# PRECISION-WIRES V11.3 — PART-111/45
Date: 2027-01-01 (Asia/Kolkata)
Priority: 100/100 — independent arithmetic reconciliation of PART-111/40 confusion matrices against PART-111/44 score-null denominator exclusions
Mode: retained artifacts only; ₹0; no collection, workflow dispatch, backtest, replay, production edit, or model refit.

## 1. Preflight and gates
- Main Ledger fetched from main; current blob before this append: 96a8e5fa654f0d6d31e061d5d87c467817e4439f. PART-111/44 is present.
- G0 register fetched live: blob ef9df10bd657a27adca5735e6e30a6572a2a5881; decision BLOCKED; approval provenance UNVERIFIED; no authorized datasets, purposes, retrieval modes, workflows, or checkouts.
- Library: PART-111/40 full-universe confusion table, PART-111/44 denominator CSV/report, and PART-111/39 cohort outcome report inspected. Prior PASS checks were reused, not repeated.
- All computations below are diagnostic sensitivity only. PART-111/40 is V11.4 Historical Winner Separation Top-30, not V11.3 Production Selector; PIT/ISIN acceptance remains unestablished.

## 2. New reconciliation method
- PART-111/40 supplies TP/FP/FN/TN for 3,000 selected Top-30 rows across 100 cutoffs. PART-111/44 independently identifies 332 score-null rows, none in Top-30, and gives target-wise matured labels.
- Since the 332 rows are not selected, TP and FP remain unchanged in this sensitivity calculation. For each target/horizon, subtract PART-111/44 excluded positives from FN and excluded negatives (332 minus excluded positives) from TN.
- This is a denominator sensitivity arithmetic bridge, not a new model evaluation or authorized acceptance of PIT labels. It assumes the PART-111/40 universe and PART-111/44 score-null rows refer to the same retained panel and keys as already documented; the current report does not independently re-open the 106MB universe CSV bytes.

## 3. Reconciled confusion sensitivity
| Target | Horizon | Excluded + | Excluded − | FN before → after | TN before → after | Precision | Recall before → sensitivity |
|---:|:---:|---:|---:|---:|---:|---:|---:|
| +2% | H+1 | 144 | 188 | 102,757 → 102,613 | 153,417 → 153,229 | 64.7667% | 1.8558% → 1.8583% |
| +3% | H+1 | 105 | 227 | 60,662 → 60,557 | 195,512 → 195,285 | 49.7000% | 2.3989% → 2.4030% |
| +5% | H+1 | 48 | 284 | 22,614 → 22,566 | 233,560 → 233,276 | 23.1000% | 2.9734% → 2.9795% |
| +2% | H+3 | 250 | 82 | 179,967 → 179,717 | 76,359 → 76,277 | 97.8333% | 1.6047% → 1.6069% |
| +3% | H+3 | 202 | 130 | 126,869 → 126,667 | 129,457 → 129,327 | 95.5667% | 2.2099% → 2.2133% |
| +5% | H+3 | 114 | 218 | 57,048 → 56,934 | 199,278 → 199,060 | 84.1000% | 4.2353% → 4.2434% |
| +2% | H+5 | 282 | 50 | 205,465 → 205,183 | 50,861 → 50,811 | 99.1333% | 1.4268% → 1.4287% |
| +3% | H+5 | 246 | 86 | 163,064 → 162,818 | 93,262 → 93,176 | 98.3667% | 1.7776% → 1.7802% |
| +5% | H+5 | 167 | 165 | 91,950 → 91,783 | 164,376 → 164,211 | 93.9000% | 2.9726% → 2.9778% |

- Across nine cells, precision is unchanged because none of the 332 excluded rows was selected. Sensitivity-adjusted recall rises by only 0.0019–0.0081 percentage points; this is a denominator effect, not predictive accuracy improvement.
- Conventional FP/FN remain descriptive V11.4 diagnostic counts only, not accepted V11.3 production-selector metrics.

## 4. Acceptance limits
- Arithmetic reconciliation: PASS (derived from the published PART-111/40 and PART-111/44 exact counts).
- Denominator sensitivity: quantified for all nine +2/+3/+5 × H+1/H+3/H+5 cells.
- Predictive accuracy improvement: NOT PROVEN.
- V11.3 production FP/FN/precision/recall: NOT COMPUTABLE / NOT ACCEPTED because the retained Top-30 is V11.4 and PIT/G0 gates remain blocked.
- G0: BLOCKED; PIT/ISIN: NOT ESTABLISHED; backtest/replay: NOT AUTHORIZED / NOT RUN; production changes: none; spend ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged.

Decision: PART111_45_OFFLINE_CONFUSION_DENOMINATOR_SENSITIVITY_RECONCILED__9_OF_9_CELLS__PRECISION_UNCHANGED__RECALL_DELTA_0_0019_TO_0_0081_PP__V11_4_DIAGNOSTIC_ONLY__V11_3_METRICS_NOT_ACCEPTED__G0_BLOCKED__INR0.