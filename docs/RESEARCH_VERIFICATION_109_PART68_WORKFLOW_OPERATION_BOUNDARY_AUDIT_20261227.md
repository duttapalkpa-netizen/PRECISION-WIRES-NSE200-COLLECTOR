# Research Verification 109 — Part-68 (27-Dec-2026): NSE workflow operation and authorization-boundary audit

## Preflight
- Master Continuity Ledger read first at base commit 32bfa38ae09b299afd498ac9826f3e6759aa437e; ledger blob 6ce93320c3e14dd41c5dd6049620dbab1a75c34f.
- Part-64 through Part-67 PASS evidence reused; no repeat of MII hashing, schema, permission lineage or test-fixture audit.
- New branch: research/part109-68-workflow-operation-boundary-audit-20261227.

## New static evidence
1. NSE collector workflow path reviewed: .github/workflows/nse_collector.yml (blob 9dc0adfc160752eda8e1e896c72d25bd885428f7). It invokes the permission gate once with operation=historical_collection and dataset=nse_cm_bhavcopy, then installs dependencies, downloads 200 sessions, runs Security Master acquisition, QA, a 100-session V11.3 walk-forward behavioural backtest, Engines A-E, IPO-PLX, context/live feed, diagnostics and final selection. This is a workflow-definition finding; workflow was not run.
2. Direct collector entrypoint reviewed: collector/nse_download.py (blob 21f826f4ee5ff401112b3c58f5f5a9216bf7d82f) independently calls enforce_permission before output directory creation/network. This direct entrypoint is fail-closed.
3. Security master entrypoint reviewed: collector/security_master.py (blob 044e39ceef4dbb05f9e7942514f59aa724efdf9a) has no local permission-gate call. It performs HTTP requests and writes data/reference/security_master.csv. It is called after the workflow-level gate in nse_collector.yml, but direct invocation is not independently gated.
4. Backtest boundary: nse_collector.yml places a 100-session walk-forward backtest after the single historical_collection gate; no distinct backtest authorization gate appears in this workflow. Part-67 established that request.operation is not matched to an authorized operation list. Thus, if a future record were ever accepted by the current gate for collection, the workflow would proceed to the backtest without a separate backtest-specific authorization check. Current live register is BLOCKED and production trust verifier absent, so this path currently DENYs at the first gate. This is a design-level exposure, not evidence that any run or backtest occurred.
5. .github/workflows/nse_57_backfill.yml (blob e8356ecd1fe43e858e1968a13443085c25d04d40) is registration-only with if:false; no backfill execution was performed.

## Decision / required remediation before any permission promotion
- Keep the live register BLOCKED. Do not broaden a collection approval into backtest permission.
- Before code changes, define explicit operation scopes from the issuer-authenticated instrument (e.g. manual/automated retrieval, local retention, validation, derived research, backtest/simulation, sharing) and require a separate gate immediately before every protected entrypoint. Each direct acquisition script must fail closed independently.
- Do not patch while the issuer instrument is absent; do not dispatch workflow or run backtest.

## Minimum cohort
SHUKRAPHAR -> SHUKRAMED / INE551C01044 / EQ; effective 2026-11-20. No new dated UDiFF CM Bhavcopy payload, receipt, SHA-256, populated row, MII cutoff or same-session activity established. Accepted PIT rows 0. Date-aligned PIT and historical per-session ISIN continuity BLOCKED; G0 BLOCKED.

## Status
- NEW PASS: workflow sequence and direct-entrypoint boundary static audit; backfill registration stub confirmation.
- BLOCKED: G0 permission; PIT; historical ISIN continuity; separate backtest operation authorization and per-entrypoint gate coverage.
- UNKNOWN: dated Bhavcopy payload/row/receipt/SHA; MII cutoff; same-session activity.
- NOT_DONE: runtime tests, CI, workflow dispatch, contact/submission, raw data acquisition, cohort admission, backtest.
- Backtest NOT_RUN_NO_AUTHORIZATION; spend ₹0.
- No download, endpoint probe, scraping, contact/submission, workflow dispatch, simulation, backtest, production edit, merge or spend.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A-E, CORE-672 (56x12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

Decision: PART68_WORKFLOW_SCOPE_AUDIT_PASS__SECURITY_MASTER_DIRECT_GATE_GAP__BACKTEST_LACKS_SEPARATE_OPERATION_GATE__G0_BLOCKED__PIT_BLOCKED__NO_DISPATCH_NO_DOWNLOAD_NO_BACKTEST_NO_SPEND
