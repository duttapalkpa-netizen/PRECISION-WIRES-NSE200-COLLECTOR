# PRECISION-WIRES V11.3 — Research Verification 107, Part-47
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — Fixed Rolling Backtest and Continuous Improvement Rule  
**Scope:** Read-only mapping of Part-46 PF01–PF12 to current tests and isolated workflow routes; define the exact test-only authorization boundary. No edits or test execution.

## Decision
`PART47_ZERO_DIRECT_PRODUCTION_PF_TESTS__FOUR_PARTIAL_HELPER_OVERLAPS__TWO_ADJACENT_REUSABLE_CASES__SIX_UNCOVERED_CUTOFF_PUBLICATION_AND_MUTATION_CASES__NO_SEPARATE_AUTHORIZATION__NO_CODE_OR_TEST_EXECUTION`

## 1. Mandatory continuity preflight and PASS reuse
- Re-fetched current Master Continuity Ledger through Part-46 (pre-Part-47 blob `860596408efc60876f24717e3b899fde8a032bd9`), Part-46 report/QA, Part-26 harness audit, Part-27 workflow isolation audit, and exact current forward-label helper/tests and Part-28 guard tests/workflow.
- Library semantic search checked Part-46 PF01–PF12, Part-14 36-case authorization, Part-26 test harness and prior continuity records. The current main-branch GitHub files are controlling.
- Reused Parts 42–46 fold maturity and partial-window findings, Part-14/26/27 authorization and isolation decisions, Parts 8/10 exact-session work, Part-39 raw-byte integrity, Part-40 PIT gate and Part-41 NSE permission gate. No PASS work, Engine A–E, CORE-672 or 200-session dataset was rebuilt.

## 2. Current exact test and workflow inventory
| Asset | Blob SHA-1 | Verified scope |
|---|---|---|
| `qa/test_forward_label_v2.py` | `1716eedb33ef10d81b254f1edf9a7e4b65ffaadb` | 8 research-only unit tests |
| `pipeline/forward_label_v2.py` | `9d70ba2da93e37f94905b732c73cbaee85ee0ffc` | Exact-session research helper; no fold cutoff/publication fields |
| `qa/test_part28_raw_date1_guard.py` | `72fba2c08d65615adf0ab17887b20a64ab9a3ae0` | 9 raw DATE1/session tests; unrelated to forward-label PF production assertions |
| `qa/part28_raw_date1_guard.py` | `5f09f4a1866ea4408ce13189597587e9852bc5f7` | Offline DATE1 guard |
| `.github/workflows/nse_udiff_validator_tests.yml` | `118a3abe914cdd30ea374ea242e53775773f79a6` | Narrow UDiFF-only workflow, not PF suite |
| Part-27 workflow audit | `8bcfb6c6b30f51266691473e96206c7317c573e3` | Existing workflow dispatch safety boundary |
| Part-26 harness audit | `249b8a3051ea2310f1d0c325263482edd490bb6c` | 35-method bounded inventory and separate authorization |

The inspected forward-label test module has eight methods. It imports only the research helper, not the production `walk_forward_backtest.py` target-construction/fold path. Its synthetic fixtures are local unit-test fixtures, not research data.

## 3. PF01–PF12 coverage matrix
| Part-46 assertion | Existing evidence | Classification |
|---|---|---|
| PF01 zero future rows remain null/IMMATURE, not 0 | Helper checks short session spine; no explicit zero-future production target-cast assertion | PARTIAL HELPER OVERLAP; production NOT TESTED |
| PF02 H+3 one future session remains null | Existing partial-horizon helper test covers a short H+5 case, not exact H+3 one-session and not production | PARTIAL OVERLAP |
| PF03 H+3 two future sessions remain null | No exact H+3 two-session boundary test; helper's general partial rule is adjacent | PARTIAL / NO DIRECT CASE |
| PF04 H+5 one-to-four future sessions remain null | Existing partial-horizon test exercises one short H+5 endpoint case, not every boundary and not production | PARTIAL OVERLAP |
| PF05 exactly H sessions permits a mature label | Existing exact-session test validates helper returns, but not production threshold conversion/calibrator eligibility | ADJACENT REUSABLE |
| PF06 missing middle session is incomplete, not compressed | Existing missing-middle-session test directly covers helper semantics | ADJACENT REUSABLE |
| PF07 matured below-threshold outcome is valid 0, distinct from censored | No explicit threshold conversion test | NOT COVERED |
| PF08 matured above-threshold outcome is valid 1 | No explicit threshold conversion test | NOT COVERED |
| PF09 mixed H+1/H+3/H+5 maturity uses independent masks | No direct independent production-mask test | NOT COVERED |
| PF10 label endpoint exactly T is excluded | Existing helper evaluation endpoint test is not per-fold training-cutoff equality | NOT COVERED |
| PF11 post-cutoff or unknown publication time is excluded/UNKNOWN | Helper has no publication-availability timestamp field | NOT COVERED |
| PF12 post-T future row/revision mutation cannot change current fold | No future-mutation invariance test or production fold cutoff fixture | NOT COVERED |

**Counts:** Direct production-path PF assertions: **0/12**. Partial/helper overlap: **4/12** (PF01–PF04; only partial semantics, not exact production proof). Adjacent reusable helper coverage: **2/12** (PF05–PF06). Uncovered direct assertions: **6/12** (PF07–PF12). These are coverage classifications, not runtime test results.

## 4. Test-only implementation boundary (not authorized or implemented)
If separately authorized, keep changes confined to:
1. A research-only, pure eligibility/label-state function that accepts an explicit fold cutoff T, per-horizon expected sessions, source/identity/action validation, `label_end_session`, `label_available_at`, and feature/source-vintage timestamps.
2. Explicit tri-state separation: `MATURED_VALID` may produce numeric target 0/1; `IMMATURE_FUTURE`, `INCOMPLETE_SOURCE`, `AVAILABILITY_UNKNOWN`, `POST_CUTOFF` and quarantine states must preserve null target and reason code.
3. Independent H+1/H+3/H+5 masks; no shared eligibility shortcut.
4. Production-path regression tests proving the current Boolean-to-integer failure mode is rejected, without changing the production selector or calibrator.
5. PF01–PF12 isolated unit fixtures only. Fixtures must never be written to market datasets, performance denominators, watchlists or research artifacts as observations.
6. Exact command, Python/dependency versions, test count, exit status, output hash and network-denial self-test recorded if and only if authorized.

Do not patch production `future_outcomes()`, fold calibration, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 or Engine A–E as part of a test-only authorization. Any production integration is a separate review/approval gate.

## 5. Workflow isolation and authorization
- The existing UDiFF workflow has `contents: read`, a 3-minute timeout and runs only the UDiFF validator tests. It does not execute PF tests and is not evidence of PF network isolation.
- Part-27 found the prospective watchlist workflow unsafe for test-only dispatch: it has write permission and invokes NSE collection, dataset build and walk-forward/retrospective audits. The main NSE collector workflow also invokes collection, backtest and Engines A–E. Neither may be dispatched for PF tests.
- No dedicated forward-label/PF-only workflow or unified Part-14 36-case workflow is verified. No runtime network-denial proof is established.
- Part-14/Part-26 require separate explicit authorization before project code edits or tests. A request to perform Part-47 is authorization for this read-only audit only; it is not authorization to add/run tests or dispatch workflows.

## 6. Current hard gates and non-action record
- No code/test/workflow edits; no tests executed; no workflow dispatch; no backtest; no NSE request/acquisition/processing; no external contact; ₹0.
- Fixed Rolling Backtest: BLOCKED / NOT RUN.
- PIT active/eligible membership and historical ISIN continuity: 0 accepted / BLOCKED.
- Applicable NSE downstream simulation/backtest-use permission: UNRESOLVED / HARD GATE.
- Part-39 raw-byte size/SHA-256/DATE1: 200/200 PASS, with provenance caveat; not a substitute for PIT or permission.
- No accepted 2%–20% precision, recall, hit-rate or profitability claim.
- Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.

## 7. Final disposition
Part-47 confirms that none of PF01–PF12 directly tests the production fold/target path. Four assertions have partial helper-level overlap; two are adjacent reusable cases; six need new direct test assertions. The existing UDiFF workflow is irrelevant to PF execution, while the prospective and main collector workflows are unsafe for test-only dispatch. The only defensible next gate is separate explicit test-only authorization followed by a narrowly isolated research/test implementation. No code, tests or workflow were changed or run in Part-47.
