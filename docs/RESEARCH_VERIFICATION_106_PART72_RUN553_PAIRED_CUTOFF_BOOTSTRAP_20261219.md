# PRECISION-WIRES Research Verification 106 — Part-72
Date: 19-Dec-2026 (Asia/Kolkata)  
Scope: Paired Top-30 vs Top-50/Top-100 cutoff analysis on immutable Run #553; shadow-only.

## Continuity and reuse
- Re-read Master Continuity Ledger, Part-71 report, Part-71 reproducer and capacity curve. Reused Run #553 / run 50098090645 / artifact 17138800063; no new market data, no 200-session rebuild, no Engine A–E/CORE-672 rerun, no workflow dispatch, no production change.
- Source ZIP SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`. Universe 259,326 rows, 100 cutoffs; recorded Top-30 3,000 rows.
- Ranking is unchanged `RANKING_SCORE`; Top-N cohorts are rank <=30, <=50, <=100. Recorded Top-30 equals recomputed rank <=30. Each cutoff has exactly 30/50/100 ranked candidates; H+1 valid-label denominators exclude UNKNOWN.
- All outcomes are raw-string `Decimal(value) >= Decimal(target)`. Outcome remains cumulative future HIGH touch, not executable close-to-close return or realized trade P&L.

## Method
- Five high-impact cohorts: H1 +2%, H1 +5%, H3 +10%, H3 +20%, H5 +20%.
- Per-cutoff paired comparison, 100 cutoffs, 30,000 circular moving-block bootstrap replicates. Block lengths 5 and 10 cutoffs were both used because adjacent cutoffs have overlapping forward outcome windows.
- Precision delta = expanded Top-N precision minus Top-30 precision; recall delta = expanded Top-N recall minus Top-30 recall. Confidence intervals are 95% percentile intervals, reported in percentage points (pp).
- This is a historical walk-forward capacity analysis, not an independent new holdout and not evidence of live execution.

## Main paired results
| Target | Top-50 Δ precision (95% CI, block 5 / 10) | Top-50 Δ recall (95% CI, block 5 / 10) | Top-100 Δ precision (95% CI, block 5 / 10) | Top-100 Δ recall (95% CI, block 5 / 10) |
|---|---|---|---|---|
| H1 +2% | -0.75 pp [-1.95,+0.53] / [-1.99,+0.67] | +1.20 pp [+1.14,+1.27] / [+1.14,+1.27] | -1.62 pp [-3.31,-0.04] / [-3.34,+0.09] | +4.17 pp [+3.94,+4.42] / [+3.90,+4.48] |
| H1 +5% | -1.82 pp [-2.72,-0.91] / [-2.67,-0.93] | +1.59 pp [+1.43,+1.77] / [+1.43,+1.78] | -3.89 pp [-5.05,-2.68] / [-5.24,-2.45] | +5.26 pp [+4.83,+5.76] / [+4.83,+5.75] |
| H3 +10% | -7.61 pp [-8.65,-6.55] / [-8.69,-6.55] | +4.54 pp [+4.14,+4.97] / [+4.13,+5.05] | -16.34 pp [-18.53,-14.22] / [-18.80,-13.84] | +12.91 pp [+12.09,+13.69] / [+12.15,+13.66] |
| H3 +20% | -2.06 pp [-2.72,-1.43] / [-2.75,-1.42] | +10.27 pp [+7.61,+13.06] / [+7.90,+13.09] | -4.50 pp [-5.59,-3.49] / [-5.73,-3.39] | +20.88 pp [+17.15,+25.09] / [+17.48,+25.08] |
| H5 +20% | -2.75 pp [-3.64,-1.82] / [-3.65,-1.80] | +11.43 pp [+9.90,+13.22] / [+9.66,+13.59] | -6.96 pp [-8.56,-5.55] / [-8.63,-5.53] | +29.67 pp [+27.35,+32.39] / [+27.04,+32.96] |

## What the rank bands add
- Rank 31–50: H1 +2 1,258 hits / 62.90%; H1 +5 371 / 18.55%; H3 +10 463 / 23.15%; H3 +20 61 / 3.05%; H5 +20 238 / 11.90%.
- Rank 51–100: H1 +2 3,107 / 62.26%; H1 +5 855 / 17.13%; H3 +10 855 / 17.10%; H3 +20 63 / 1.26%; H5 +20 380 / 7.60%.
- Incremental rank 31–50 produced at least one winner in 100/100 cutoffs for H1 +2, 96/100 H1 +5, 99/100 H3 +10, 36/100 H3 +20 and 83/100 H5 +20. Rank 31–100 combined produced hits in 100/100, 100/100, 100/100, 57/100 and 97/100 cutoffs respectively.
- Rank 31–50 is consistently stronger than rank 51–100 for H3 +10, H3 +20 and H5 +20. This supports a focused shadow-review hypothesis around ranks 31–50, not a broad Top-100 expansion.
- H3 +20 extra hits are sparse: 61 in rank 31–50 and 63 in rank 51–100. Despite the large recall delta, they appear in only 36 and 42 cutoffs respectively.
- H5 +20 adds 238 hits from ranks 31–50 (83 cutoffs) and another 380 from ranks 51–100 (93 cutoffs), but their precision (11.90% and 7.60%) is below Top-30's 18.77%.

## Interpretation and decision
- Recall gains are positive under both block lengths for all five targets and both Top-50/Top-100 comparisons.
- Precision falls in every comparison. The exception to a robust precision-loss conclusion is H1 +2 Top-50 (both CIs cross zero); H1 +2 Top-100 is also block-length-sensitive (block-5 CI narrowly below zero, block-10 crosses zero). For H1 +5, H3 +10, H3 +20 and H5 +20, precision loss remains negative under both block lengths.
- Top-50 adds 20 names/cutoff; Top-100 adds 70. More recall comes with more review load and lower precision. The 31–50 band has better incremental quality than 51–100 on higher targets.
- Decision: keep production Top-30 and protected selector/ranking unchanged. Do not promote Top-50/100. Retain rank 31–50 as a shadow cohort for a later independent validation; prioritize H3 +10 and H5 +20, with H1 +5 secondary. Require a fresh, non-overlapping matured cutoff period and executable cost/liquidity replay before any production consideration.

## Part-71 denominator correction discovered during Part-72
- Reconciliation exposed that the earlier Part-71 capacity CSV counted censored H+1 selected rows as false positives for Top-100 and Top-200. Corrected Part-71 capacity CSV and report; UNKNOWN is excluded from precision denominator, TP and recall unchanged.
- H+1 Top-100 has 9,990 valid labels + 10 UNKNOWN; Top-200 has 19,983 valid labels + 17 UNKNOWN. Corrected H1 +2 Top-100 precision = 63.143% (not 63.08%); H1 +5 Top-100 = 19.209% (not 19.19%). Corresponding Top-200 precision: 60.006% and 16.984%.
- Corrected Part-71 capacity CSV blob `aca78ca3a201fff06e907d766561db29b3c9607c`, SHA-256 `c9d976b7bb9f91e1f8369641e44a839fe3748d0bd92e5e2c88cc3f6cafa95e80`.

## QA and limitations
- PASS: source ZIP hash; 259,326 unique universe keys; 3,000 unique prediction keys; 100 cutoffs; Top-30 parity; exactly 30/50/100 ranked candidates per cutoff.
- PASS: exact Decimal labels; H+1 UNKNOWN excluded from denominators; 2,500 per-cutoff target-band rows; 10 paired comparisons; 10 rank-band summaries.
- PASS: block-5 and block-10 bootstrap reproducibility with fixed seeds; no model/engine/production changes.
- Limitations: overlapping historical walk-forward cutoffs remain dependent; moving-block bootstrap addresses local dependence but does not create a new independent holdout. No costs, slippage, circuit, liquidity or executable entry/exit simulation.

## Provenance
- Source ZIP SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`
- Per-cutoff CSV SHA-256 (locally reproduced; regenerate with the committed script): `a32e136b6ce43b1357ec76053f53eb0026e468c4de2759f4b2caa3529eae1f6e`
- Paired bootstrap JSON SHA-256: `6e02be454d794dd7355f574977e6ac150157db8d75f30513818379993d8269ef`
- Paired bootstrap summary CSV SHA-256: `bacaa154111aa5eebc15049e9dc3a071fe6990dff3c93dd49f81df75b3138828`
- Rank-band CSV SHA-256: `e2cda2aa23c66ac6e887053515becee6ad0db81b769f7ea5b1b341bdc13f4666`
- Rank-band JSON SHA-256: `c43432a6f64a325700eb5397200d1567bfaf9d0f29b9f307f6b58d37a183adaa`
- Reproducer SHA-256: `f05291af3a97fb8f1339706095f07b4b5f1918ee4860881ebfef4bb082442c0f`

Decision: `PART72_RUN553_PAIRED_CUTOFF_BOOTSTRAP_PASS__RECALL_GAIN_CONFIRMED_PRECISION_TRADEOFF_CONFIRMED__RANK31_50_SHADOW_PRIORITY__TOP30_PRODUCTION_UNCHANGED`.
