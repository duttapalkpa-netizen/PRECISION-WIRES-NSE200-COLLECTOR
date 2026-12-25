# Research Verification 108 — Part-81 CI Read-back (25-Dec-2026)

## Decision
PART81_COST_UNIT_GUARD_CI_JOB_PASS__8_UNIT_TESTS_PASS__TWO_MODULES_COMPILE_PASS__NO_ARTIFACT__REAL_NSE_REPLAY_BLOCKED_NOT_RUN

## 1. Continuity and scope
- Continued the user-provided Part-81 record. The isolated research branch is `research/part81-cost-guard-full-repo-ci-20261225`.
- Repository visibility verified PUBLIC; no main-branch or production changes were made.
- Scope is limited to read-back of the Part-81 GitHub Actions run and its single job. This is not a full-repository test-suite pass.

## 2. Exact GitHub evidence
- Commit: `d9eefed14bc38290e9cdb589a69f035842175693`
- Workflow: `Part-81 full repository cost-unit guard verification`
- Workflow run ID: `51806952783`; run number: 2; final status/conclusion: `completed / success`.
- Job: `cost-unit-guard`; job ID: `160162870708`; final status/conclusion: `completed / success`.
- Runtime: GitHub-hosted Ubuntu runner; CPython 3.12.16; NumPy 2.5.5; pandas 3.1.2.
- `py_compile` passed for `pipeline/v11_3_cost_aware_backtest.py` and `pipeline/v11_3_replay_admission.py`.
- `tests.research.test_v11_3_cost_unit_guard`: 8 tests ran; all 8 passed (boolean, explicit unit, no silent rescaling, infinity, NaN, negative, nonnumeric, zero).
- Job log read-back confirms the above. No workflow artifact was published (artifact list empty).

## 3. Acceptance boundary
| Check | State |
|---|---|
| Part-81 workflow/job | PASS |
| Python 3.12.16 runtime | PASS |
| Two named modules compile | PASS |
| Cost-unit guard tests | PASS — 8/8 |
| Full repository test suite | NOT_RUN |
| CLI/manifest integration | NOT_RUN |
| Admission end-to-end test with verified evidence | NOT_RUN |
| Artifact generation/read-back | NOT_RUN — no artifacts |
| Official NSE permission for speculative research/simulation | BLOCKED_NOT_ESTABLISHED (Part-69 gate) |
| Real NSE replay / fixed rolling backtest | BLOCKED_NOT_RUN |
| Matured H+1/H+3/H+5 and 2%–20% capture | NOT_VALIDATED |

## 4. Critical guardrail
The existing replay admission module requires independently verified written permission covering speculative research/simulation, primary official calendar bytes, date-window session-spine parity, PIT identity, and timestamped feature lineage before simulation. The Part-69 official NSE policy gate records permission as not established. Therefore no replay, NSE download, or backtest was attempted or authorized by this CI success.

The replay module currently declares a default round-trip cost of 0.22 percentage points; the focused test confirms that unit and separately confirms that zero is accepted. This CI does not approve that cost assumption for a research result; it only verifies the cost-unit validator.

## 5. Protected invariants
₹0 spend; free official sources only; no synthetic data, guessed mappings, forward-fill, fabricated timestamps or look-ahead. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR remain unchanged. No merge or production integration.

## 6. Next admissible work
Build bounded offline tests for the admission validator using synthetic *test fixtures only* (never promoted as market data), including permission absent/invalid, calendar mismatch, PIT ambiguity, lineage look-ahead, and signal-key mismatch. Keep the real NSE replay blocked until exact written permission and primary data receipts are verified.
