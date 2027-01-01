# PRECISION-WIRES V11.3 — PART-111/50
Date: 2027-01-01 (Asia/Kolkata)
Priority: 100/100 (impact priority estimate; not measured)
Scope: offline rank-depth / broad false-negative distribution diagnostic on retained Run #553 artifact; no collection, workflow, backtest, replay, production edit or refit. Cost ₹0.

## Preflight and permission boundary
- Main Continuity Ledger was freshly fetched from `main`; PART-111/49 is present.
- Live G0 permission register blob `ef9df10bd657a27adca5735e6e30a6572a2a5881` remains `BLOCKED`; approval provenance `UNVERIFIED`; issuer, authorized entity, dataset, purpose, retrieval and workflow scopes are empty.
- Run #553 artifact #17138800063 was downloaded read-only from workflow run `50098090645`. ZIP integrity PASS; bytes and SHA-256 are recorded below. No new NSE collection or endpoint probe.
- Existing PASS checks from PART-111/40, /41, /46, /48 and /49 were reused.

## New reproducible output: rank-depth distribution of +2% / +3% / +5% high-touch winners
The universe was ordered within each of 100 cutoffs by `RANKING_SCORE` descending, with blank scores last and `SYMBOL` ascending as deterministic tie-break. The exact Top-30 key set was reconciled to the stored 3,000 predictions. Matured labels were tested from the original decimal text against `FUT1_HIGH_PCT`, `FUT3_HIGH_PCT`, and `FUT5_HIGH_PCT`; no imputation or forward-fill.

| Target / horizon | Top-30 winner capture (recall) | Winners at ranks 31–100 | Ranks 101–300 | Ranks 301–1,000 | Ranks 1,001+ |
|---|---:|---:|---:|---:|---:|
| +2% / H+1 | 1.8558% | 4,365 | 10,937 | 32,860 | 54,595 |
| +2% / H+3 | 1.6047% | 6,789 | 18,858 | 59,919 | 94,401 |
| +2% / H+5 | 1.4268% | 6,935 | 19,579 | 65,034 | 113,917 |
| +3% / H+1 | 2.3989% | 3,045 | 7,137 | 20,100 | 30,380 |
| +3% / H+3 | 2.2099% | 6,390 | 16,637 | 46,200 | 57,642 |
| +3% / H+5 | 1.7776% | 6,800 | 18,822 | 57,274 | 80,168 |
| +5% / H+1 | 2.9734% | 1,226 | 2,765 | 7,649 | 10,974 |
| +5% / H+3 | 4.2353% | 4,829 | 10,151 | 21,694 | 20,374 |
| +5% / H+5 | 2.9726% | 6,130 | 15,377 | 36,071 | 34,372 |

Across the nine cells, Top-30 captures only 1.4268%–4.2353% of universe-positive labels. The score-null 332-row defect is therefore not the only issue: a large share of positive labels remains among score-ranked rows outside the Top-30, especially ranks 301–1,000 and 1,001+. This is consistent with a narrow Top-30 reporting/selection budget being a major diagnostic recall constraint, not proof that a larger selector is desirable.

## Precision–recall budget sensitivity (diagnostic only)
A rank-cutoff sensitivity table is supplied for 30, 100, 300 and 1,000 rows per cutoff. Recall rises as the rank depth expands, while precision falls. This is a descriptive retrospective sensitivity calculation on the retained diagnostic artifact only; it is not a new backtest, trade replay, recommendation to expand the production selector, or an authorized V11.3 performance estimate.

## Independent checks and limits
- Run #553 ZIP: 63,733,200 bytes; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`; ZIP integrity PASS.
- Universe CSV SHA-256: `4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af`.
- Selected predictions CSV SHA-256: `5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227`.
- Universe 259,326 rows / 100 cutoffs; stored selected 3,000 rows. Top-30 recomputation matches stored selected keys 3,000/3,000; no extras or omissions. Score-null rows 332. H+1 unknown labels 152; H+3/H+5 unknown labels 0.
- The 9,676-row Missed Winner Lab contains only `10_H3`, `10_H3+20_H5`, and `20_H5` target groups; it is not treated as a direct +2/+3/+5 root-cause sample. Its 6,700 RANKED_OUT / 2,959 LOW_WINNER_PROBABILITY / 17 CONTAMINATED labels are retained as context only.
- Existing 200-label / 188-unique-session / 12 holiday-duplicate panel defect remains. PIT membership and per-session ISIN continuity are not accepted. High-touch labels are future maximum-high labels, not close-capture or executable returns. V11.3 production metrics NOT ACCEPTED.
- No selector/ranking change, no refit, no before/after test; predictive accuracy improvement NOT PROVEN.

## Artifacts
- `PART111_50_RANK_DEPTH_FN_DISTRIBUTION.csv` SHA-256: `3819c11f9eb871ead2a93794703db0a933f61b9468f9c8057b43c14d3e45bab5`.
- `PART111_50_RANK_CUTOFF_SENSITIVITY.csv` SHA-256: `c766fa7df7d658970e14fc8354ed3f793d55578526fa2af9739dde8ebadcf921`.
- `PART111_50_QA.json` SHA-256: `caac27c6fb5708b30b642c4a4d3abcd6ace0feb9abd110623bdb4359e140d459`.

## Invariants and decision
Production Selector, `RANKING_SCORE`, `+1 PRESSURE_FADE`, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged. G0 remains BLOCKED; no backtest/replay; spend ₹0.

Decision: `PART111_50_RANK_DEPTH_FN_DISTRIBUTION_REPRODUCED__TOP30_CAPTURE_1_4268_TO_4_2353_PCT__TOP30_MEMBERSHIP_3000_OF_3000__NARROW_RANK_DEPTH_MAJOR_RECALL_CONSTRAINT__NO_SELECTOR_CHANGE__NO_ACCURACY_LIFT_CLAIM__V11_4_ONLY__G0_BLOCKED__INR0`