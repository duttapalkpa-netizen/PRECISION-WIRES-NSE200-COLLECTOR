# PRECISION-WIRES V11.3 — Research Verification 107, Part-48
**Date:** 21-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — Fixed Rolling Backtest and Continuous Improvement Rule  
**Scope:** Implement a separate research-only fold/horizon eligibility helper and isolated PF01–PF12 regression suite. Production code, selector, Engines A–E, CORE-672 and workflows are explicitly out of scope.

## Decision
`PART48_RESEARCH_ONLY_PF01_PF12_IMPLEMENTED_AND_OFFLINE_UNIT_TESTS_PASS_14_OF_14__PRODUCTION_AND_WORKFLOWS_UNCHANGED`

## 1. Mandatory continuity preflight and reuse
- Re-read the current Master Continuity Ledger through Part-47, Part-47 report/QA, Part-46 PF01–PF12 specification, Part-43 strict cutoff contract, Part-44 mapping, Part-45/46 implementation boundary, Part-26 harness audit and Part-27 workflow isolation audit.
- Reused the existing eight `qa/test_forward_label_v2.py` tests and their helper without rewriting them; reused the existing Part-28 date guard and its tests by reference only.
- Reused existing 200-session/archive, Engine A–E, CORE-672 and accepted evidence; no rebuild or repeated research-data work.

## 2. Authorized implementation
Changes are confined to the research-only branch `research-only/part48-pf01-pf12`:
- Added `pipeline/fold_label_eligibility_research.py`, a pure research-only function for per-horizon eligibility and tri-state target classification.
- Added `qa/test_pf01_pf12_fold_eligibility.py`, with explicit PF01–PF12 assertions, one additional feature-vintage cutoff assertion, and an in-process network-denial sentinel self-test.
- The helper requires exactly H=1/3/5 expected sessions, one validated observation per expected session, strict `label_end_session < fold_cutoff`, timezone-aware availability timestamps no later than the explicit fold cutoff timestamp, and feature/source-vintage timestamps no later than that cutoff.
- Censored, incomplete, post-cutoff and unknown-availability states preserve `target=None`; only `MATURED_VALID` yields a numeric 0/1 target.
- Observations outside the exact expected-session set are ignored, so a post-cutoff future-row mutation does not change a closed fold label.
- Synthetic observations exist only inside unit tests. They are not research rows, backtest inputs, training data, market evidence or performance denominators.

## 3. PF01–PF12 test results
Command: `python -m unittest discover -s qa -p "test_pf01_pf12_fold_eligibility.py" -v`  
Runtime: Python 3.13.5  
Result: **14 tests run; 14 passed; 0 failures; 0 errors; exit code 0.**  
Runtime: 0.012 seconds.

| Test | Verified behavior | Result |
|---|---|---|
| PF01 | Zero future observations remain IMMATURE/null, not numeric zero | PASS |
| PF02 | H+3 with one of three sessions remains null | PASS |
| PF03 | H+3 with two of three sessions remains null | PASS |
| PF04 | H+5 with one to four of five sessions remains null | PASS |
| PF05 | Exactly H valid sessions can mature | PASS |
| PF06 | Missing middle session is not compressed | PASS |
| PF07 | Matured below-threshold outcome is valid 0 | PASS |
| PF08 | Matured at/above-threshold outcome is valid 1 | PASS |
| PF09 | H+1/H+3/H+5 use independent maturity masks | PASS |
| PF10 | Label endpoint equal to fold cutoff is excluded | PASS |
| PF11 | Post-cutoff and unknown publication timestamps are ineligible | PASS |
| PF12 | Post-cutoff future-row mutation does not alter current fold label | PASS |
| Extra | Feature/source vintage after exact cutoff timestamp is excluded | PASS |
| Extra | Network-denial sentinels for socket, urllib and optional requests are active | PASS |

## 4. Network and execution boundary
- PF suite executed locally with deterministic synthetic fixtures; no network data, NSE endpoint, GitHub API or workflow was called by the test code.
- The in-process socket/urllib/optional requests denial sentinels were directly invoked and raised as expected.
- No GitHub Actions workflow was dispatched. Part-27's unsafe prospective-watchlist and main collector workflows were not used.
- This run is a local unit-test result, not a GitHub Actions run or a proof of OS-level network namespace isolation.

## 5. Non-actions and unchanged production boundary
- No changes to `pipeline/walk_forward_backtest.py`, production `future_outcomes()`, fold calibration, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E or IPO-PLX.
- No workflow YAML, CI configuration, secrets, permissions, branch protection or deployment changed.
- No workflow dispatch, merge to main, NSE request/download, collector invocation, dataset rebuild, backtest, candidate release, external contact or spend.
- Fixed Rolling Backtest remains BLOCKED / NOT RUN. PIT membership/ISIN continuity remains BLOCKED. NSE downstream simulation-use permission remains UNRESOLVED / HARD GATE. No 2%–20% performance or accuracy claim is made.
- ₹0; UNKNOWN is neither PASS nor FAIL.

## 6. GitHub branch read-back
- Branch: `research-only/part48-pf01-pf12`
- Base commit (main at preflight): `00774d54ca1ff1a0724c47c3b4e4324ce39b6f3a`
- Research helper creation commit: `fd56ff4879e5b0d9e2edd7e829f2e5b5c888b5ac`
- PF test creation commit: `9c61765945d57f9d4554a24b7d38626cb8cf2b90`
- Exact-cutoff timestamp helper refinement commit: `6446560845d692e54560c67f4f019ab49e901500`
- Exact-cutoff timestamp test refinement commit: `ff3adb3c17734d8d7fec472d5df985336d4d78f4`
- This report and QA are committed to the same research-only branch and read back after creation.

## 7. Next gate
The research-only helper and PF regression suite are implemented and pass locally. They do **not** prove the production fold path is fixed, because production was intentionally untouched. Next work should be a separate static/isolated comparison of the research helper contract against production fold behavior, followed by a separate production-change authorization if an actual fix is desired. Do not dispatch workflows or run the Fixed Rolling Backtest while PIT/ISIN and NSE downstream-use permission gates remain blocked.
