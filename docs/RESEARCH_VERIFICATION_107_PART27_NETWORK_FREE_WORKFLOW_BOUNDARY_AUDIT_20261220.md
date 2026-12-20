# PRECISION-WIRES V11.3 — Research Verification 107, Part-27
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 97/100  
**Scope:** Read-only audit of existing GitHub Actions workflows to identify whether the Part-14 fail-closed tests can be executed without triggering NSE collection, backtesting, production engines or write operations.

## Decision
`PART27_UDIFF_TEST_WORKFLOW_ISOLATED_READ_ONLY__PROSPECTIVE_AND_MAIN_COLLECTOR_WORKFLOWS_UNSAFE_FOR_TEST_ONLY_EXECUTION__NO_DISPATCH`

## 1. Mandatory preflight
- Re-fetched current Master Continuity Ledger (blob `61bbd012699ebc045f73a34688229ca800755e91`), Part-26 report (blob `249b8a3051ea2310f1d0c325263482edd490bb6c`) and QA (blob `77f39a9665dd8d2a3da58a2476746edbb237dc6d`), plus Part-14 design/QA.
- Reused Part-26's inventory and Part-14's authorization boundary; no test or data work repeated.
- Inspected current workflow YAML blobs listed below; no workflow was dispatched.

## 2. Workflow boundary findings

### A. Dedicated UDiFF validator workflow — narrow and isolated
File: `.github/workflows/nse_udiff_validator_tests.yml`  
Blob: `118a3abe914cdd30ea374ea242e53775773f79a6`
- Triggers: push on main for validator/test/workflow paths; manual workflow_dispatch.
- Permissions: `contents: read`.
- Job timeout: 3 minutes.
- Steps: checkout, Python 3.12 setup, run only `python -m unittest discover -s tests/research -p "test_nse_udiff_strict_validate.py" -v`.
- No pip install, collector, NSE request, backtest, production engine, artifact write or repository push step is present in this workflow's YAML.
- This is a narrow existing test route for the strict UDiFF validator only. It does not execute the Part-28 raw DATE1 guard tests or the full Part-14 36-case suite. Workflow configuration alone is not proof of runtime network isolation.

### B. Prospective watchlist workflow — NOT SAFE for test-only dispatch
File: `.github/workflows/prospective_watchlist_tracking.yml`  
Blob: `850b7c266bfa29e01f70722dbf342988730fc351`
- Permissions include `contents: write`; timeout 120 minutes; checks out audit branch with full history.
- It runs QA tests, then explicitly runs `collector/nse_download.py --sessions 200`, dataset build/QA, walk-forward backtest and multiple retrospective selector audits.
- It later persists/pushes the prospective ledger to the audit branch.
- Therefore, dispatching this workflow merely to run unit tests would also initiate NSE collection and backtest stages. It is excluded as a test-only route.

### C. Main NSE collector workflow — NOT SAFE for test-only dispatch
File: `.github/workflows/nse_collector.yml`  
Blob: `f1b87584fd2b859c7b0e57f60804f0ab0b47a423`
- Triggers include workflow_dispatch, main-branch push and weekday schedule.
- It installs dependencies, collects 200 NSE sessions, builds data, runs QA and walk-forward, Engines A–E, IPO-PLX, context collectors, diagnostics and final selection.
- It is explicitly not a network-free test harness and must not be dispatched for Part-14 tests.

## 3. Test-route mapping

| Test family | Existing isolated workflow found? | Finding |
|---|---|---|
| Strict UDiFF validator | Yes | Dedicated narrow workflow; no Part-14 authorization to dispatch was inferred |
| Part-28 raw DATE1 guard | Not found in bounded workflow search | No dedicated isolated workflow verified |
| Forward-label-v2 helper | Existing tests are in qa; no dedicated isolated workflow verified | Do not use prospective workflow |
| Unified Part-14 36-case suite | No | Not implemented / no isolated workflow |
| Network sentinels + full release gate | No | Not verified |

## 4. Safe next implementation design (not implemented)
- If separately authorized, add a new dedicated, read-only workflow with explicit path filters, Python 3.12, short timeout, no pip/network installation, no collector/backtest/production imports, no write permission, no branch push, and only deterministic offline test commands.
- The workflow should run the isolated Part-28 guard, strict UDiFF validator and research-only forward-label tests separately, then the unified Part-14 suite only after it exists.
- Include a network-denial self-test that blocks requests, urllib and socket access inside the test process; workflow YAML alone cannot prove this property.
- Upload only test logs/QA JSON as an artifact if authorized; do not persist market data or mutate research ledgers from the test job.
- Pin Python/dependencies and record command, counts, exit status and artifact hashes. Keep test fixtures clearly synthetic and excluded from market denominators.
- Never reuse either unsafe workflow above for test-only execution.

## 5. Authorization and stop conditions
- Part-14 requires separate explicit authorization before code edits, project test execution or workflow dispatch. The current instruction was treated as authorization for this read-only workflow audit only.
- No workflow dispatch, test execution, source edit, workflow edit, collector invocation, NSE request/download, raw processing, backtest, merge/deployment, external contact or spend occurred.
- NSE downstream simulation-use permission remains unresolved. This audit does not authorize any use of NSE content for simulation/backtesting.

## 6. Acceptance status
| Gate | Status |
|---|---|
| Workflow YAML read-back | PASS |
| Dedicated UDiFF workflow scope | ISOLATED CONFIGURATION; runtime not run |
| Part-28 isolated workflow | NOT VERIFIED |
| Forward-label isolated workflow | NOT VERIFIED |
| Unified Part-14 suite | NOT IMPLEMENTED |
| Network isolation proof | NOT VERIFIED |
| Part-13 production fail-open defects | OPEN / NOT FIXED |
| January raw originals | 0/30 EVIDENCED |
| PIT MII + SYMBOL/SERIES/ISIN | UNKNOWN |
| NSE simulation-use permission | UNRESOLVED / BLOCKED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| Prospective 2%–20% performance | UNKNOWN / NOT ACCEPTED |

## Invariants
₹0; no paid sources; no external contact; no synthetic market rows, fabricated timestamps, guessed mappings, forward-fill or date relabelling. UNKNOWN is neither PASS nor FAIL. Engines A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
