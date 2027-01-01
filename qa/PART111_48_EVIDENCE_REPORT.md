# PRECISION-WIRES V11.3 — PART-111/48
Date: 2027-01-01 (Asia/Kolkata)
Priority: 95/100 (priority estimate, not measured)
Scope: Re-analysis of retained Run #553 V11.4 diagnostic counts already independently reproduced in PART-111/40, /41 and /46. No new collection, workflow, backtest, replay, production edit or refit. Cost ₹0.

## Preflight
Main Continuity Ledger read; PART-111/47 present. G0 blob ef9df10bd657a27adca5735e6e30a6572a2a5881 remains BLOCKED; approval provenance UNVERIFIED; authorization scopes empty. Library PART-111/40, /41, /46 and /47 inspected; prior PASS tasks reused.

## New reproducible output
Score-null share of FN = score-null positive labels / all FN × 100.
Residual FN = all FN − score-null positive labels.
FP share of selected = FP / 3,000 × 100.

| Target | Horizon | Score-null share of FN | Residual FN | FP share of selected |
|---:|:---:|---:|---:|---:|
| +2% | H+1 | 0.14013644% | 102,613 | 35.2333% |
| +3% | H+1 | 0.17309024% | 60,557 | 50.3000% |
| +5% | H+1 | 0.21225789% | 22,566 | 76.9000% |
| +2% | H+3 | 0.13891436% | 179,717 | 2.1667% |
| +3% | H+3 | 0.15921935% | 126,667 | 4.4333% |
| +5% | H+3 | 0.19983172% | 56,934 | 15.9000% |
| +2% | H+5 | 0.13724965% | 205,183 | 0.8667% |
| +3% | H+5 | 0.15086101% | 162,818 | 1.6333% |
| +5% | H+5 | 0.18162045% | 91,783 | 6.1000% |

## Interpretation
The 332 score-null rows explain only 0.13724965%–0.21225789% of all FN. Thus the depth-20 score-null defect alone cannot resolve the dominant missed-winner burden; 99.78774211%–99.86275035% of FN remain outside this bucket.
FP burden ranges from 0.8667% to 76.9000% of selected rows; the largest is +5% H+1 (2,307/3,000), the smallest +2% H+5 (26/3,000).
This refines research priority: retain the safe depth>=21 correction specification, but do not treat it as the main recall solution. Broad FN / low recall needs separate authorized investigation. No score or selector change is proposed.

## Boundaries
Counts derive from the retained Run #553 V11.4 Historical Winner Separation Top-30 high-touch diagnostic, not V11.3 Production Selector. Labels are future maximum-high, not close-capture or executable returns. Historical panel 200-label / 188-unique-session / 12 holiday-duplicate defect remains; PIT/ISIN admission not accepted. Accuracy improvement NOT PROVEN; G0 BLOCKED; backtest/replay NOT AUTHORIZED / NOT RUN; production unchanged; ₹0.

Decision: PART111_48_FN_ATTRIBUTION_REPRODUCED__SCORE_NULL_EXPLAINS_ONLY_0_1372_TO_0_2123_PCT_OF_FN__FP_BURDEN_0_8667_TO_76_9000_PCT__DEPTH_FIX_NOT_DOMINANT_RECALL_SOLUTION__NO_ACCURACY_LIFT_CLAIM__V11_4_ONLY__G0_BLOCKED__INR0
