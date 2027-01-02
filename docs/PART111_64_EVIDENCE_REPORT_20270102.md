# PART-111/64 — Forward outcome-label formula forensic reconciliation
Date: 2027-01-02

## Preflight and boundaries
- Live Main Continuity Ledger blob: `3695a21f9115cb17604c5fe838e102684bff0674`; latest recorded completion PART-111/63.
- Live G0 blob: `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision BLOCKED, approval provenance UNVERIFIED, all issuer/entity/dataset/purpose/retrieval/workflow scopes empty.
- Library PART-111/63 report, QA, script, CSV and manifest present. No prior PASS repeated.
- Run #553 retained archive only; no new collection, endpoint probe, workflow dispatch, backtest/replay, production edit or spend.

## New forensic result
Inspected the exact archived source implementation at commit `e6bf4b709c531d3dc1115b83b24c2206332ef190`, file `pipeline/walk_forward_backtest.py`, blob `d085f7a2d35a88b4c4eaba65144a429a06961b09`. Its `future_outcomes()` computes each label using `x.shift(-1).rolling(h, min_periods=1).max()` within SYMBOL groups. This is a trailing rolling maximum applied after shifting, not the required forward window T+1 through T+h. For h=3 and h=5 it incorporates prior observations and fails to represent the intended next-3/next-5 session outcome. `min_periods=1` also permits partial windows. The exact defect had been described in the historical nightly review, but this PART independently reproduced its impact on the retained Run #553 full universe.

## Quantified comparison
Rebuilt source labels from the archived daily panel and compared stored labels against a strict global-market-calendar forward window T+1..T+h. Every symbol must have all h future session rows; no forward-fill or imputation. Panel rows 510,916; universe rows 259,326; 200 global sessions; duplicate (SYMBOL, DATE)=0; duplicate (CUT_OFF, SYMBOL)=0.

| Horizon | Target | Matched n | Stored hits | Correct forward hits | Threshold disagreements |
|---|---:|---:|---:|---:|---:|
| H+1 | 2% | 258,728 | 104,550 | 104,550 | 0 |
| H+1 | 5% | 258,728 | 23,237 | 23,237 | 0 |
| H+1 | 10% | 258,728 | 4,120 | 4,120 | 0 |
| H+1 | 20% | 258,728 | 150 | 47 | 103 |
| H+3 | 2% | 257,657 | 181,733 | 154,190 | 71,429 |
| H+3 | 3% | 257,657 | 128,707 | 111,038 | 74,869 |
| H+3 | 5% | 257,657 | 58,912 | 59,251 | 54,719 |
| H+3 | 10% | 257,657 | 10,024 | 16,765 | 17,111 |
| H+3 | 20% | 257,657 | 666 | 2,382 | 2,782 |
| H+3 | 50% | 257,657 | 74 | 58 | 132 |
| H+5 | 2% | 256,731 | 206,411 | 173,618 | 73,663 |
| H+5 | 3% | 256,731 | 164,181 | 134,761 | 89,810 |
| H+5 | 5% | 256,731 | 93,441 | 81,761 | 83,266 |
| H+5 | 10% | 256,731 | 21,670 | 28,179 | 35,457 |
| H+5 | 20% | 256,731 | 2,115 | 5,201 | 6,854 |
| H+5 | 50% | 256,731 | 250 | 195 | 437 |

Note: H+1 20% stored-vs-corrected boundary disagreement needs exact-decimal boundary follow-up; the table is a numeric diagnostic, not a final label acceptance. H+3/H+5 disagreement is large and consistent with the source formula defect. Corrected forward-window outcomes are research-only derived labels; do not treat frozen model probabilities/ranking as retrained or validated against them.

## Acceptance and impact
- Exact source-code defect identified: PASS.
- Independent full-universe impact reproduction: PASS as an offline diagnostic.
- Trusted outcome-label reconciliation: HOLD pending exact Decimal boundary treatment, complete-session coverage audit and independent review.
- Existing V11.4 probability calibration, selector precision/recall and all predictive claims remain NOT ACCEPTED because training labels/ranking are contaminated; no accuracy lift claimed.
- No new live scanner or actionable live stock list is justified by this offline artifact.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged. G0 BLOCKED. Cost ₹0.

## Artifacts
- `PART111_64_LABEL_RECONCILIATION.csv`
- `PART111_64_QA.json`
- `part111_64_analysis.py`
- `PART111_64_HASH_MANIFEST.txt`