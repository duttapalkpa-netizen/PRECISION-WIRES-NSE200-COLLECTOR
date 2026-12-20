# PRECISION-WIRES V11.3 — Research Verification 107, Part-45
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — Fixed Rolling Backtest and Continuous Improvement Rule  
**Scope:** Read-only implementation-boundary audit of fold cutoff maturity, label publication availability and exact test integration points.

## Decision
`PART45_PRODUCTION_FOLD_CUTOFF_GUARD_ABSENT__RESEARCH_HELPER_HAS_NO_CUTOFF_OR_AVAILABILITY_FIELDS__EXISTING_TEST_NAME_DOES_NOT_PROVE_FOLD_CUTOFF__PATCH_BOUNDARY_SPECIFIED__NO_AUTHORIZED_CODE_OR_TEST_EXECUTION`

## 1. Mandatory continuity preflight
- Re-fetched Master Continuity Ledger through Part-44; pre-Part-45 blob SHA-1: `4f21e4fb4a52977d7472f1402c47d3deabb4461b`.
- Re-read Part-44 report and QA, Part-43 TC01–TC16, Part-14 36-case test design and Part-26 existing harness audit.
- Reused Parts 8/10 session-spine defect, Part-14/26 authorization boundary, Part-42 production maturity finding, Part-43 cutoff contract and Part-44 16-case mapping. No Engine A–E/CORE-672/200-session archive rebuild or resolved parser work repeated.
- Library search checked Part-44 and prior fold-cutoff/test-harness material. GitHub main-branch source blobs below were used as exact implementation evidence.

## 2. Exact source/test identities inspected
| File | Blob SHA-1 | Inspection |
|---|---|---|
| `pipeline/walk_forward_backtest.py` | `d085f7a2d35a88b4c4eaba65144a429a06961b09` | Production feature, future outcome and fold training path |
| `pipeline/forward_label_v2.py` | `9d70ba2da93e37f94905b732c73cbaee85ee0ffc` | Research-only forward label helper |
| `qa/test_forward_label_v2.py` | `1716eedb33ef10d81b254f1edf9a7e4b65ffaadb` | Eight existing unit tests |
| `qa/test_part28_raw_date1_guard.py` | `72fba2c08d65615adf0ab17887b20a64ab9a3ae0` | Nine independent raw DATE1 tests |
| `tests/research/test_nse_udiff_strict_validate.py` | `fbc335e6431e4d0d4bf659b344002e4146cd0ef0` | Eighteen independent UDiFF validator tests |

## 3. Production fold path — confirmed static gap
Exact current source lines:
- Line 514 calls `future_outcomes(df)`.
- Lines 517–518 select evaluation cutoffs from the usable date sequence.
- Lines 524–527 build current evaluation rows at `dt`.
- Line 530 selects training candidates with `DATE < dt` and history depth >=20.
- Lines 532–534 construct binary target columns from `FUT1_HIGH_PCT`, `FUT3_HIGH_PCT`, and `FUT5_HIGH_PCT`, then call `dropna`.
- Line 537 passes the same `train` frame to each horizon's `_calibrated_probability()`.

There is no explicit condition in this training selection requiring the full H+1/H+3/H+5 label endpoint to be strictly earlier than `dt`; no `label_available_at <= dt` check; and no source/feature-vintage timestamp check. The fact that the feature row's DATE is earlier than `dt` is not proof that its forward label is mature before `dt`.

**Additional implication:** the production target conversion compares a future-return field to a threshold and converts the boolean result to integer before `dropna`. A missing/partial future return can compare false and become numeric zero, so a later `dropna` cannot by itself serve as a full-horizon maturity guard. This is a static code-path risk, not an affected-row count or runtime reproduction. It must be independently tested under authorization.

The current source also builds outcomes with per-symbol shifts and rolling windows with `min_periods=1` (lines 98–105), so exact exchange-session and complete-horizon guarantees remain a separate Parts 8/10 blocker. Part-45 does not conflate that defect with the missing fold-cutoff guard.

## 4. Research-only helper and existing test-name clarification
- `build_forward_labels()` accepts `evaluation_date`, not a per-fold `training_cutoff`.
- It checks whether the horizon endpoint is later than the evaluation dataset endpoint; it does not check whether the endpoint is strictly before each model-training cutoff.
- The helper's row contract has source/identity/action validity booleans but no publication/availability timestamp or feature-vintage timestamp fields.
- The test `test_horizons_use_exact_forward_sessions_and_exclude_cutoff` checks expected future session selection using an evaluation endpoint. Its assertions do not create a fold training cutoff and do not test endpoint equality to that fold cutoff. The test name must not be interpreted as proof of the Part-43 strict fold-cutoff rule.
- Existing eight tests remain useful for exact sessions, missing middle session, partial dataset horizon, terminal close, duplicates, corporate-action validity, identity and unknown calendar date. They should be reused, not cloned.

## 5. Minimal implementation/test boundary — specification only
No code is changed in Part-45. If separately authorized later, the smallest safe research-first boundary is:
1. Add explicit fold-cutoff and availability metadata to the research-only label eligibility contract; do not infer publication time from session date.
2. Produce independent H+1/H+3/H+5 eligibility masks. For each horizon require `label_end_session < T`, `label_available_at <= T`, and feature/source-vintage timestamps `<= T`.
3. Preserve UNKNOWN for absent availability/vintage metadata; do not coerce missing outcomes to zero. Do not use a later fold's maturity to retroactively admit a row to an earlier fold.
4. Add direct tests first for equality, post-cutoff endpoint, post-cutoff publication, post-cutoff feature vintage, missing availability timestamp, mixed horizon maturity and future-mutation invariance (Part-43 TC02/04/05/06/07/08/13/14/15/16).
5. Keep exact-session, partial-horizon and duplicate tests as existing shared coverage (TC09–TC12); add only fold-composition assertions where needed.
6. Only after research-only behavior is specified and separately authorized, review any production integration separately. No changes to Engine A–E, CORE-672, Production Selector, RANKING_SCORE or +1 PRESSURE_FADE.

## 6. Authorization and release gates
- Part-14 and Part-26 require separate explicit authorization before project code edits or tests are run. A request to continue Part-45 is not treated as that separate authorization.
- No production or research code edits; no test edits or execution; no workflow dispatch; no backtest; no NSE request, acquisition or processing; no external contact; ₹0.
- Part-39 raw bytes remain 200/200 byte-size/SHA-256/DATE1 PASS with source provenance caveat.
- Part-40 PIT membership/ISIN accepted remains 0/BLOCKED.
- Part-41 NSE downstream simulation-use permission remains UNRESOLVED/HARD GATE.
- Run #553 original JSON denominator mismatch remains FAIL/OPEN; resolved H+5 parser discrepancies remain closed.
- Fixed Rolling Backtest remains BLOCKED / NOT RUN; no 2%–20% precision/recall/performance claim accepted.

## 7. Part-44 continuity correction
Part-44 report's heading decision string was stale relative to its QA and coverage table. Part-45 preflight corrected the Part-44 report heading to the exact QA decision:
`PART44_TC01_TC16_MAPPED__ZERO_DIRECT_FOLD_CUTOFF_TESTS_IMPLEMENTED__FOUR_PARTIAL_OVERLAPS__EIGHT_CASES_NO_ADEQUATE_COVERAGE__SEPARATE_AUTHORIZATION_REQUIRED__NO_TEST_EXECUTION`.
The corrected Part-44 report blob and matching ledger reference are recorded in the current Master Ledger. No Part-44 findings or classifications were otherwise changed.

## 8. Final decision
The production fold path has no explicit per-horizon strict maturity or source-availability guard at training cutoff. The research-only helper also lacks fold-cutoff and publication/vintage fields. The existing test name containing “exclude cutoff” does not establish strict fold-cutoff leakage protection. The additional boolean-to-integer conversion risk means partial/missing future returns may become negative labels rather than remain missing; this remains a static risk pending separately authorized tests. Part-45 specifies the smallest test/implementation boundary without modifying code or running tests.
