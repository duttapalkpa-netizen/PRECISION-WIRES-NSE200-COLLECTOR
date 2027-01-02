# PRECISION-WIRES V11.3 — PART-111/82
Date: 2027-01-02 (Asia/Kolkata) | Cost: ₹0
Workstream: strict signal-family eligibility, false-positive and missed-winner audit.

## Preflight
- Main ledger blob SHA-1: 92a3862099ed25c23267b5158388dfd802251fec; latest recorded part remains 111/64. PART-111/65–81 not reconciled into main.
- G0 permission blob SHA-1: ef9df10bd657a27adca5735e6e30a6572a2a5881; decision BLOCKED; approval provenance UNVERIFIED.
- Only retained Run #553 and corrected label-v2 were used. No new NSE retrieval, workflow dispatch, or production edit.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2, and GCR unchanged.

## Integrity and method
- Run #553 ZIP: 63,733,200 bytes; SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd; ZIP integrity PASS.
- Corrected label-v2: 78,020,419 bytes; SHA-256 9e9076dc2a41cc7d54b93bd423b5fe4ba24e8755deef4ad37b02c4f2efdc5365.
- Panel 510,916 rows; universe 259,326; labels 259,326; exact unique key join PASS.
- Seven signal families tested. Candidate selection restricted to family members; no outsider fallback. Cutoffs with fewer than 30 eligible members excluded from matched-budget family comparisons.
- First 70 cutoff dates used for family selection; last 30 used as frozen holdout. Corrected labels used for evaluation only.

## Eligibility
| Family | Cutoffs with >=30 eligible |
|---|---:|
| RVOL_SIGNAL | 100/100 |
| PRICE_STRUCTURE | 100/100 |
| BREAKOUT_20D | 90/100 |
| VOLUME_PLUS_STRUCTURE | 100/100 |
| PREBREAKOUT | 96/100 |
| TRIPLE_CONFIRMATION | 70/100 |
| EARLY_ACCUMULATION_PROXY | 100/100 |

## Frozen holdout
- Primary +2%/+5% cells positive: 6/18 (33.33%).
- Median precision change across primary cells: -0.312 percentage points.
- Therefore robust +2%/+5% holdout improvement was not established.
- Mixed breadth +5% BREAKOUT_20D: H+1 -9.167 pp; H+3 -12.227 pp. A breakout alone did not establish reliable continuation.
- This is historical diagnostic evidence only, not prospective or live detection.

## Acceptance
- Source integrity, exact joins, as-of-cutoff feature controls, strict family membership: PASS_DIAGNOSTIC.
- Robust +2%–5% improvement: HOLD.
- G0: BLOCKED; PIT identity: NOT PROVEN; prospective detection: NOT PROVEN.
- Production unchanged.
