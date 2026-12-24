# Research Verification 108 — Part-30: Run #553 Metric-Producer Static Audit & Canonical Denominator Contract
Date: 24-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Decision: PART30_ORIGINAL_PRODUCER_DENOMINATOR_DEFECT_STILL_PRESENT__EXACT_ELIGIBLE_COUNTS_RECONCILED__NONPRODUCTION_REMEDIATION_SPECIFIED__NO_PIPELINE_OR_PRODUCTION_CHANGE

## 1. Mandatory continuity preflight
- Re-fetched Master Continuity Ledger before starting; pre-Part-30 ledger blob SHA-1: 8a5cf1605e81b2d1fef87d29d5013a53fbeb8c18.
- Reused Parts 57, 58, 63, 82 and 83 reports, QA and immutable artifact identities. No duplicate ZIP downloads, dataset rebuilds, 200-session rebuilds, or repeated exact-decimal parsing were performed.
- Reused the exact Run #553 workflow-head source identity and artifact identity from prior accepted audits.

## 2. Exact source-level static audit
- File: pipeline/walk_forward_backtest.py
- Blob SHA-1: d085f7a2d35a88b4c4eaba65144a429a06961b09 (same exact source blob previously attributed to Run #553 head bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd).
- Source exports universe_pred and pred separately, then builds the JSON metric loop from pred for selected hits but from all_by_date = df[df[DATE in cutoffs]] for universe positives/base rate.
- This mixes the Top-30 selected cohort with a raw date-only denominator population. It is not a formatting-only defect and remains present in the audited source blob.
- Exact source-level diagnosis is consistent with Part-56/83. This Part did not modify the source.

## 3. Reconciled integer contract (reused evidence; no data reprocessing)
| Population | Rows |
|---|---:|
| Raw date-only cohort | 265,522 |
| Eligible exported universe | 259,326 |
| Excluded before eligible export | 6,196 |
| Conservation | 265,522 = 259,326 + 6,196 |

| Target | Valid rows | Censored UNKNOWN | Eligible positives | Selected | TP | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 |
| +10% H+3 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 |
| +20% H+5 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 |

Integer invariants:
- 259,326 = 259,174 + 152 for H+1; 152 are censored UNKNOWN, not negatives.
- TP + FP = 3,000 for each target.
- TP + FN = eligible positives for each target.
- Exact H+5 TP is 563, not the superseded 568. Part-82 resolves the default pandas parser rounding discrepancy; it does not resolve the denominator population defect.
- Original JSON recall/base-rate calculations use raw date-only positives 24,428 / 10,916 / 2,227 over the 265,522 raw cohort. Those are not the eligible-universe positives 23,307 / 10,209 / 2,083. Original JSON recall/base-rate parity therefore remains FAIL/OPEN.

## 4. Existing research-only utility audit
- research/part57_metric_contract.py blob SHA-1: 79dfffd626f3a6c366a863e3bc2278b1900db0d1. It validates integer identities and serializes CSV/JSON from one canonical table, but accepts aggregate counts as input; it is not wired into pipeline/walk_forward_backtest.py.
- research/part58_run553_artifact_validator.py blob SHA-1: a5eece05649c5c8268ad2de80ce0f65ff2da9706. It independently validates existing CSV/JSON artifact parity and exact Decimal labels, but is an offline validator, not the production metric producer.
- Existing Part-57 focused regression 4/4 PASS is reused, not rerun. It does not establish end-to-end producer integration.
- No fresh raw artifact parsing or market-data computation was performed in Part-30.

## 5. Required isolated remediation contract (not implemented in this Part)
1. Build one canonical eligible-universe metric table from the exact eligible rows and the selected subset; both selected and universe counts must be derived from the same cutoff/eligibility population.
2. Preserve exact decimal token semantics for threshold labels; do not default-parse near-boundary decimals.
3. For each target compute valid rows, censored UNKNOWN rows, eligible positives, TP, FP, FN from one canonical row-level ledger.
4. Assert valid + censored = universe_rows, TP + FP = selected_rows, TP + FN = eligible_positives, and selected keys/labels are an exact subset match of the eligible universe.
5. Serialize CSV, JSON and report tables from the same immutable in-memory metric rows; assert integer equality and Decimal/tolerance parity on round-trip.
6. Retain raw date-only cohort counts as a separately named diagnostic population only; never use them as recall/base-rate denominators for eligible-universe metrics.
7. Keep all changes isolated from Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 and Engines A–E. Do not dispatch workflow or run backtest without all permission/PIT/session/maturity gates.

## 6. Acceptance matrix
- Continuity preflight and PASS reuse: PASS.
- Exact Run #553 producer source identity and denominator expression: CONFIRMED.
- Raw-to-eligible population conservation: PASS (reused).
- Per-target TP/FP/FN conservation: PASS (reused).
- Exact-decimal H+5 count correction: PASS (reused; 563).
- Original JSON recall/base-rate denominator parity: FAIL / OPEN.
- Research-only utility existence: PASS.
- Research-only utility integrated into actual producer: NOT_DONE.
- V11.4 exact exchange-wide session spine/maturity: BLOCKED.
- PIT membership / historical ISIN continuity: BLOCKED.
- NSE data-use permission G0 and V11.3 replay: BLOCKED / NOT_AUTHORIZED.
- Fixed Rolling Backtest and prospective 2%–20% stock-capture validation: BLOCKED / NOT_VALIDATED.

## 7. Actions not performed / invariants
No raw market data downloaded or processed; no artifact ZIP re-downloaded; no NSE email/application/external contact; no endpoint probing/member extranet; no code edit to the source pipeline; no workflow dispatch, simulation/backtest, production modification or spend. ₹0.
No synthetic data, guessed mappings, fabricated timestamps, forward-fill, date substitution, look-ahead or proxy promotion.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged.

Final decision: Part-30 definitively confirms the original Run #553 metric producer still mixes raw date-only and eligible-universe populations. Exact eligible integer counts are reconciled from prior immutable evidence, but the original JSON recall/base-rate parity remains FAIL/OPEN and the research-only utility is not integrated. The source bug is isolated; no unsafe or production change was made.