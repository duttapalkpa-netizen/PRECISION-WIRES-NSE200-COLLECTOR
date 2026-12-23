# PRECISION-WIRES V11.3 — Research Verification 108, Part-18
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 Impact
Classification: LIMITED IMPLEMENTATION / OFFLINE-ONLY QA PREPARATION

Decision: PART18_IMPLEMENTATION_CHANGES_STAGED_ON_ISOLATED_RESEARCH_BRANCHES__OFFLINE_TESTS_NOT_RUN__INDEPENDENT_BYPASS_REVIEW_NOT_RUN__NSE_PERMISSION_BLOCKED

## 1. Authorization and boundaries
- User explicitly authorized the six enforcement-point permission-gate implementation, related permission register/evaluator/tests/offline workflow, isolated research branches only, ₹0, no NSE requests/download/scraping/endpoint probes/raw processing/backtest, no Main/Audit/Production branch changes, no merge/deployment/production integration, no workflow dispatch, and stop-on-FAIL/unexpected diff/security risk.
- G0 (written project-specific NSE data-use permission) remains BLOCKED_NOT_ESTABLISHED. User's code-change authorization is not NSE data permission.
- No workflow was dispatched. No data acquisition or market-data processing was performed.

## 2. Isolated branches created
- Main-derived: research/part18-main-permission-gate-20261223
- Audit-derived: research/part18-audit-permission-gate-20261223
- Backfill-derived: research/part18-backfill-permission-gate-20261223
- Existing Main, Audit and original backfill branches were not modified.

## 3. Implemented changes
- Main-derived branch: moved the requests import in collector/nse_download.py until after enforce_permission() returns. This ensures a default-DENY invocation exits before loading the optional HTTP dependency, output-directory creation, session creation or request bootstrap.
- Backfill-derived branch: applied the same lazy-import ordering to collector/nse_backfill_57.py. Its existing enforce_permission() call remains before argument parsing, output-directory creation, session setup and network activity.
- Main-derived branch: copied the existing 22-case offline permission test suite from the Part-17 isolated branch, retaining the corrected future-effective-date fixture and checkout-aware direct-collector test.
- Main-derived branch: added qa/part18_static_gate_check.py to statically check BLOCKED register state, absence of a production trust verifier, collector gate-before-requests ordering, and main workflow gate-before-acquisition ordering.
- Main-derived branch: added .github/workflows/part18_offline_permission_gate_tests.yml. It has a push-only trigger scoped to the Part-18 main-derived branch and only runs the offline permission test suite and static ordering check. It has no workflow_dispatch, NSE request, download, raw processing or backtest step.
- Existing workflow gate ordering was reviewed read-only: EP-1 main nse_collector workflow; EP-2 main prospective workflow; EP-3 audit prospective workflow; EP-4 57-session backfill workflow. Each existing master permission gate appears before its first acquisition step. No existing workflow was dispatched.
- Existing default permission register remains BLOCKED. Existing evaluator has no production approval verifier configured and therefore cannot turn an APPROVED text record into real-world ALLOW.

## 4. Commit evidence
- Main collector lazy-import commit: 5a5e03bd95c685774bd2852427c3634b0018d515.
- Backfill collector lazy-import commit: 0a771ed8a6e9eb04f4cfdddb5c64fce1a4d86e29.
- Part-17 test suite copied into Part-18 main-derived branch: 54c42962e73aef9cc6dd4ea8f2e1384d319b36f5.
- Static check added: 9da8a0a392054304be3e108b09d329e2a0f9dd04.
- Offline-only workflow added: d0aa0431f4b6066fff19d8992f30eec1fb257f99.
- Verified content blob SHAs: collector/nse_download.py 834b7dbdd744ffaf8f94bb0f21066058c0f7fed7; tests/test_permission_gate.py 750910a9a8e671409a6625edacd910adc1ae2161; qa/part18_static_gate_check.py fc8769a863e514b75c16547a2ff4dadc47fdd78b; .github/workflows/part18_offline_permission_gate_tests.yml 0fe082e22a05d15d3ca0e3dcdea506ff5d62e90d; collector/nse_backfill_57.py 4de22858cdff24e8d5a3a4c870911d017944c98f.
- These are Git blob SHAs, not SHA-256 file digests. Independent SHA-256 digest computation has not been completed and is not claimed.

## 5. Verification state
- Static source inspection of all four workflow gates and both direct collector guards: PASS for observed ordering.
- Part-17 Test 09 fixture correction retained: PASS by source inspection only; not rerun in Part-18.
- Part-17 Test 21 import-order defect addressed in both direct collectors: implementation staged; not executed.
- Part-18 offline test workflow run lookup for its commit returned no workflow runs. Tests are therefore NOT_RUN, not PASS.
- Independent bypass review: NOT_RUN. A separate reviewer must verify all workflow triggers, refs, call-sites, direct invocation paths, error/receipt handling and DENY-before-network/filesystem behavior.
- No formal test result or independent review is inferred from source inspection.

## 6. Stop / preserved invariants
- No FAIL occurred during Part-18 because no tests were executed. The previous Part-17 FAIL was not bypassed or rerun.
- No unexpected core-engine diff was introduced by the staged Part-18 changes. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12=672) and IPO-PLX V2 were not edited.
- No merge, PR merge, deployment, production integration, workflow dispatch/cancellation, NSE request, endpoint probe, raw file creation/processing, simulation/backtest, paid service, external contact or spend.
- ₹0 cost.

## 7. Final decision
PART18_PARTIAL__IMPLEMENTATION_STAGED_ON_ISOLATED_BRANCHES__OFFLINE_TESTS_NOT_RUN__INDEPENDENT_BYPASS_REVIEW_NOT_RUN__G0_NSE_PERMISSION_BLOCKED.
Do not merge or use these changes for production until the offline tests are executed safely and pass, independent bypass review passes, and a separate applicable written NSE permission instrument establishes G0 before any data acquisition/backtest.
