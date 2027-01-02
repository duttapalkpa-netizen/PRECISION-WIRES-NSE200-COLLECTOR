# PRECISION-WIRES V11.3 — PART-111/69
Date: 2027-01-02 | ₹0 | Offline retained-archive diagnostic only

## Preflight
- Main Continuity Ledger on `main` latest entry remains PART-111/64; blob `92a3862099ed25c23267b5158388dfd802251fec`. PART-111/65–68 exist in Library/QA branches but are not merged into the main ledger.
- G0 blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`: BLOCKED; approval provenance UNVERIFIED; dataset/purpose/retrieval/workflow scopes empty.
- Used existing Run #553 retained archive and PART-111/67/68 artifacts only. No NSE collection, endpoint probe, workflow dispatch, model fit, formal backtest/replay, live scan, production edit or spend.

## New measured result: identity-stratified VPB audit
- 259,326 unique cutoff-symbol rows: 223,926 MATCH_UNIQUE (86.35%) and 35,400 MISSING_ISIN (13.65%). Missing means one or both static sources lacks ISIN; it is not evidence of symbol/ISIN conflict.
- The two source symbol tables have 3,030 coverage symbols and 2,656 master symbols, no duplicate symbols. Cross-file bridge: BOTH_MATCH=2597, BOTH_MISSING=433, MASTER_ONLY=59.
- Static cross-file identity is not PIT continuity. Effective-dated historical ISIN continuity remains NOT PROVEN. No missing mapping was guessed or imputed.

## +5% H+5 identity-stratified results
|VPB signal|MATCH precision|MATCH recall|MISSING precision|MISSING recall|MATCH n|MISSING n|
|---|---:|---:|---:|---:|---:|---:|
|VOLUME_PLUS_STRUCTURE|41.95%|5.55%|10.44%|5.64%|212,606|33,622|
|PREBREAKOUT|36.34%|2.02%|7.17%|3.44%|212,606|33,622|
|TRIPLE_CONFIRMATION|44.08%|1.89%|13.54%|1.53%|212,606|33,622|
|EARLY_ACCUMULATION_PROXY|40.92%|3.65%|9.62%|4.11%|212,606|33,622|

## +2% H+1 identity-stratified results
|VPB signal|MATCH precision|MISSING precision|MATCH recall|MISSING recall|
|---|---:|---:|---:|---:|
|VOLUME_PLUS_STRUCTURE|52.58%|21.15%|5.74%|6.49%|
|PREBREAKOUT|43.22%|17.02%|1.94%|4.63%|
|TRIPLE_CONFIRMATION|54.86%|23.71%|2.00%|1.53%|
|EARLY_ACCUMULATION_PROXY|51.45%|20.47%|3.74%|4.96%|

## Latest historical relaxed Radar snapshot
- Cutoff: 2026-12-10. Candidate rows: 203. MATCH_UNIQUE: 158; MISSING_ISIN: 45.
- The candidate CSV contains separate flags/stages that can overlap. Counts of stage memberships must not be added and described as unique symbols.

## Interpretation
- The missing-ISIN cohort has materially different outcome prevalence and VPB precision from the matched cohort. For example, +5% H+5 Triple Confirmation precision is 44.08% for MATCH_UNIQUE versus 13.54% for MISSING_ISIN. This demonstrates identity completeness is a material cohort-composition issue, not a license to drop the rows.
- Metrics remain retrospective associations on corrected forward labels; no prospective accuracy, early-warning lead time, executable P&L or 2%–50% live capability is proven.
- Missing-ISIN rows must remain explicitly UNKNOWN/HOLD until source-backed historical identity is available.

## Acceptance
- Static symbol/ISIN bridge recount: PASS_DIAGNOSTIC.
- Identity-stratified VPB precision/recall: PASS_DIAGNOSTIC; cohort differences quantified.
- Historical PIT continuity: NOT PROVEN / HOLD.
- Predictive lift and live Radar: NOT ESTABLISHED.
- G0 BLOCKED; Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2 and separate GCR unchanged; ₹0.

Decision: `PART111_69_ISIN_STRATIFIED_VPB_AUDIT_PASS_DIAGNOSTIC__MISSING_IDENTITY_COHORT_MATERIALLY_DIFFERENT__PIT_NOT_PROVEN_HOLD__G0_BLOCKED__PRODUCTION_UNCHANGED__INR0`