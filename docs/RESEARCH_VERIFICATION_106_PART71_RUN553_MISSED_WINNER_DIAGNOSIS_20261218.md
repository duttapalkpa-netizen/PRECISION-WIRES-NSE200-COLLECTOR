# PRECISION-WIRES Research Verification 106 — Part-71
Date: 18-Dec-2026 (Asia/Kolkata)  
Scope: Run #553 missed-winner anti-miss diagnosis; exact Decimal labels; shadow-only.

## Continuity and reuse
- Re-read Master Continuity Ledger through Part-70, Part-70 report/reproducer, and searched Library for previous missed-winner work.
- Reused Run #553 `50098090645`, artifact `17138800063`; ZIP SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- Reused 259,326 universe rows, 3,000 Top-30 prediction rows, 100 cutoffs, 9,676 missed-winner rows, and existing 200-session panel. No market-data acquisition, panel rebuild, Engine A–E/CORE-672 rerun, workflow dispatch, or production change.
- Re-read historical Part-70 factor-ablation results: dropping any major ranking component reduced H3 +10/H5 +20 precision and recall; no component removal authorized.

## Exact label and selection QA
- Reconstructed 15 outcomes (+2/+5/+10/+15/+20 across H+1/H+3/H+5) with `Decimal(raw CSV token) >= Decimal(target)`, not float comparisons.
- Important precision trap found: pandas float parsing rounds 104 raw H+5 values of `19.999999999999996` to 20.0, incorrectly counting them as +20% winners. Exact Decimal restores the Part-69 canonical H+5 +20 count of 2,083 (not 2,187). Similar threshold rounding exists for H+1/H+3 +20. This validates the exact-Decimal gate.
- 259,326 unique universe keys; 3,000 unique selected keys; 100 cutoffs; exactly 30 selected rows/cutoff. Missed-winner lab: 9,676 unique keys; every missed-lab key matches the full-universe key. H+1 valid labels 259,174; 152 censored UNKNOWN preserved. H+3/H+5 valid labels 259,326.
- Every missed winner has final RANKING_SCORE rank >30 or missing rank; none belongs to the recorded Top-30 set. Missing ranking scores remain rank UNKNOWN.

## Full-universe Top-30 missed-winner results (exact Decimal)
| Outcome | Winners | Top-30 hits | Missed | Recall |
|---|---:|---:|---:|---:|
| H1 +2% | 104,700 | 1,943 | 102,757 | 1.86% |
| H1 +5% | 23,307 | 693 | 22,614 | 2.97% |
| H3 +10% | 10,209 | 1,265 | 8,944 | 12.39% |
| H3 +15% | 3,034 | 540 | 2,494 | 17.80% |
| H3 +20% | 594 | 246 | 348 | 41.41% |
| H5 +10% | 22,191 | 1,928 | 20,263 | 8.69% |
| H5 +15% | 6,866 | 1,038 | 5,828 | 15.12% |
| H5 +20% | 2,083 | 563 | 1,520 | 27.03% |

## Missed-winner lab diagnosis (9,676 rows; +10% H3 and/or +20% H5)
- `RANKED_OUT`: 6,700 (69.2%); `LOW_WINNER_PROBABILITY`: 2,959 (30.6%); `CONTAMINATED`: 17 (0.2%).
- These labels follow source-code rules: abnormal-return flag => CONTAMINATED; otherwise WINNER_PROBABILITY_PCTL <70 => LOW_WINNER_PROBABILITY; else RANKED_OUT. They are operational tags, not causal explanations.
- Target groups: 8,156 +10 H3 only; 788 both +10 H3 and +20 H5; 732 +20 H5 only.
- State mix: HIDDEN_WINNER_RECOVERY 4,438; NON_STRONG 1,604; FALSE_STRENGTH 1,257; ALREADY_EXPANDED 1,088; remaining states smaller.
- Driver-gap tags: RELATIVE_STRENGTH;PROGRESSION 4,690; RELATIVE_STRENGTH 731; PROGRESSION 690; UNKNOWN/missing 3,565. These are diagnostic tags only, not causal attribution. This also aligns with Part-70: adding RS as a broad blend did not establish incremental edge.
- User's earlier missed-mover audit symbols SAKSOFT, CARRARO, APCOTEXIND, INTELLECT, VASCONEQ and KPITTECH reappear in this historical missed-winner lab at different cutoffs; TATAELXSI was not observed in this lab. This is a cross-check, not proof of same-day/event identity.
- Closest miss examples at rank 31 include BLUECOAST, SMCGLOBAL, LATENTVIEW, CCCL and ONEPOINT for +10 H3; MANAKSTEEL and GANGAFORGE for +20 H5. They are retrospective examples, not current trade recommendations.

## Rank-31-to-100 shadow capacity curve
- H3 +10: Top-30 recall 12.39% / precision 42.17%; Top-50 16.93% / 34.56%; Top-100 25.30% / 25.83%.
- H3 +20: Top-30 41.41% / 8.20%; Top-50 51.68% / 6.14%; Top-100 62.29% / 3.70%.
- H5 +20: Top-30 27.03% / 18.77%; Top-50 38.45% / 16.02%; Top-100 56.70% / 11.81%.
- H1 +5: Top-30 2.97% / 23.10%; Top-50 4.57% / 21.28%; Top-100 8.23% / 19.21%.
- This is a retrospective capacity trade-off, not a validated recommendation to increase production shortlist size. Wider lists improve recall while reducing precision and create materially more review burden.

## Part-71 post-audit correction (19-Dec-2026)
- Rechecked H+1 Top-100/Top-200 capacity denominators against raw labels. Censored H+1 rows had been counted as non-winners in the earlier capacity CSV. UNKNOWN must not be FAIL.
- Corrected valid selected denominators: Top-100 = 9,990 (10 UNKNOWN); Top-200 = 19,983 (17 UNKNOWN). H+1 Top-100 precision is +2: 63.143%, +5: 19.209%; Top-200 precision is +2: 60.006%, +5: 16.984%. TP counts and recall unchanged.
- Corrected capacity CSV blob: `aca78ca3a201fff06e907d766561db29b3c9607c`; SHA-256 `c9d976b7bb9f91e1f8369641e44a839fe3748d0bd92e5e2c88cc3f6cafa95e80`.

## Decision
- Source hash, key uniqueness, exact Decimal labels, Top-30 join, cutoff count, missed-lab key join, rank attribution and TP/FP/FN reconciliation: PASS.
- Main failure mode is coverage/recall under a fixed Top-30 capacity: large numbers of +2/+5 H1 and +10/+20 H3/H5 movers rank below the Top-30. A smaller subset sits at ranks 31–100; most are much farther down.
- The 9,676-row miss reason tags and driver gaps are descriptive, not causal. No evidence supports changing the protected ranking/production logic from this audit alone.
- No new Engine, no Production Selector/RANKING_SCORE/+1 PRESSURE_FADE change, no synthetic rows, no guessed mapping, no paid source or external contact.

## Provenance
- ZIP SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`
- Missed-winner CSV SHA-256: `0f5d9037960529ca270a3f8a404b3e1ab21218ca7f0b13cd77ccad4f9056e254`
- Universe CSV SHA-256: `4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af`
- Predictions CSV SHA-256: `5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227`
- Feature ablation CSV SHA-256: `bdf8c2a3d1ce6a1a1fdc36103e6a9860ca719436f0105493dde837261145762c`
- Processed panel SHA-256: `bfe1c0ae7d89c977d3ec32f85af83379ff85394473f2ce5b1ce99e94acfd32dd`
- Source code commit/blob: `d3085302f60d018840cfacea59b2d46c2a35fb6a` / `d085f7a2d35a88b4c4eaba65144a429a06961b09`
- Metrics CSV SHA-256: `6b58e37006f26633394172e05949357892ced64021d77b75111ac7980300217a`
- Rank-bucket CSV SHA-256: `e6098cfc717c3492c830ae806be1719e6433a397567624682c0bc85fa897f792`
- Miss-reason CSV SHA-256: `b940800b074bdf05d4dd17d567e9d42b9d553aa89d46f75d8ce36b5db0982131`
- Capacity curve CSV SHA-256: `64b7224e95cf849e28014c2c2fec0779cf7b51a7a4bc68fdb780f2af230922f8`

Decision: `PART71_RUN553_MISSED_WINNER_9676_AUDIT_PASS__EXACT_DECIMAL_15_CELL_GRID_PASS__TOP30_RECALL_GAP_CONFIRMED__RANK31_100_SHADOW_CURVE_ONLY__NO_PRODUCTION_CHANGE`.
