# PRECISION-WIRES V11.3 — Research Verification 107, Part-44
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — Fixed Rolling Backtest and Continuous Improvement Rule  
**Scope:** Fold-level leakage test readiness; mapping Part-43 TC01–TC16 against Part-14 L01–L12 and Part-26's inspected test harness. Read-only specification audit.

## Decision
`PART44_TC01_TC16_MAPPED__ZERO_DIRECT_FOLD_CUTOFF_TESTS_IMPLEMENTED__ADJACENT_COVERAGE_REUSED__NINE_CASES_UNCOVERED__SEPARATE_AUTHORIZATION_REQUIRED__NO_TEST_EXECUTION`

## 1. Mandatory continuity preflight and PASS reuse
- Re-fetched the current Master Continuity Ledger through Part-43; pre-Part-44 blob SHA-1: `659aaf0c2fbfdf32f7375c3ecc0208414630ef2d`.
- Re-read Part-43 report blob `443239d281060f08747ee1c54b89fa9106dc5c83` and QA blob `a6b3a0ab4ad262f22fda9dfea397c9a07e2613ef`.
- Re-read Part-14 report blob `1b037433a263d49a0b2cca1c6614ce0942c328c9`, Part-26 report blob `249b8a3051ea2310f1d0c325263482edd490bb6c`, and Part-26 QA blob `77f39a9665dd8d2a3da58a2476746edbb237dc6d`.
- Library semantic search checked Part-43 training-cutoff and prior test-harness records. GitHub main-branch files are the controlling exact evidence; older Research Verification 106 files were not substituted.
- Reused Parts 8/10 exact-session and partial-window defects, Part-14's 36-case design, Part-26's 35-method inventory and Part-43's 16 boundary cases. No Engine A–E, CORE-672, 200-session archive, panel or resolved parser work was repeated.

## 2. Evidence baseline
- Part-14 defines D01–D12, C01–C12 and L01–L12 (36 deterministic design cases); it explicitly requires separate authorization before code edits or tests against project code.
- Part-26 inspected three test modules with 35 methods (9 + 18 + 8); no tests were executed in that audit. It classified L01–L12 coverage as substantial but research-only, and noted explicit publication-time no-lookahead / matured training-cutoff leakage direct tests were still needed.
- Part-43 inspected `pipeline/forward_label_v2.py` (blob `9d70ba2da93e37f94905b732c73cbaee85ee0ffc`) and `qa/test_forward_label_v2.py` (blob `1716eedb33ef10d81b254f1edf9a7e4b65ffaadb`). The helper has no per-fold training_cutoff or source publication/availability guard. Eight existing tests cover exact sessions, missing middle session, partial horizon, terminal close, duplicates, corporate-action basis, identity and unknown calendar dates.
- Part-42 production-path maturity gap remains confirmed statically; Parts 8/10 exact-session/partial-window defect remains open. These are distinct defects.

## 3. TC01–TC16 traceability and disposition
| Part-43 case | Existing overlap / evidence | Part-44 readiness disposition |
|---|---|---|
| TC01 — H+1 fully ends before T | Part-14 L01 and L09 are adjacent; Part-26/43 helper tests do not establish per-fold T | PARTIAL; strict fold eligibility not implemented |
| TC02 — H+1 label end equals T | No direct strict-equality assertion in Part-14 L01–L12 or inspected 8 helper tests | GAP; must exclude |
| TC03 — H+1 label end after T | Part-14 L09 states reject immature training sample, but no direct per-fold cutoff case in inspected tests | PARTIAL SPEC ONLY; runtime assertion absent |
| TC04 — H+3 endpoint equals T | L02 covers H+3 exact session, not cutoff equality | GAP; must exclude H+3 |
| TC05 — H+5 endpoint after T | L03 covers H+5 exact session, not fold cutoff | GAP; must exclude H+5 |
| TC06 — H+1 mature, H+5 immature | L01/L03/L05 cover horizons and partial maturity separately; no mixed per-horizon fold membership assertion | GAP; horizon-specific split required |
| TC07 — session end before T, publication after T | L08 is adjacent no-lookahead coverage; Part-26 explicitly says publication-time direct tests needed | PARTIAL SPEC ONLY; source availability guard absent |
| TC08 — feature/source vintage after T | No explicit feature-vintage cutoff case in inspected Part-14/26/43 test inventory | GAP |
| TC09 — missing symbol session in exact spine | L04/L06 and existing helper tests cover missing middle/exact-session behavior | ADJACENT COVERAGE REUSED; fold-cutoff composition still untested |
| TC10 — partial H+3/H+5 at dataset end | L05 and existing helper tests cover partial horizon | ADJACENT COVERAGE REUSED; per-fold cutoff interaction untested |
| TC11 — shuffled training rows | L12 specifies order-independent deterministic reconciliation; Part-26 inspected reorder/duplicate coverage | ADJACENT COVERAGE REUSED; cutoff eligibility invariance not directly tested |
| TC12 — duplicate symbol/security-session key | L12 and existing helper duplicate test cover duplicate quarantine | ADJACENT COVERAGE REUSED; fold conservation interaction untested |
| TC13 — endpoint equals current T, later fold T2 | No direct later-fold re-evaluation case | GAP |
| TC14 — label availability timestamp unknown | Part-14 L08/L09 do not establish missing availability timestamp semantics | GAP; UNKNOWN/ineligible |
| TC15 — one horizon valid, another invalid | L01–L03 define separate horizon outcomes; no explicit mixed-status fold assertion | PARTIAL SPEC ONLY; preserve per-horizon state |
| TC16 — mutate future outcome after T | No direct future-mutation invariance test | GAP |

**Coverage count (bounded inspected inventory):**
- Directly implemented fold-cutoff cases: **0/16 verified**.
- Adjacent reusable existing cases: **4/16** (TC09–TC12).
- Partial/spec-only overlap: **3/16** (TC01, TC03, TC07, TC15 — four cases; count corrected: 4/16).
- No direct or adequate adjacent coverage: **8/16** (TC02, TC04, TC05, TC06, TC08, TC13, TC14, TC16).
- No runtime status is assigned: this is a read-only source/spec traceability result, not a test run.

## 4. Canonical fold-level rule to preserve
For each fold cutoff T and horizon H+1/H+3/H+5, training eligibility requires all of:
1. `label_end_session < T` (strict inequality; equality excluded).
2. `label_available_at <= T`.
3. Every feature and source-vintage timestamp is `<= T`.
4. Exact exchange-session spine and complete horizon; missing/partial paths remain UNKNOWN/CENSORED, not compressed or inferred.
5. Identity/security continuity and corporate-action basis verified at the relevant dates.
6. Duplicate keys quarantined; no silent deduplication.
7. H+1/H+3/H+5 status and eligible/excluded/UNKNOWN counts remain separate with integer conservation.
8. Future data mutation after T cannot change the current fold's training membership or feature values; a later fold may independently reassess a now-mature label.

## 5. Priority and next permitted work
- Highest-impact implementation gap remains the strict per-fold maturity/availability boundary (100/100).
- Do not implement or run the new tests in this Part. Part-14 and Part-26 retain the separate explicit-authorization requirement for project code edits and test execution. This user request did not explicitly authorize those actions.
- After separate authorization, the narrow next work should add isolated offline tests for TC02, TC04–TC08, TC13, TC14 and TC16 first; then add fold-composition tests for TC01/03/06/09–12/15. Reuse existing exact-session, partial-horizon and duplicate tests rather than cloning them.
- No NSE collection, simulation or Fixed Rolling Backtest until independent raw-source provenance, PIT membership/ISIN, downstream-use permission, exact-session and label maturity gates are all accepted.

## 6. Non-actions and unchanged invariants
- Production/research source edits: 0; test edits: 0; tests executed: 0.
- Workflow dispatches/backtests: 0; NSE requests/acquisition/processing: 0; external contact: 0; spend: ₹0.
- Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
- No synthetic research rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling or proxy promotion. UNKNOWN is neither PASS nor FAIL.
- Fixed Rolling Backtest remains BLOCKED / NOT RUN; no accuracy, precision, recall or 2%–20% performance claim is accepted.

## 7. Final decision
Part-44 completes the traceability/readiness audit for all 16 Part-43 boundary cases. The inspected existing harness has adjacent exact-session and duplicate coverage, but **zero directly verified per-fold cutoff tests**. Eight cases have no adequate direct/adjacent test coverage in the bounded inventory; four more have only partial/specification overlap. Implementation and runtime testing remain NOT AUTHORIZED / NOT RUN pending separate explicit approval. Fixed Rolling Backtest remains BLOCKED.
