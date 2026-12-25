# PRECISION-WIRES V11.3 — Research Verification 108, Part-7
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Independent static coverage audit of Master Fail-Closed Permission Gate

Decision: PART7_STATIC_AUDIT_CONFIRMS_ALL_FOUR_NSE_EXECUTION_SURFACES_AND_TWO_DIRECT_COLLECTOR_ENTRYPOINTS_LACK_A_EVIDENCED_MASTER_PERMISSION_GATE__SYSTEM_REMAINS_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched the current main-branch Master Continuity Acceptance Ledger; blob SHA: 1272a6f6b18228bc3166d2977fa1ee91694c2423.
- Read the controlling Research Verification 108 Part-6 design report; blob SHA: 6f6d81dfc741626eceff7d26db4b349e2183eece.
- Reused the Part-3 permission decision and Part-4/Part-5 execution-surface findings already recorded in the ledger. The Part-6 design and its accepted findings were not recreated.
- Targeted Library search was performed for the Part-6/Part-5 records and permission-control context. It did not surface a new exact project permission instrument or a new original NSE permission artifact. Earlier broad Library searches were not repeated.

## 2. Scope and method
Documentation-only, read-only static inspection of the current GitHub YAML and Python source at exact repository paths/refs. No workflow execution, dispatch, cancellation, test, network request to NSE, download, raw-data processing, code edit, branch edit, production change, or external contact was performed.
This audit tests whether the Part-6 proposed master control is already evidenced in every configured route. It does not implement the control and does not grant legal/data-use permission.

## 3. Exact source identities inspected
| Surface | Repository path | Ref | Blob SHA |
|---|---|---|---|
| Default collector workflow | .github/workflows/nse_collector.yml | main | f1b87584fd2b859c7b0e57f60804f0ab0b47a423 |
| Default prospective workflow | .github/workflows/prospective_watchlist_tracking.yml | main | 850b7c266bfa29e01f70722dbf342988730fc351 |
| Audit-branch prospective workflow | .github/workflows/prospective_watchlist_tracking.yml | audit/prospective-selector-tracking | b0baec361494d502dbb59a5c876898a1d013b916 |
| 57-session backfill workflow | .github/workflows/nse_57_backfill.yml | research/nse-57-session-backfill | 85a848eb0f2b97503249ad01a67c048d3da33bdd |
| Main backfill registration stub | .github/workflows/nse_57_backfill.yml | main | e8356ecd1fe43e858e1968a13443085c25d04d40 |
| Main collector entrypoint | collector/nse_download.py | main | 1450b0ad5f577187c426f4be42cf9e65fce1d816 |
| 57-session collector entrypoint | collector/nse_backfill_57.py | research/nse-57-session-backfill | a5f5bcdb051bff1abba50bcf262961c8514e872a |

## 4. Static findings
### A. Default-branch collector
The main workflow declares workflow_dispatch, push-to-main and weekday schedule triggers. It invokes collector/nse_download.py --sessions 200 and then builds data, validates it, runs a walk-forward backtest, Engine A–E pipeline, IPO-PLX, Macro/Geo collection and final selection. No master permission-register evaluation or pre-network fail-closed gate is visible before acquisition. Status: CONFIGURED_EXECUTION_PATH_VERIFIED; PERMISSION_GATE_NOT_EVIDENCED; actual runtime enablement/execution UNKNOWN.

### B. Default-branch prospective workflow
The main workflow declares workflow_dispatch, weekday schedule and push on the audit branch. It checks out audit/prospective-selector-tracking, then runs tests, directly acquires 200 NSE sessions and executes historical and prospective research steps. No master permission gate is visible before the acquisition step. Its main-branch YAML is the operative scheduled definition (Part-5's already-recorded GitHub schedule rule); actual scheduled/manual execution state was not queried in this audit. Status: CONFIGURED_EXECUTION_PATH_VERIFIED; PERMISSION_GATE_NOT_EVIDENCED; runtime UNKNOWN.

### C. Audit-branch prospective workflow
The audit-branch YAML has workflow_dispatch and a schedule declaration, no push trigger, and a 10-minute timeout. It nevertheless includes direct 200-session NSE acquisition followed by research processing, without an evidenced permission gate. The branch-specific workflow_dispatch is an independent entry surface. The schedule declaration in a non-default branch is not treated as proof of a live scheduled run. Status: CONFIGURED_MANUAL_PATH_VERIFIED; PERMISSION_GATE_NOT_EVIDENCED; actual dispatch UNKNOWN.

### D. 57-session backfill branch
The research/nse-57-session-backfill workflow exposes workflow_dispatch and runs collector/nse_backfill_57.py. The script directly requests NSE archive URLs, validates and writes raw CSV files, and records retrieval metadata and hashes. No master permission-register check is visible before network access. The main-branch registration stub has jobs.registration_only if:false, but that only disables the main-branch stub; it does not gate the separately configured research branch. Status: CONFIGURED_MANUAL_PATH_VERIFIED; PERMISSION_GATE_NOT_EVIDENCED; actual dispatch UNKNOWN.

### E. Direct collector invocation
The main collector entrypoint itself contains direct HTTP requests to NSE archive endpoints and has no visible authoritative permission check before those requests. The 57-session backfill entrypoint likewise creates a requests.Session and directly calls NSE archive URLs without a master permission decision. Therefore workflow-only gating would be insufficient: direct script invocation is a separate bypass class. This is a static source finding, not evidence that either script was executed during this audit.

## 5. Consolidated acceptance matrix
| Acceptance criterion | Result |
|---|---|
| All four Part-6 execution surfaces re-identified | PASS |
| Exact workflow refs and blob identities recorded | PASS |
| Direct collector entrypoints inspected | PASS |
| Master permission gate evidenced before every NSE network path | FAIL / NOT IMPLEMENTED |
| Main-branch disabled backfill stub incorrectly treated as global gate | REJECTED |
| Actual workflow enabled/queued/running state | UNKNOWN (not queried) |
| Project-specific written NSE permission | BLOCKED / NOT ESTABLISHED |
| Collection / backtest authorized | NO — BLOCKED |
| Code/workflow remediation | NOT_DONE — requires separate explicit authorization |
| Engine A–E / CORE-672 / production selector changes | NONE |

## 6. Root cause and required remediation boundary
The Part-6 architecture is a design proposal only. The repository source inspected here still contains configured acquisition routes without an evidenced central permission gate at workflow and collector entrypoints. A complete technical remediation must cover:
1. the main collector workflow;
2. the main prospective workflow and its audit-branch checkout;
3. audit-branch prospective workflow_dispatch;
4. research/nse-57-session-backfill workflow_dispatch; and
5. both direct collector entrypoints.
A gate on only the main workflow or only the main-branch backfill stub cannot satisfy coverage. Any implementation, branch/workflow edit, or offline test execution remains outside this documentation-only authorization and requires separate explicit user authorization. Even after technical remediation, NSE acquisition and simulation/backtesting remain BLOCKED until applicable project-specific written permission is evidenced.

## 7. Current research status carried forward
- NSE permission / intended-use gate: BLOCKED / NOT ESTABLISHED.
- Durable fail-closed implementation: NOT_IMPLEMENTED.
- Accepted full-universe PIT rows: 0.
- Full PIT Decision Ledger: BLOCKED_NOT_BUILT.
- V11.4: BLOCKED_NOT_ADMISSIBLE.
- Fixed Rolling Backtest: BLOCKED_NOT_RUN.
- Prospective 2%-20% accuracy: UNKNOWN_NOT_ACCEPTED.
- No stock candidate is promoted by this audit.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56 × 12), Engines A–E and IPO-PLX V2.0 remain unchanged.

## 8. Next admissible task
Prepare a narrowly scoped, reviewable remediation specification mapping one authoritative permission decision to all six enforcement points above (four workflow surfaces plus two direct collector entrypoints, with the main prospective workflow's checkout relationship explicitly covered). Do not implement, test, dispatch, acquire NSE data or backtest until separate authorization and applicable written permission are both established.

## 9. Invariants
INR 0; official/free sources only; no paid APIs/licences; no external contact/application; no NSE download, scraping, endpoint probe or raw processing; no synthetic data, guessed mappings, fabricated receipts/timestamps, forward-fill or look-ahead; no workflow dispatch/cancellation; no code/branch/workflow/production/ranking change; no Engine A–E or CORE-672 rebuild. UNKNOWN is neither PASS nor FAIL.

Final decision: PART-7 STATIC AUDIT DOCUMENTED. Permission remains unresolved; all NSE collection and simulation/backtesting remain BLOCKED.
