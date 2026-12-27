# Research Verification 109 — Part-70 (27-Dec-2026): protected entrypoint inventory and permission-boundary gap register

## Preflight
- Master Continuity Ledger fetched first at Part-69 commit dca25d3f5c0b27375ecf2f4fe107f28d739549a0; exact ledger blob 91c26a9a3d9a0994426f00fed6e4e869f96a1cbf.
- Part-64–69 PASS evidence reused. No repeated MII hashing, Bhavcopy schema, cohort search, permission lineage or Part-69 blueprint.
- Current ledger states G0 BLOCKED, dated UDiFF CM Bhavcopy row/receipt/SHA UNKNOWN, PIT BLOCKED, accepted PIT rows 0.

## New bounded inventory
- GitHub repository code-search query `enforce_permission` returned only two code matches in its indexed/default-branch result set: collector/permission_gate.py and collector/nse_download.py. This is a search-result inventory, not a complete branch-wide proof; GitHub code search returned historical file refs and may not index the Part-69 research branch.
- Prior exact Part-68 source read establishes collector/security_master.py has no local permission-gate call and performs HTTP/file writes. Part-68 workflow review establishes nse_collector.yml has a single collection gate before later Security Master and backtest stages.
- New cross-check: no third enforce_permission call site surfaced in the bounded code-search results. This does not prove there are no alternate wrappers, aliases, direct HTTP entrypoints, shell commands or workflow-level routes. Full inventory remains NOT_PROVEN.
- Search results also surfaced context_data.py requests.get calls to GDELT endpoints; these are non-NSE context sources and are not treated as NSE permission bypasses in this Part. Other urlopen hits were IMF/BCB/BCEAO research scripts; no claim that these are NSE acquisition paths.

## New PASS / limitations
- NEW PASS: bounded repository code-search result inventory recorded; the two indexed permission-gate call sites are identified.
- NOT_PROVEN: exhaustive protected-entrypoint inventory across all branches, workflows, Python/CLI scripts, shell/JS wrappers, scheduled tasks and indirect helper imports.
- No source file was edited. No test, CI or workflow was run. No network request was made by the project.

## High-impact blockers
1. G0 remains BLOCKED: live permission register is unapproved and issuer provenance UNVERIFIED. No external contact or application was made.
2. Per-entrypoint enforcement remains BLOCKED: Security Master direct invocation is not locally gated; workflow-level gate is not a substitute.
3. Operation authorization remains BLOCKED: request.operation is not matched to an issuer-authorized operation list; current production verifier absent => DENY.
4. Backtest remains separately unauthorized; no backtest execution.
5. PIT remains BLOCKED; accepted PIT rows 0; historical per-session ISIN continuity BLOCKED.

## Minimum cohort
SHUKRAPHAR → SHUKRAMED / INE551C01044 / EQ; effective 2026-11-20.
- Reused PASS: retained UDiFF Bhavcopy schema identifies CM ISIN field; four retained MII byte/SHA integrity anchors from prior accepted work.
- UNKNOWN: dated UDiFF CM Bhavcopy payload, receipt, SHA-256, populated cohort row, MII cutoff semantics and same-session activity.
- No raw NSE data acquisition or PIT admission performed.

## Required next gate (design recommendation only)
Before any code patch or data action, obtain an issuer-authenticated instrument and explicit user authorization for any external contact. Then perform a complete branch-pinned static inventory of all NSE data paths and workflow stages, classify each operation, and implement only the exact issuer-authorized operation/entrypoint scopes. Add a distinct backtest gate. Keep default DENY. Do not use a broad repository-wide permission grant.

## Status
- NEW PASS: bounded code-search inventory only.
- BLOCKED: G0, PIT, historical ISIN continuity, direct Security Master gate, operation-scope enforcement, separate backtest gate.
- UNKNOWN: dated Bhavcopy bytes/receipt/SHA/row; MII cutoff; same-session activity.
- NOT_DONE: exhaustive branch-pinned inventory, code changes, runtime tests, CI, workflow dispatch, NSE contact/submission, raw acquisition, cohort admission and backtest.
- Backtest NOT_RUN_NO_AUTHORIZATION; spend ₹0.
- No download, endpoint probe, contact/submission, test, workflow dispatch, simulation, backtest, production edit, merge or spend.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

Decision: PART70_BOUNDED_PERMISSION_CALLSITE_SEARCH_PASS__EXHAUSTIVE_ENTRYPOINT_INVENTORY_NOT_PROVEN__SECURITY_MASTER_DIRECT_GATE_BLOCKED__OPERATION_SCOPE_BLOCKED__G0_BLOCKED__PIT_BLOCKED__NO_DOWNLOAD_NO_BACKTEST_NO_SPEND
