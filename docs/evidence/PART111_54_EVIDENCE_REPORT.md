# PRECISION-WIRES V11.3 — PART-111/54
Date: 2027-01-01 (Asia/Kolkata) | Cost: INR 0

## Preflight
Main Ledger freshly read: blob `5b2cc96e445c5acba7d27ed63c4d3da7354c41fe`, PART-111/53 present. G0 permission record blob `ef9df10bd657a27adca5735e6e30a6572a2a5881` remains `BLOCKED`; approval provenance `UNVERIFIED`; no authorized datasets/purposes/retrieval/workflow scopes. PART-111/53 report, script and stability CSVs retrieved from Library. No new NSE collection, endpoint probe, workflow dispatch, backtest/replay or production edit.

## Method
Re-aggregated existing PART-111/53 per-cutoff confusion matrices only. Within each target/horizon, cutoffs were sorted by underlying base-rate (positives/n) and divided into four equal-count quartiles (LOW, MID_LOW, MID_HIGH, HIGH; 25 cutoffs each). For each of 8 existing rules, TP/FP/FN/TN were pooled within regime; precision, recall and lift recomputed from pooled counts. This is a descriptive prevalence-regime diagnostic, not independent holdout validation. No source stock rows were newly collected or relabelled.

## Key result — +5% H+1
Volume 1.5x pooled regime metrics:
- LOW: TP 1,009; FP 8,939; FN 2,533; precision 10.14%; recall 28.49%; lift 1.86.
- HIGH: TP 1,910; FP 7,957; FN 7,182; precision 19.36%; recall 21.01%; lift 1.40.
Triple confluence (V15 + PRICE + CLOSE_BR):
- LOW: TP 240; FP 1,393; FN 3,302; precision 14.70%; recall 6.78%; lift 2.69.
- HIGH: TP 235; FP 764; FN 8,857; precision 23.52%; recall 2.58%; lift 1.71.
Interpretation: high-prevalence regimes increase precision but reduce recall, and triple confluence misses the overwhelming majority of winners. Low-prevalence regimes show higher lift but more false positives relative to true positives. There is no single rule that solves both FP and FN.

## +2/+3 cross-check
+2% H+1 V15 lift: LOW 1.34 vs HIGH 1.03; recall 20.59% vs 16.52%. +3% H+1 V15 lift: LOW 1.52 vs HIGH 1.11; recall 23.08% vs 17.79%. For +5% H+3, V15 lift: LOW 1.78 vs HIGH 1.27; recall 26.47% vs 20.64%. Triple confluence has low recall in both regimes. These patterns show prevalence-regime dependence, not a proven causal market-state effect.

## Reproducibility
Input PART111_53_DAILY_CUTOFF_METRICS.csv SHA-256 `f4c7511eed3ffb573a26671d63e586130c0547b57cf8d7dd9225d2fc4f917332`. Script SHA-256 `553483b7fa81ae3d1205f2bf96f918e6885f624fd4b7a72d8015de66f6cbfa59`. Output CSV SHA-256 `aecc583b85ad216a45254184bc45d6bc0dbadc4a0f1d1f43a77fe63777cb3388`. Two clean runs produced byte-identical 288-row CSVs.

## Acceptance
New reproducible regime-confusion diagnostic PASS; independent rerun PASS. Predictive accuracy improvement NOT PROVEN; no before/after model test, no authorized backtest, no production change. G0 BLOCKED; PIT/ISIN not established. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged.

Decision: `PART111_54_BASE_RATE_QUARTILE_FP_FN_DIAGNOSTIC_REPRODUCED__LOW_BASE_RATE_HIGHER_LIFT_LOWER_PRECISION__HIGH_BASE_RATE_HIGHER_PRECISION_LOWER_RECALL__TRIPLE_CONFLUENCE_RECALL_WEAK__NO_ACCURACY_LIFT_CLAIM__G0_BLOCKED__INR0`.