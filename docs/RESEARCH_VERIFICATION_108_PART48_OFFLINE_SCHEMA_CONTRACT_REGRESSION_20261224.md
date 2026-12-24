# PRECISION-WIRES V11.3 — Research Verification 108, Part-48
**Date:** 24-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 Impact  
**Scope:** Bounded offline schema-contract regression suite for Part-47 static PASS contracts. Synthetic fixtures only.  
**Decision:** PART48_REGRESSION_SUITE_AUTHORED_AND_STATICALLY_REVIEWED__RUNTIME_EXECUTION_BLOCKED_BY_UNAVAILABLE_LOCAL_SOURCE_CHECKOUT__NO_TEST_PASS_CLAIM

## 1. Continuity preflight
- Re-read main continuity ledger; blob SHA-1 2e97705ade56d8f0ba1cba3c86c46711b7291153. It still ends at Research Verification 108 Part-31. Parts 32–47 are not appended to that main ledger; synchronization remains an explicit issue, not silently repaired.
- Re-read Part-47 inventory report on research/part47-downstream-consumer-inventory; blob SHA-1 5f62e9b8bcef5fd0b73a61a4c20a415fd718f86e.
- Part-47 core contract boundaries reused: prospective picks to tracker, official session calendar + hash manifest, maturity/UNKNOWN handling, and required source fields for hidden-winner and selector experiment consumers.
- Created isolated branch research/part48-offline-schema-regression from the Part-47 branch. No main-branch changes.

## 2. Regression suite added
Added qa/test_part48_schema_contracts.py with 14 offline tests using temporary directories and tiny synthetic rows:
1. Required picks columns fail closed.
2. Required prices columns fail closed.
3. Unsupported selector cannot silently pass.
4. Duplicate pick key rejected.
5. Missing manifest provenance rejected.
6. Duplicate calendar dates rejected.
7. Unsorted calendar dates rejected.
8. Missing expected horizon rows remain not-matured, with null outcome and no false hit.
9. Invalid future HIGH_PRICE raises/blocking error, not a miss.
10. Completed horizon hit flags use the specified thresholds.
11. Tracker output preserves unique key, source SHA-256 and maturity fields.
12. Hidden-winner consumer required source fields and unresolved prospective label are present.
13. Selector experiment required source fields and exploratory caveat are present.
14. Prospective tracker contract uses cutoff/session-derived future horizons and label-free input fields.

The tests use no real stock symbols as observations, no real market data, no network, and no Actions dispatch. Fixture dates and prices are synthetic software-test inputs only, not research evidence.

## 3. Pinned audited consumer source snapshots
To make the test branch self-contained, copied the exact Part-47 audited source blobs into the isolated branch without changing their content:
- prospective_watchlist_tracker.py: source blob SHA-1 d211c32d2781c3523a78d5c8b53faa1993c5a0a8; Part-48 read-back blob SHA-1 identical.
- pipeline/hidden_winner_watchlist.py: source blob SHA-1 13b2e3df3630602fc47828fcdee61c675c382cde; Part-48 read-back blob SHA-1 identical.
- pipeline/watchlist_selector_experiment.py: source blob SHA-1 6711e7fe6bac90c6e9865ad3cff6d64138256c1d; Part-48 read-back blob SHA-1 identical.
These are test-branch snapshots only; no production behavior or selector logic was changed.

## 4. Execution status and limitation
- Attempted a shallow local checkout of the isolated GitHub branch to execute the suite. The runtime could not resolve github.com (DNS/network unavailable); checkout failed before any test command could run.
- Therefore the 14 tests are AUTHORED and STATICALLY REVIEWED, but their runtime status is NOT_RUN / UNKNOWN. No Python unittest or pytest PASS is claimed.
- No GitHub Actions workflow was dispatched, because Part-47 explicitly prohibited workflow execution for this bounded Part-48 scope.
- Exact test command for a network-enabled local checkout: python -m unittest qa.test_part48_schema_contracts -v
- The existing Part-47 compatibility matrix remains: workflow branch drift FAIL; walk-forward denominator adapter integration FAIL/NOT_INTEGRATED; external consumer coverage UNKNOWN; CSV/JSON/Markdown parity NOT_RUN.

## 5. Acceptance matrix
| Check | Result |
|---|---|
| 14 test cases authored | PASS |
| Source snapshots match Part-47 audited blobs | PASS |
| Test scope limited to temp synthetic fixtures | PASS |
| Required columns / duplicate / selector fail-closed cases covered | STATIC PASS |
| Calendar provenance, duplicate and order cases covered | STATIC PASS |
| Horizon maturity / UNKNOWN vs miss cases covered | STATIC PASS |
| Hidden-winner and experiment consumer required fields covered | STATIC PASS |
| Local Python test execution | NOT_RUN — local checkout blocked by DNS |
| GitHub Actions execution | NOT_RUN — explicitly out of scope |
| Production/selector behavior modified | NO |
| End-to-end alert or report parity | UNKNOWN / NOT TESTED |

## 6. Next mandatory action
Part-49: once an approved local/offline checkout environment is available, execute the exact Part-48 unittest command without network access, record interpreter/dependency versions and test stdout/exit code, fix only test defects (not production logic), then independently review CSV/JSON report serialization parity with isolated fixtures. If the test run cannot be performed before the deadline, retain NOT_RUN and do not mark Part-48 runtime acceptance PASS.

## 7. Safety and invariants
- ₹0 cost; no paid API, network fetch, NSE download, source permission request, external alert delivery or Actions dispatch.
- No main-branch write, merge, deployment or production modification.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged.
- No synthetic values treated as market observations, no forward-fill, guessed mappings, fabricated timestamps or look-ahead.
