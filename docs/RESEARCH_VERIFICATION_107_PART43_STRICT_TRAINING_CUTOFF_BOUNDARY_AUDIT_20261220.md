# PRECISION-WIRES V11.3 — Research Verification 107, Part-43
**Date:** 20-Dec-2026 (Asia/Kolkata)
**Priority:** 100/100 — Fixed Rolling Backtest and Continuous Improvement Rule
**Scope:** Read-only acceptance-boundary audit of training cutoff maturity, source/feature availability, and existing research-only forward-label tests. No production edits, test execution, workflow dispatch, NSE access, or backtest.

## Decision
`PART43_STRICT_TRAINING_CUTOFF_BOUNDARY_CONTRACT_DEFINED__EXISTING_RESEARCH_HELPER_DOES_NOT_ENFORCE_TRAINING_CUTOFF__DIRECT_NEGATIVE_TESTS_MISSING__NO_CODE_OR_TEST_EXECUTION`

## 1. Mandatory continuity preflight
- Read current main-branch Master Continuity Ledger through Part-42; pre-Part-43 blob SHA-1 `79d9fcda1bb226cb89d29bc34beb66371cd967ff`.
- Read Part-42 report blob `abfd7ce58a0b97bac7450957434645ab2e5e1289` and QA blob `2370ad85f4533e03405ec7f943e03e237ce727b4`.
- Library search checked Part-42/Part-43 training-label maturity, session-spine and fixed rolling backtest evidence. Search surfaced prior Research Verification 106 Part-94 and older Part-42 material; these are not substituted for Research Verification 107 Parts 42/43.
- Reused Parts 8, 10, 14, 26, 36, 37, 39, 40, 41 and 42; no completed PASS or resolved parser work was repeated.
- Engine A–E, CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, 200-session archive and canonical panel were not rebuilt.

## 2. Exact files and identities inspected
| File | Git blob SHA-1 | Scope |
|---|---|---|
| `pipeline/walk_forward_backtest.py` | `d085f7a2d35a88b4c4eaba65144a429a06961b09` | Production-path static finding from Part-42; training loop has `DATE < dt` but no full-label maturity cutoff guard |
| `pipeline/forward_label_v2.py` | `9d70ba2da93e37f94905b732c73cbaee85ee0ffc` | Research-only exact-session label helper |
| `qa/test_forward_label_v2.py` | `1716eedb33ef10d81b254f1edf9a7e4b65ffaadb` | Eight existing unit-test methods |
| Part-14 test specification | `1b037433a263d49a0b2cca1c6614ce0942c328c9` | L01–L12 maturity/no-lookahead design |
| Part-26 test-harness audit | `249b8a3051ea2310f1d0c325263482edd490bb6c` | Existing coverage is substantial but not a unified 36-case suite |

## 3. New finding — training cutoff is a distinct boundary from evaluation data endpoint
The research-only `build_forward_labels()` helper accepts an `evaluation_date` that bounds whether future outcome rows exist by the end of the evaluation data. Its check rejects when the expected horizon end is later than that evaluation date. The helper does not accept a per-fold `training_cutoff` or prove that the final label session is strictly earlier than the cutoff at which a model is trained.

The existing eight tests verify exact forward sessions, missing middle session, partial future horizon, terminal close, duplicate rows, corporate-action validity, identity validity and unknown calendar dates. They do not directly test a training fold in which:
- the feature row is before the training cutoff, but its full label window ends on the training cutoff;
- the full label window ends after the training cutoff;
- the outcome is published/available after the training cutoff even if its session date appears earlier;
- an H+1/H+3/H+5 label is only partly mature at the training cutoff.

The production-path defect from Part-42 remains separate and open. The V2 helper is a research-only module and is not imported by the production `walk_forward_backtest.py` path.

**Classification:** CONFIRMED ACCEPTANCE-TEST GAP / HIGH IMPACT / 100 of 100. This is a source-and-test inventory finding, not a runtime reproduction and not a claim that the research-only helper is itself production code.

## 4. Strict training-cutoff contract
For each fold with training cutoff (T), target horizon (hin{1,3,5}), and a training feature row dated (t):
1. The feature row must be available by (T), and all feature/source vintages used must have availability timestamps no later than (T).
2. The label must map to exact exchange-wide sessions (T_{row}+1ldots T_{row}+h); no per-symbol shift compression, missing-session substitution or partial horizon.
3. The final required outcome session must be strictly earlier than the fold's training cutoff: `label_end_session < training_cutoff`.
4. A label ending exactly on the training cutoff is excluded from that fold's training set. It may become eligible only in a later fold after the full label is known and available.
5. If publication/availability time is later than the training cutoff, exclude even if the event/session date is earlier. Session date alone is not a proxy for availability time.
6. Missing, invalid, censored, ambiguous or unverified labels remain UNKNOWN/INELIGIBLE, never negative labels.
7. Apply the maturity test separately for H+1, H+3 and H+5; one horizon's maturity does not imply another horizon is mature.

## 5. Deterministic negative and boundary test matrix — specified, not run
| Test ID | Fixture condition | Required result |
|---|---|---|
| TC01 | Feature date < T; H+1 label end < T; source available <= T | Eligible for H+1 training |
| TC02 | Feature date < T; H+1 label end == T | Exclude: cutoff equality is not strictly prior |
| TC03 | Feature date < T; H+1 label end > T | Exclude: future label leakage |
| TC04 | H+3 final outcome session == T | Exclude H+3; no equality exception |
| TC05 | H+5 final outcome session > T | Exclude H+5 |
| TC06 | H+1 matured before T but H+5 not matured before T | H+1 may be eligible; H+5 excluded |
| TC07 | Session end < T but source publication timestamp > T | Exclude: source unavailable at training time |
| TC08 | Feature/source vintage timestamp > T | Exclude affected training row/feature; no future revision |
| TC09 | Missing expected symbol session in exact exchange spine | UNKNOWN/CENSORED; no compressed label |
| TC10 | Partial H+3/H+5 horizon at dataset end | UNKNOWN/IMMATURE; no numeric target |
| TC11 | Training rows are shuffled | Eligibility unchanged; order-independent deterministic result |
| TC12 | Duplicate symbol/security-session key | Quarantine conflict; no silent deduplication |
| TC13 | Label endpoint equals T but next fold cutoff is later and all evidence available | Ineligible in current fold; re-evaluate independently in later fold |
| TC14 | Label maturity timestamp missing/unknown | UNKNOWN/ineligible; do not infer availability from session date |
| TC15 | One label horizon valid and another invalid | Per-horizon status remains separate |
| TC16 | Future outcome is deliberately altered after T | Current fold's training membership and features must remain unchanged |

Synthetic fixtures are permitted only inside isolated unit tests, never as research observations, training data or backtest evidence.

## 6. Fold-level acceptance algorithm (specification only)
For each training fold cutoff (T) and each horizon (h):
- Start from feature rows with verified feature availability at or before (T).
- Require exact-session label state `MATURED_VALID`.
- Require `label_end_session < T`.
- Require `label_available_at <= T` and all source-vintage timestamps <= T.
- Reject/quarantine any duplicate, missing, invalid, censored or identity-unresolved path.
- Persist per-fold/per-horizon counts for eligible, excluded-by-reason and UNKNOWN. Enforce integer conservation.
- Generate the training set only from the resulting eligible rows. The test/evaluation fold remains untouched and is not used for feature selection, calibration, threshold selection or training.
- Preserve the existing production ranker and all Engines A–E; this is a proposed research acceptance contract only.

## 7. Reused unresolved gates — do not duplicate
- Production V11.4 `future_outcomes()` exact exchange-session spine and partial-window defect: OPEN, Parts 8/10/42.
- Production training-label maturity before each cutoff: CONFIRMED STATIC GAP, Part-42.
- Research-only V2 helper: exact-session and maturity tests exist, but no training-fold cutoff/availability guard is established in the inspected helper/test pair.
- Run #416 and Run #553 H+5 parser discrepancies: RESOLVED, Part-36; do not reopen.
- Run #553 original JSON recall/base-rate denominator mismatch: FAIL/OPEN, Parts 36/37.
- Raw archive: Part-39 200/200 byte-size/SHA-256/DATE1 PASS; provenance caveat remains.
- PIT membership/ISIN continuity: 0 accepted/BLOCKED, Part-40.
- NSE downstream simulation/backtest-use permission: UNRESOLVED/HARD GATE, Part-41.
- Fixed Rolling Backtest: BLOCKED/NOT RUN; no performance claim.

## 8. Authorization and non-actions
Part-14 and Part-26 explicitly preserve a separate authorization boundary for project code edits and tests. This Part-43 is a read-only audit and test-contract specification only.
- Production/research source edits: 0.
- Test methods added or executed: 0.
- Workflows/backtests dispatched: 0.
- NSE requests, raw acquisition/processing, external contact: 0.
- Spend: ₹0.
- Engine A–E, CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE: unchanged.
- No synthetic research data, fabricated timestamps, guessed mappings, forward-fill, date relabelling or proxy labels.
- UNKNOWN is neither PASS nor FAIL.

## 9. Final decision
Part-43 defines a strict per-fold training-cutoff contract and 16 deterministic boundary/negative test cases. The existing research-only forward-label helper does not enforce the training-fold cutoff and publication-availability contract, and its eight existing tests do not directly cover those cases. The production-path label/session-spine and training maturity gaps remain open. This work is design/read-only evidence only: no implementation, runtime test, workflow or backtest PASS is claimed.
