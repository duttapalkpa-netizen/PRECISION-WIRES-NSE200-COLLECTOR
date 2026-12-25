# PRECISION-WIRES Research Verification 106 — Part-70
Date: 18-Dec-2026 (Asia/Kolkata)  
Scope: Run #553 frozen-artifact factor-value shadow test; research-only.

## Continuity and source reuse
- Re-read Master Continuity Acceptance Ledger through Part-69, Part-69 report, and searched Library for prior artifacts.
- Reused Run #553 `50098090645`, artifact `17138800063`; ZIP SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- Reused 259,326 universe rows / 100 cutoffs, 3,000 selected rows, and the existing 510,916-row / 200-session processed panel. No NSE collection, 200-session rebuild, Engine A–E or CORE-672 rerun.
- Part-69 CSV isolated correction: `T20_H5.selected_rows` fixed from erroneous 259326 to 3000; read-back blob `3f489406cbcf51129ca82db61c9c5eb86ea09b5a`. Metrics unchanged.

## Feature reconstruction and QA
- Joined all 259,326 universe keys to the same-date processed panel; no unmatched price-volume/RVOL rows and no duplicate keys.
- Recomputed causal RET5, RVOL20, delivery gap, RS5, RS20 and distance to 20-session high using existing formulas and only data through each cutoff.
- Selected-prediction parity: RVOL20, RS5, RS20, RET5 and DIST_HIGH20 each match the original 3,000/3,000 selected rows within 1e-7.
- Coverage: RVOL20 100%; delivery gap 259,324/259,326 (2 UNKNOWN); RS5 100%; RS20 258,994/259,326 (332 UNKNOWN). No missing values were fabricated.

## Chronological held-out comparison
- 70 earlier cutoffs reserved as pre-test history; final 30 cutoffs held out: 30-Oct-2026 to 10-Dec-2026.
- Frozen-score diagnostic only: no model fit, no threshold tuning, no optimized weights. Each feature group was percentile-ranked within each cutoff; baseline blends use fixed 50:50 weights.
- For every strategy, Top-30 was selected from the full cutoff universe BEFORE labels were checked. Missing labels stayed UNKNOWN. Each strategy selected 900 rows across the 30 held-out cutoffs.
- Outcomes are cumulative future HIGH touch, not close-to-close or executable trade returns.

## Main result
The existing WINNER_PROBABILITY_PCTL baseline remains stronger than most standalone or blended feature alternatives. Baseline+volume yielded only marginal gains for H3 +15% (+1 TP) and H3 +20% (+2 TP); paired cutoff bootstrap 95% precision-delta intervals include zero:
- H3 +15%: -1.67 to +2.11 percentage points.
- H3 +20%: -1.22 to +1.67 percentage points.
Relative-strength blends generally reduced H3/H5 performance. Delivery blends underperformed across most cells; several paired intervals were wholly negative. Price-only and broad equal-weight combined scores were also weaker.

| Outcome | Baseline TP | Baseline+volume TP | Baseline+relative strength TP | Baseline+delivery TP |
|---|---:|---:|---:|---:|
| H1 +20% | 4 | 4 | 5 | 1 |
| H3 +15% | 88 | 89 | 50 | 41 |
| H3 +20% | 34 | 36 | 11 | 20 |
| H5 +20% | 62 | 48 | 19 | 63 |

## Decision
- Source identity, key uniqueness, feature join, selected-feature parity, chronological split, full-universe Top-30 denominator parity, TP/FP/FN reconciliation and reproducer: PASS.
- Incremental predictive edge from adding price-volume/RVOL/delivery/relative-strength factors: NOT ESTABLISHED. Volume's small H3 gains are inconclusive; delivery and relative strength often damage baseline ranking.
- No basis to change Production Selector, RANKING_SCORE, +1 PRESSURE_FADE or Engines A–E. No production integration.
- No paid source, external contact, synthetic row, fabricated timestamp, new market-data collection or workflow dispatch.

## Provenance
- ZIP SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`
- Universe CSV SHA-256: `4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af`
- Predictions CSV SHA-256: `5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227`
- Processed panel SHA-256: `bfe1c0ae7d89c977d3ec32f85af83379ff85394473f2ce5b1ce99e94acfd32dd`
- Source code commit/blob: `bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd` / `d085f7a2d35a88b4c4eaba65144a429a06961b09`
- Reproducer SHA-256: `8662fdcd49a3b72779e39dbee4f958158b9752a87a25539b733decf5fbe13b7d`
- GitHub summary CSV (`15 outcomes × baseline/volume/relative-strength/delivery blends`) SHA-256: `d0b8b6c3d51b7d85b1eb80bcf62371c954298c40cacc87540db160121d2ee5dd`
- GitHub paired-cutoff bootstrap key-cell CSV SHA-256: `422ecca63279ac1a3174cc01fd4b4ae9a0fb78b74277279ce3da858da0832a1d`
- Full 165-cell metrics and 45-cell bootstrap tables were independently generated and reproduced locally; GitHub stores the complete decision report plus compact all-target summary and key bootstrap cells.

Decision: `PART70_RUN553_FROZEN_FEATURE_JOIN_AND_SELECTED_PARITY_PASS__70_30_CHRONOLOGICAL_HOLDOUT_PASS__TOP30_DENOMINATOR_PARITY_PASS__NO_ROBUST_INCREMENTAL_EDGE__NO_ENGINE_OR_PRODUCTION_CHANGE`.
