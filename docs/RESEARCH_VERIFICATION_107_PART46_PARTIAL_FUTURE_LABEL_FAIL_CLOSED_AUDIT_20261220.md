# PRECISION-WIRES V11.3 — Research Verification 107, Part-46
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — Fixed Rolling Backtest and Continuous Improvement Rule  
**Scope:** Read-only semantic audit of partial/missing future outcome windows, target conversion, and fail-closed training-label eligibility.

## Decision
`PART46_PARTIAL_FUTURE_WINDOWS_CAN_BE_NUMERIC_AND_ZERO_FUTURES_CAST_TO_ZERO__HORIZON_MATURITY_NOT_ENFORCED__FAIL_CLOSED_CONTRACT_SPECIFIED__NO_AUTHORIZED_CODE_OR_TEST_EXECUTION`

## 1. Mandatory continuity preflight
- Re-fetched the current main-branch Master Continuity Ledger through Part-45; current blob before Part-46: `757b48eef9e62fcfcef2a51eb9594910acb3bc82`.
- Re-read Part-45 report and QA; re-fetched the exact production label path, research-only forward-label helper and existing tests.
- Re-read Part-26 harness audit, which preserves the separate-authorization boundary, and reused Part-43 TC01–TC16 / Part-44 coverage mapping. Library semantic search checked prior Part-45, Part-26 and continuity evidence.
- Reused Parts 8/10 exact-session and partial-window findings, Parts 42–45 fold-maturity findings, Part-39 raw-byte integrity result, Part-40 PIT membership result and Part-41 permission result. No Engine A–E, CORE-672, canonical 200-session archive, PASS work or resolved parser work was rebuilt.

## 2. Exact current source identities
| File | Main-branch blob SHA-1 | Scope |
|---|---|---|
| `pipeline/walk_forward_backtest.py` | `d085f7a2d35a88b4c4eaba65144a429a06961b09` | `future_outcomes()`, fold target conversion and calibration input |
| `pipeline/forward_label_v2.py` | `9d70ba2da93e37f94905b732c73cbaee85ee0ffc` | Research-only maturity-state reference |
| `qa/test_forward_label_v2.py` | `1716eedb33ef10d81b254f1edf9a7e4b65ffaadb` | Eight existing adjacent tests |
| Part-26 report | `249b8a3051ea2310f1d0c325263482edd490bb6c` | Authorization and bounded harness inventory |

## 3. Production data-flow finding — partial windows are not reliably missing
In `pipeline/walk_forward_backtest.py`, `future_outcomes()` computes each future high using:
`shift(-1).rolling(h, min_periods=1).max()` for h in 1, 3 and 5.

This has two materially different cases:
1. If no future observation exists, the shifted future value can be missing. The later comparison `FUTx_HIGH_PCT >= threshold` produces a Boolean false for a missing numeric value; conversion with `.astype(int)` turns it into `0`.
2. If fewer than h future observations exist but at least one does, `min_periods=1` permits a numeric partial-window maximum. That partial result can become either 0 or 1 after threshold comparison. It is not reliably removed by the later `dropna`.

The fold path selects prior rows using `DATE < dt`, builds all three target columns by Boolean comparison followed by integer conversion, then calls `dropna` on feature and target columns. Because the target columns have already been cast to integers, this `dropna` does not establish full H+1/H+3/H+5 maturity. The same training frame is passed to the horizon calibrators.

**Interpretation:** the code path can silently conflate (a) a fully observed below-threshold outcome, (b) an incomplete partial horizon, and (c) no future outcome at all. These must remain distinct. This is a static source-derived finding; no affected-row count, runtime reproduction, test result or backtest result is claimed.

## 4. Research-only helper comparison
The existing `pipeline/forward_label_v2.py` is materially safer for partial windows: it requires the exact expected session count, checks each expected security/session row and required validity fields, and emits states such as `IMMATURE_FUTURE` or `INCOMPLETE_SOURCE` with a null return instead of a negative label.
- Its existing tests cover exact forward sessions, missing middle session, partial maturity, terminal close, duplicates, corporate-action basis, identity and unknown calendar dates.
- It still accepts `evaluation_date`, not a per-fold training cutoff, and lacks publication-availability and feature/source-vintage timestamps.
- It is research-only and is not imported into the inspected production walk-forward path. Its adjacent PASS coverage does not repair the production path.

## 5. Minimum fail-closed acceptance contract
For every security, cutoff T and horizon H independently:
1. Build the expected exchange-session list for H+1, H+3 or H+5; require exactly H valid forward sessions. Do not compress missing sessions or use partial windows.
2. Require the label endpoint session to be strictly before the fold training cutoff: `label_end_session < T`.
3. Require the outcome to have been available by the fold cutoff: `label_available_at <= T`; require every feature/source-vintage timestamp to be `<= T`. Missing timestamps remain UNKNOWN, not inferred from session dates.
4. Validate the cutoff reference price, all required future prices, security identity/ISIN continuity, source provenance and corporate-action basis before computing a numeric outcome.
5. Keep maturity/eligibility separate from target value. Only a fully matured, validated outcome may be thresholded to 0 or 1. Missing, partial, conflicted, unavailable or unvalidated labels must never be cast to 0.
6. Keep independent H+1/H+3/H+5 masks and reason codes. One mature horizon must not promote another immature horizon.
7. Enforce row conservation: input candidates = eligible + immature + incomplete + identity/action/source quarantines + other explicitly reason-coded exclusions, with unique stable row keys and no silent loss.
8. Future data or revisions published after T must not change that fold's eligible training rows, features or labels. No later fold may retroactively make an earlier fold eligible.

## 6. Additional deterministic test boundary (specification only)
These are proposed additional assertions, not implemented tests:
- **PF01:** zero future rows → UNKNOWN/IMMATURE; target value null; never integer 0.
- **PF02:** H+3 with one future session → partial/IMMATURE; no numeric label.
- **PF03:** H+3 with two future sessions → partial/IMMATURE; no numeric label.
- **PF04:** H+5 with one to four future sessions → partial/IMMATURE; no numeric label.
- **PF05:** exactly H valid sessions and fully validated inputs → numeric outcome permitted.
- **PF06:** missing middle expected session despite later rows → INCOMPLETE_SOURCE; no compressed horizon.
- **PF07:** fully matured below-threshold return → valid 0, distinguishable from PF01–PF04.
- **PF08:** fully matured above-threshold return → valid 1.
- **PF09:** mixed maturity across H+1/H+3/H+5 → independent eligibility masks and status per horizon.
- **PF10:** label endpoint equal to T → excluded because endpoint must be strictly earlier.
- **PF11:** outcome publication after T or unknown publication time → excluded/UNKNOWN for that fold.
- **PF12:** future-only row/revision mutation after T → no change to current-fold training membership, features or labels.

Reuse existing exact-session, missing-middle-session and partial-horizon tests; do not clone them. Add only assertions needed to prove the production fold/target path once separate authorization is granted. Unit-test fixtures must remain isolated and must never be admitted as research rows.

## 7. Authorization, release and non-action boundary
- Part-14/Part-26 require separate explicit authorization before project code edits or tests are executed. The request to perform Part-46 is not treated as that separate authorization.
- No source/test code edits; no tests run; no workflow dispatch; no backtest; no NSE request/acquisition/processing; no external contact; ₹0.
- Part-39 raw bytes: 200/200 byte-size + SHA-256 + embedded DATE1 PASS, with original NSE receipt/publication provenance caveat.
- Part-40 PIT active/eligible membership and historical ISIN continuity: 0 accepted / BLOCKED.
- Part-41 applicable NSE downstream simulation-use permission: UNRESOLVED / HARD GATE.
- Fixed Rolling Backtest: BLOCKED / NOT RUN. No accepted 2%–20% precision, recall, hit-rate or profitability claim.
- Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.

## 8. Final decision
The production implementation permits partial H+3/H+5 future windows to produce numeric returns because rolling uses `min_periods=1`; it can also turn absent future outcomes into integer zero before `dropna`. Therefore full-horizon maturity is not established by the current target-construction path. The research-only helper has useful partial-window protections but does not enforce per-fold publication/vintage cutoffs and is not production integration. Part-46 defines a fail-closed contract and 12 deterministic assertions only. Implementation and test execution remain unauthorized; the fixed rolling backtest remains blocked.
