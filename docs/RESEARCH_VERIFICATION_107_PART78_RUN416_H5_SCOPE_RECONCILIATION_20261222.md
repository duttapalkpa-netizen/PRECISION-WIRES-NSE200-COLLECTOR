# PRECISION-WIRES V11.3 — Research Verification 107, Part-78
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — resolve Run #416 H+5 metric discrepancy scope and reset V11.4 blockers
Decision: PART78_RUN416_H5_613_VS_616_RESOLVED_BY_ROUND_TRIP_FLOAT_PARSING__LABEL_AND_ADMISSION_GATES_REMAIN_BLOCKED

## 1. Mandatory continuity preflight
- Re-read Master Continuity Ledger through Part-77; pre-Part-78 blob SHA: 247ff2f98ef6410a9802e77f8679a05e7651c1c4.
- Reused Part-77 report/QA, Part-11 Run #416 H+5 forensic reconciliation, Part-10 forward-label specification independent review, Run #416 nightly forensic report, 22-Nov daily report and Library recovered-work verification index.
- Reused existing PASS evidence; no Engine A–E / CORE-672 rebuild, no 198-session rehash, no NSE endpoint retry, no new data collection or workflow dispatch.

## 2. High-impact finding — correct scope of H+5 613 vs 616
- The specific Run #416 discrepancy is already resolved by Part-11 (20-Dec-2026): default pandas float parsing counts 616 rows >=20, while round-trip float parsing preserves three exact CSV values of 19.999999999999996 as strictly below 20.
- The three rows are REPRO (2026-09-25), AVANCE (2026-10-29), and ANNAPURNA (2026-10-29).
- Correct Run #416 H+5 count is 613/3,000, matching JSON precision 0.20433333333333334. All 12 metrics in that original artifact were reported reconciled to JSON within <1e-14 using round-trip parsing.
- Therefore Part-77's broad statement that the 613-vs-616 mismatch remained unresolved was stale/overgeneralized for Run #416. Corrected status: Run #416 mismatch RESOLVED; do not reopen or repeat that audit.
- Scope guard: later runs have separate discrepancies (e.g. Run #421's 629-vs-632, documented independently). Run #416's resolution does not resolve other run artifacts. Any other run requires its own exact artifact and parser/count provenance.

## 3. What this does NOT resolve
- Run #416 label construction still uses per-symbol shift(-1) + trailing rolling(h,min_periods=1), not exact exchange-wide T+1..T+h fully matured session joins. Missing symbol sessions can compress horizons; partial windows can produce numeric labels.
- Its training/ranking path consumes the defective labels; Run #416 post-hoc corrected-label diagnostics do not validate end-to-end selector performance.
- Historical PIT membership/ISIN continuity, source-vintage provenance, and the canonical 188/200 session-spine issue remain open.
- The separate Jan-2026 Week-2 frozen 30-session official raw dataset remains 0/30 in the cited Part-11 evidence.
- The two canonical 200-session raw members (2026-02-01 and 2026-11-08) remain UNKNOWN_RAW_BYTES_NOT_RETRIEVED; consolidated integrity remains 198/200, 2 UNKNOWN, 0 accepted mismatches.
- V11.4 performance admission remains BLOCKED / NOT_ADMISSIBLE. Historical diagnostic values are not accepted predictive performance, prospective accuracy or tradable returns.
- H+3 DATA_CONTAMINATED has 24 matured observations, below the minimum 50; remains UNKNOWN.

## 4. V11.4 v2 specification boundary
- Existing V2 specification independent document review is PASS (12/12 coverage items), but implementation is NOT_AUTHORIZED under its explicit approval boundary.
- This Part performs an evidence reconciliation only. No implementation, code change, tests, workflow dispatch, backtest, selector/ranking/threshold change, or production integration.
- The next authorized work is to preserve this distinction and prepare the isolated correctness acceptance checklist. Implementation requires explicit approval and must remain research-only/shadow-only.

## 5. Acceptance gates and next sequence
1. Keep Run #416 H+5 parser discrepancy marked RESOLVED at 613, using round-trip parsing; do not treat 616 as true hits.
2. Reproduce and repair the label semantics only after explicit authorization: use an exchange-wide observed-session spine and exact T+1..T+h joins; require all h future sessions and stable point-in-time identity; partial horizons stay UNKNOWN.
3. Independently validate source DATE1, PIT universe/MII membership, ISIN continuity and source vintage.
4. Reconcile every artifact's counts from one canonical row ledger; use exact decimal/round-trip numeric parsing and assert JSON/CSV/summary/manifest integer parity.
5. Require >=50 clean fully matured observations per State/horizon; DATA_CONTAMINATED remains quarantined until its own gate passes.
6. Only then run frozen leakage-safe walk-forward validation; report +2/+5/+10/+15/+20 by horizon, precision, recall, F1, target-hit/capture, FP/FN, sample size and cutoff-cluster uncertainty.
7. Keep V11.3 cost-aware replay UNKNOWN/NOT_AUTHORIZED until assumptions are user-approved and ledger reconciled.

## 6. Invariants
No synthetic rows, fabricated timestamps, guessed mapping, forward-fill, date relabelling, paid API, external contact or spend. ₹0. No Engine A–E / CORE-672 rebuild. No production selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2, weights, thresholds or workflow changes. UNKNOWN is neither PASS nor FAIL.

## 7. References
- Part-77: docs/RESEARCH_VERIFICATION_107_PART77_RAW_BYTES_AND_V114_ADMISSIBILITY_20261222.md
- Part-11: docs/RESEARCH_VERIFICATION_107_PART11_RUN416_H5_FLOAT_PARSER_RECONCILIATION_20261220.md
- V2 document review: docs/V11_4_FORWARD_LABEL_V2_SPECIFICATION_INDEPENDENT_REVIEW_CONTINUATION90_20261120.md
- Run #416 source forensic review: docs/NIGHTLY_ROTATION_BACKTEST_RESEARCH_REVIEW_20261120.md
