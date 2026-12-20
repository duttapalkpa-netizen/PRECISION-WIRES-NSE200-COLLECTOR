# PRECISION-WIRES V11.3 — Research Verification 107, Part-8
**Date:** 20-Dec-2026 (Asia/Kolkata) | **Priority:** 100/100
**Topic:** Fixed Rolling Backtest and Continuous Improvement Rule — January 2026 Week-2 (05–09 Jan target cutoffs)

## Decision
`PART8_CONTINUITY_AND_LIBRARY_PREFLIGHT_PASS__JAN2026_WEEK2_RAW_0_OF_30__LABEL_SESSION_SPINE_GAP_HIGH_IMPACT__PIT_AND_VINTAGE_BLOCKED__BACKTEST_NOT_RUN`

## 1. Mandatory continuity preflight / duplicate-work prevention
- Re-read the current GitHub Master Continuity Acceptance Ledger through Part-7; reused Parts-2–7 reports, QA, frozen session manifest and prior static audit. No Engine A–E, CORE-672, 200-session panel, prior raw-file QA or exact join was rebuilt.
- Searched the Library for the January-2026 Week-2 30-session originals, NSE Full Bhavcopy/UDiFF/MII archive bundles, Part-34 identity evidence, Part-93/94 raw recovery, Run #416/553 label evidence and the rolling acceptance contract.
- Reused Library PASS evidence: Part-33 canonical 200-session EQ panel structural QA (502,866 rows, 200 dates, 3,001 symbols, duplicate keys 0; SHA-256 3346bda8a9cd8c937a6ebc94c16419a018fa4615fc1dfdbde411c0d04bfa641d), Part-34 crosswalk manifest and Part-93/94 raw-byte reconciliations. These are not January-2026 Week-2 evidence.
- The 200-session panel begins 01-Feb-2026 and ends 20-Nov-2026. Part-94 confirms 198/200 raw sessions hash/DATE1 verified and two UNKNOWN; this panel cannot supply the 20 Dec-2025/Jan-2026 warm-up/target/forward dates.
- Library search did not surface the required January 2026 Week-2 30 individual official raw-session originals or a dated 2025-12/2026-01 PIT MII series. No files were promoted from unrelated merged/proxy workbooks.

## 2. Frozen evaluation window — unchanged
- Warm-up: 20 exact sessions, 05-Dec-2025 through 02-Jan-2026.
- Target cutoffs: 05-Jan, 06-Jan, 07-Jan, 08-Jan and 09-Jan-2026.
- Forward maturity: 12-Jan through 16-Jan-2026.
- Total required: 30 distinct observed NSE sessions. The exact 30-date list remains in `qa/results/part2_jan2026_week2_session_requirements_manifest_20261219.json`.
- No session dates, cutoffs, targets or horizons were changed in Part-8.

## 3. High-impact findings
### Finding A — January raw-session acquisition gate
- Original raw files acquired/verified for this frozen window: 0/30 (reused Part-2/Part-7 status).
- Per-file official URL/receipt, original filename, bytes, SHA-256, DATE1, schema, row count and duplicate-key QA: NOT VERIFIED / NOT RUN.
- The 198/200 February–November canonical archive result is not a substitute for January raw files.
- Impact: 100/100. Backtest data gate BLOCKED.

### Finding B — V11.4 forward-label session-spine contract gap
- Current `pipeline/walk_forward_backtest.py` blob SHA-1: `d085f7a2d35a88b4c4eaba65144a429a06961b09`.
- Static source inspection confirms `future_outcomes()` builds H+1/H+3/H+5 using per-symbol `shift(-1)` and `rolling(h, min_periods=1).max()`; it does not explicitly join the next h dates from a canonical exchange-wide session spine.
- A missing middle symbol-session can compress the effective horizon; partial windows can produce numeric labels. The future-close field also uses maximum future close rather than a separately specified terminal T+h close in the audited code.
- Classification: 100/100 HIGH-IMPACT contract-to-code gap; static finding, not a new runtime replay. Existing affected V11.4 performance claims remain NOT_ADMISSIBLE.
- V2 specification and independent document review are prior document-level PASS only; they do not validate code, labels, data or metrics.

### Finding C — H+5 serialization parity and metric acceptance
- Existing Run #416 evidence records metrics JSON implying 613 +20% H+5 Top-30 hits while row-level CSV has 616; discrepancy remains unresolved.
- The immutable Run #416/Run #553 artifacts were not present in the current inspected Library search results as a complete row-level reconciliation package. Exact discrepancy reproduction was therefore NOT RUN in Part-8.
- Part-57 metric utility regression 4/4 PASS is reused as a bounded prior test only; it does not close the source-artifact parity gap.
- Required future rule: all CSV/JSON/table metrics must derive from one canonical row-level prediction ledger; exact integer conservation and Decimal parity must be asserted.

### Finding D — PIT identity and source vintage
- Part-34 crosswalk manifest confirms 3,001 rows and 43-symbol exception evidence; it explicitly does not establish dated active membership or historical symbol-to-ISIN continuity.
- Part-35 accepted old-symbol-to-new-symbol historical continuity: 0/43. Candidate mappings remain candidates; no ISIN promotions.
- A 20-Nov-2026 anchor MII snapshot cannot establish daily active/eligible membership for January 2026 cutoffs. Historical MII/ISIN continuity and source publication/availability vintage remain UNKNOWN/BLOCKED.
- MII identity reconciliation must use TckrSymb + SctySrs + ISIN; preserve PrtdToTrad, market-specific status/eligibility and DelFlg as distinct raw fields. Do not infer DelFlg semantics.

## 4. Part-8 acceptance matrix
| Gate | Status |
|---|---|
| Continuity preflight / prior PASS reuse | PASS |
| Library search for required Jan Week-2 raw originals | NOT FOUND IN SEARCHED SCOPE |
| Frozen 30-session scope | PASS (requirements frozen) |
| Jan Week-2 raw files | 0/30 — BLOCKED |
| SHA-256 / DATE1 / schema / duplicate QA | NOT RUN |
| Dated PIT MII / ISIN continuity | UNKNOWN / BLOCKED |
| Source-vintage / cutoff availability | UNKNOWN / BLOCKED |
| V11.4 session-spine code compliance | NOT PASS — HIGH-IMPACT |
| H+5 613-vs-616 exact artifact reproduction | NOT RUN — OPEN |
| Matured H+1/H+3/H+5 labels | NOT RUN |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| V11.3 cost-aware replay | NOT AUTHORIZED / NOT RUN |
| Production integration | NOT AUTHORIZED |

## 5. Fixed Rolling Backtest and Continuous Improvement Rule — retained
1. Run year-by-year in descending order: 2026, then 2025, 2024 and earlier; publish each year's complete scorecard before advancing.
2. For each fixed weekly window, freeze 20 verified prior sessions, target cutoffs and sufficient forward sessions before acquisition.
3. Admit only original source files with official receipt, retrieval/publication-vintage evidence, byte count, SHA-256, embedded DATE1, schema and duplicate-key QA.
4. Require date-aligned PIT universe and stable identity; do not use symbol-only mapping or a single later anchor master as historical membership.
5. Join exactly T+1…T+h exchange sessions; no per-symbol row-shift compression, partial maturity, forward-fill or future data leakage.
6. Separate RAW_DATE_ONLY and ELIGIBLE_UNIVERSE populations; preserve reason-coded exclusions. Only MATURED_VALID rows enter metric denominators.
7. Report 2%, 5%, 10%, 15% and 20% target-wise gross target-touch by H+1/H+3/H+5 where defined; separately report precision/hit rate, recall where definable, FP/FN, sample size, cutoff-cluster confidence intervals and limitations.
8. Gross target-touch is not cost-adjusted profitability. V11.3 cost-aware replay remains blocked until the user approves complete entry/exit/stop/circuit/sizing/overlap assumptions and a reconciled execution ledger.
9. Compare only like-for-like samples/protocols. No evaluation-set tuning. Validate any research-only correction on untouched later cutoffs and regression/parity checks before any separate approval.

## 6. Part-8 bounded action and authorization boundary
- Completed: continuity preflight, Library search/read, frozen-window reconciliation, reuse of prior PASS evidence, and source-code/contract static audit.
- Not completed: raw acquisition, exact H+5 artifact reproduction, V2 code implementation, workflow dispatch, backtest, cost-aware replay or production change.
- The prior Part-81 and V2 records require separate explicit authorization before implementing a research-only V2 correction. Part-8 does not infer that authorization from the request to continue the research.
- Next 100/100 action: recover the exact 30 official raw originals and date-aligned PIT MII/identity evidence; independently reproduce the H+5 mismatch from immutable Run #416/#553 artifacts. Only after explicit authorization may a separately versioned research-only V2 implementation/pilot proceed. Backtest remains prohibited until all raw, PIT, source-vintage, session-spine and maturity gates PASS.

## 7. Invariants
₹0; official/free sources only; no paid APIs, external contact, synthetic rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling, proxy substitution or undocumented endpoints. UNKNOWN is neither PASS nor FAIL. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. No workflow dispatch, merge or production integration.

## Evidence pointers
- Part-2 report: `docs/RESEARCH_VERIFICATION_107_PART2_JAN2026_WEEK2_FIXED_ROLLING_BACKTEST_GATE_20261219.md`
- Frozen session manifest: `qa/results/part2_jan2026_week2_session_requirements_manifest_20261219.json`
- Part-7 report/QA: `docs/RESEARCH_VERIFICATION_107_PART7_OFFICIAL_ARCHIVE_RETRIEVAL_GATE_20261220.md`; `qa/results/part7_official_archive_retrieval_gate_qa_20261220.json`
- Part-33 panel report and Part-34 SHA manifest reused; Part-93/94 raw-byte audits reused.
- Part-81 static audit and V2 specification / Daily Rolling Acceptance Contract reused.
