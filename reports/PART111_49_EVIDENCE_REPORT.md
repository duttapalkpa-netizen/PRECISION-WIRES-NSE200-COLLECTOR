# PRECISION-WIRES V11.3 — PART-111/49
Date: 2027-01-01 (Asia/Kolkata)
Priority: 95/100 (priority estimate, not measured)
Scope: Offline re-analysis of exact Run #553 V11.4 Top-30 diagnostic confusion counts already reconciled in PART-111/40, /46 and /48. No new collection, dispatch, backtest, replay, production edit or refit. Cost ₹0.

## Preflight
- Main Continuity Ledger read from `main`; PART-111/48 is present. Live blob: `483740921563d5e040b64a415646f8bb9f8f354a`.
- G0 register live blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`: `BLOCKED`; approval provenance `UNVERIFIED`; authorized scopes empty.
- Library PART-111/46, /47 and /48 evidence inspected; prior PASS work reused.
- All inputs are existing confusion counts from Run #553. Scope remains V11.4 Historical Winner Separation Top-30 diagnostic, not V11.3 Production Selector.

## New reproducible output: class-imbalance-aware quality diagnostics
For each of nine target/horizon cells, independently derive:
- Precision = TP / (TP + FP)
- Specificity = TN / (TN + FP)
- F1 = 2TP / (2TP + FP + FN)
- Balanced accuracy = 0.5 × [TP/(TP+FN) + TN/(TN+FP)]
- FP per TP = FP / TP

These metrics add a class-imbalance-aware view. The high specificity values (99.02%–99.95%) must not be mistaken for strong winner capture: balanced accuracy is only 50.59%–52.00%, and F1 is 2.81%–8.06%, because the false-negative burden is large relative to true positives.

| Target | Horizon | Precision | Specificity | F1 | FP / TP | Balanced accuracy |
|---:|:---:|---:|---:|---:|---:|---:|
| +2% | H+1 | 64.7667% | 99.3157% | 3.6082% | 0.5440 | 50.5858% |
| +3% | H+1 | 49.7000% | 99.2341% | 4.5769% | 1.0121 | 50.8165% |
| +5% | H+1 | 23.1000% | 99.0219% | 5.2686% | 3.3290 | 50.9976% |
| +2% | H+3 | 97.8333% | 99.9149% | 3.1576% | 0.0221 | 50.7598% |
| +3% | H+3 | 95.5667% | 99.8974% | 4.3199% | 0.0464 | 51.0536% |
| +5% | H+3 | 84.1000% | 99.7612% | 8.0644% | 0.1891 | 51.9982% |
| +2% | H+5 | 99.1333% | 99.9489% | 2.8131% | 0.0087 | 50.6879% |
| +3% | H+5 | 98.3667% | 99.9475% | 3.4920% | 0.0166 | 50.8625% |
| +5% | H+5 | 93.9000% | 99.8888% | 5.7627% | 0.0650 | 51.4307% |

## Error interpretation and correction decision
- Specificity is inflated by the large negative class and cannot alone validate a useful momentum selector.
- F1 and balanced accuracy expose weak positive-class capture despite apparently high specificity and, in several cells, high precision.
- +5% H+3 has the highest F1 (8.0644%) and balanced accuracy (51.9982%) among these nine cells, but remains a weak diagnostic result, not a validated strategy.
- No model change was applied and no before/after test exists. Therefore predictive accuracy improvement is NOT PROVEN. This Part improves evaluation quality and prioritization only; it does not satisfy a claim of model accuracy lift.
- Next research priority, once authorization and valid PIT/ISIN data are established: investigate broad FN causes and temporal/session label integrity, not merely the small score-null subset. Do not alter selector or score formulas now.

## Integrity and limitations
- Source population and confusion counts: retained Run #553 artifact #17138800063, exact-key reconciled and independently reproduced in PART-111/40, /41 and /46.
- Known 200-label / 188-unique-session / 12 holiday-duplicate panel defect remains. PIT membership and per-session ISIN continuity are not accepted.
- High-touch labels are future maximum-high labels, not close-capture or executable returns. V11.3 production metrics NOT ACCEPTED.
- G0 BLOCKED; no new collection, workflow, backtest or replay. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged. Spend ₹0.

Decision: `PART111_49_CLASS_IMBALANCE_DIAGNOSTICS_REPRODUCED__F1_2_8131_TO_8_0644_PCT__BALANCED_ACCURACY_50_5858_TO_51_9982_PCT__SPECIFICITY_NOT_SUFFICIENT__NO_ACCURACY_LIFT_CLAIM__V11_4_ONLY__G0_BLOCKED__INR0`
