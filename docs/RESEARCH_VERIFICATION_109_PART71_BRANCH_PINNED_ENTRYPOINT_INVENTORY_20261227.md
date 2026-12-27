# Research Verification 109 — Part-71 (27-Dec-2026)
## Branch-pinned NSE acquisition entrypoint inventory

Priority: 100/100 — static, evidence-first, permission-independent review.
Decision: PART71_KNOWN_NSE_EXECUTION_SURFACES_STATIC_INVENTORY_PASS__DIRECT_SECURITY_MASTER_LIVE_AND_CONTEXT_GATES_MISSING__OPERATION_SCOPE_AND_BACKTEST_GATE_BLOCKED__REPO_WIDE_ALL_BRANCH_EXHAUSTIVENESS_NOT_PROVEN__NO_RUNTIME_ACTION

## 1. Continuity preflight
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
- Branch: research/part109-70-protected-entrypoint-inventory-20261227
- Part-70 ledger commit: 152029733851127a98d611e5125582dba941a470
- Part-70 ledger blob read-back: b9bad20ebd6b141f3364900586f16b3848b86108
- Part-70 report blob: 42b7635cea9b8bcc9f402d5127630605fbd8aeee
- Part-70 QA blob: c429a24d27867ec0a0a41fee920a6b572c0e31cd
- Reused Part-64–70 PASS evidence; did not repeat prior MII hashing, Bhavcopy schema work, cohort searches, or bounded enforce_permission search.
- Four previously identified NSE acquisition workflow surfaces were inspected at their exact refs: main, audit/prospective-selector-tracking, research/nse-57-session-backfill, and the current Part-70 research branch.
- GitHub branch-name search also surfaced 12 Part-109 research branches; this review does not claim a byte-for-byte static audit of every repository branch or every historical one-off script.

## 2. Workflow surface inventory

| ID | Workflow ref / path | Blob SHA | Trigger and gate finding |
|---|---|---|---|
| WF-1 | main: .github/workflows/nse_collector.yml | 9dc0adfc160752eda8e1e896c72d25bd885428f7 | workflow_dispatch, push to main, weekday schedule. Master permission gate precedes collector acquisition. Gate is collection-scoped; no separate backtest authorization step. |
| WF-2 | main: .github/workflows/prospective_watchlist_tracking.yml | 01c738873881e49a2701e5c2d0417cb37cf44d40 | workflow_dispatch, weekday schedule, push on audit branch. Checks out main gate source, gates, then checks out audit branch. Workflow-level gate present; later direct calls remain independently relevant. |
| WF-3 | audit/prospective-selector-tracking: .github/workflows/prospective_watchlist_tracking.yml | 2b841ac3939503ae726de5b694d956ee4f0e0f06 | workflow_dispatch and weekday schedule; audit branch checkout then fail-closed gate before acquisition. |
| WF-4 | research/nse-57-session-backfill: .github/workflows/nse_57_backfill.yml | 0f627b2d67cd9d20fa7446923b3807dc708c8e95 | workflow_dispatch; separate historical backfill gate before collector. Main-branch registration stub is not the actual backfill workflow. |
| WF-5 | Part-70 branch: .github/workflows/nse_collector.yml | 9dc0adfc160752eda8e1e896c72d25bd885428f7 | Same content/blob as main; reviewed at the Part-70 branch pin. |

The four distinct operational workflow definitions above (WF-1/WF-2/WF-3/WF-4) are identified. WF-5 is the Part-70 branch pin of the same nse_collector content, not an additional workflow.

## 3. Direct NSE-related Python entrypoints

| Entry point | Blob SHA | Static finding | Classification |
|---|---|---|---|
| collector/nse_download.py | 21f826f4ee5ff401112b3c58f5f5a9216bf7d82f | Calls enforce_permission before output-directory creation, session creation, bootstrap and NSE requests. | DIRECT GUARD PRESENT; current register/verifier still DENY. |
| collector/nse_backfill_57.py (research/nse-57-session-backfill) | 4de22858cdff24e8d5a3a4c870911d017944c98f | Calls enforce_permission before requests import, output directory, session and network. | DIRECT GUARD PRESENT; current register/verifier still DENY. |
| collector/security_master.py | 044e39ceef4dbb05f9e7942514f59aa724efdf9a | Direct requests to NSE equity-master URLs and writes security_master.csv; no local gate. | DIRECT GATE MISSING — BLOCKED. |
| collector/live_1m.py | bec7bdce7debca60815fd9669b4ba5f1391c55c4 | Direct NSE marketStatus, quote-equity and chart-databyindex requests; creates data/live at module import; no local gate. | DIRECT GATE MISSING — BLOCKED. |
| collector/context_data.py | f38e17979774d1439eea79e4dc7728ba92a790d1 | Direct NSE FII/FPI-DII, marketStatus and allIndices requests; also separate GDELT/Google News requests; creates data/context at module import; no local gate. | NSE SUBPATH DIRECT GATE MISSING — BLOCKED. |

## 4. Local-processing and backtest boundary
- collector/build_200_sessions.py (blob a5677a5f3d8a32f20e2e97a6593269f1127eb1d8) reads local raw CSVs and builds normalized local outputs; no direct NSE network acquisition was identified in the inspected source.
- pipeline/walk_forward_backtest.py (blob d085f7a2d35a88b4c4eaba65144a429a06961b09) computes local historical outcomes; no direct NSE network acquisition was identified. A distinct backtest authorization gate is absent from the inspected workflow sequence and direct script.
- QA/calendar/strict-validation sources surfaced by indexed NSE-string search are treated as validators/documentation, not acquisition entrypoints, unless a separate network call path is evidenced.

## 5. Shared permission-gate integrity and operation scope
- collector/permission_gate.py blob bda0de29fe6f2b7f46179b107ce29ac2a41d8e92.
- Permission register blob ef9df10bd657a27adca5735e6e30a6572a2a5881; decision BLOCKED, issuer/instrument/entity/dates/scopes absent, approval provenance UNVERIFIED.
- Production evaluator deliberately has no configured approval_verifier; evaluate_permission therefore DENYs even a text record claiming APPROVED.
- The evaluator validates datasets, purpose, retrieval mode, workflow ref, checkout ref and entrypoint, but does not validate request.operation against an issuer-authorized operation allow-list. Operation-scope enforcement remains BLOCKED.
- Workflow-level gating is not a substitute for direct guards on security_master.py, live_1m.py or the NSE segments of context_data.py.
- Backtest remains a separate authorization domain; historical_collection permission must not implicitly authorize a backtest.

## 6. Result and safety boundary
- PASS: branch-pinned static inventory of the four known operational NSE workflow surfaces and five direct NSE-related collector entrypoints completed; exact source blob identities recorded.
- BLOCKED: Security Master direct gate; live feed direct gate; NSE context-data direct gate; operation allow-list; separate backtest gate; G0 issuer permission; PIT membership and historical ISIN continuity.
- UNKNOWN: repository-wide exhaustive coverage across every historical branch, every indirect alias/wrapper, and all shell/JS or scheduled invocation routes. No all-branch completeness claim is made.
- PIT accepted rows remain 0. Minimum cohort remains SHUKRAPHAR → SHUKRAMED / INE551C01044 / EQ, effective 2026-11-20; dated UDiFF payload/receipt/SHA/populated row, MII cutoff semantics and same-session activity remain UNKNOWN.
- No source code was edited. No tests, runtime checks, CI, workflow dispatch, endpoint probes, external contact, downloads, simulations, backtests, production edits, merges or spend occurred. Spend ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR remain unchanged. UNKNOWN is neither PASS nor FAIL.

## 7. Next admissible work
Do not patch or execute without a separate explicit user authorization naming exact files and permitting offline tests. First close the permission-independent inventory boundary by reviewing any additional branch-specific NSE workflow/script surfaced by branch enumeration; then, only with separate code-change authorization, add direct fail-closed guards and an independent backtest gate. Actual NSE data use/backtest still requires issuer-authenticated scope evidence and G0 approval.

Decision: PART71_KNOWN_NSE_EXECUTION_SURFACES_STATIC_INVENTORY_PASS__DIRECT_SECURITY_MASTER_LIVE_AND_CONTEXT_GATES_MISSING__OPERATION_SCOPE_AND_BACKTEST_GATE_BLOCKED__REPO_WIDE_ALL_BRANCH_EXHAUSTIVENESS_NOT_PROVEN__NO_RUNTIME_ACTION
