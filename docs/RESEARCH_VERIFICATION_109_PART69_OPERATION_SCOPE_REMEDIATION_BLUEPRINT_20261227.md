# Research Verification 109 — Part-69 (27-Dec-2026): issuer-bounded operation-scope remediation blueprint

## Preflight
- Master Continuity Ledger read first at base commit ceff4454a6d8d35d071113fdb5c9c29c3d823faf; ledger blob b5b3b77cad84b60d5aab041c05fa57421cf9e1a3.
- Part-64–68 PASS findings reused; no repeated MII hashing, Bhavcopy schema, permission lineage, workflow sequencing or test-fixture audit.
- Current permission register re-read: config/permissions/nse_research_permission.json, blob ef9df10bd657a27adca5735e6e30a6572a2a5881; decision=BLOCKED, issuer/instrument/authorized entity/dates/scope lists/retention/output terms unset, approval provenance UNVERIFIED.
- permission_gate.py re-read, blob bda0de29fe6f2b7f46179b107ce29ac2a41d8e92. It requires an operation string but does not compare it with an authorized operations list; production caller has no approval_verifier and therefore DENYs.

## New work: design-only remediation blueprint
This artifact is a non-authorizing design proposal. It does not define what NSE has granted, create an approval, or change the live permission register.

### A. Candidate operation vocabulary — issuer must explicitly grant each
The following are distinct scope labels proposed for review only; none is presently authorized:
1. MANUAL_RETRIEVAL — a human-initiated retrieval of specifically named dataset/date(s).
2. AUTOMATED_RETRIEVAL — scheduled or scripted retrieval, with named workflow and endpoint/mode.
3. SECURITY_MASTER_ACQUISITION — retrieval/refresh of reference/security-master files.
4. LOCAL_RETENTION — storage of raw source bytes, exact location, retention duration and deletion process.
5. DATA_VALIDATION_AND_HASHING — parsing, schema checks, row-level validation, byte counts, SHA-256 and receipts.
6. DERIVED_RESEARCH — permitted transformations/derived research outputs, expressly named.
7. BACKTEST_OR_SIMULATION — each permitted research replay/simulation class and assumptions expressly named; never implied by retrieval or validation.
8. OUTPUT_EXPORT_OR_SHARING — each destination, audience and output type expressly named; default deny.

The issuer's actual instrument controls. If it uses different wording or narrower scope, preserve that exact wording and map only with documented issuer confirmation. Do not add a scope merely because it appears in this proposal.

### B. Required authorization tuple per protected action
Before implementation, derive a signed/issuer-verifiable tuple from the instrument:
- issuer + instrument reference + document SHA-256 + provenance verifier;
- authorized legal/entity actor; effective_at and expires_at;
- exact dataset/population and date/session range;
- exact purpose, retrieval mode and endpoint/route where specified;
- operation scope (not just a free-text request.operation);
- workflow ref, checkout/ref, exact entrypoint;
- storage/retention/deletion; derived-output and external-sharing permissions;
- explicit exclusions and conditions.
Missing, ambiguous, expired, unverifiable or mismatched fields => DENY. No wildcard expansion or inferred permission.

### C. Per-entrypoint gate matrix (proposed; NOT implemented)
- nse_download.py: immediately before any output-directory creation, network call or write; operation must match retrieval scope.
- security_master.py: independent local gate before HTTP client/session creation, network or file write; cannot rely solely on an upstream workflow gate.
- validation/hash jobs: separate gate before reading/copying/retaining protected raw data or generating derived artifacts; only if issuer instrument covers validation/hashing.
- collector workflow: distinct gate immediately before each protected stage; an earlier retrieval ALLOW must not authorize later Security Master, validation, derived research or backtest stages.
- every direct CLI/script/API entrypoint: same fail-closed gate, even when invoked outside GitHub Actions.
- backtest/simulation: separate operation scope and immediate gate before dataset load/replay; no retrieval permission inheritance.
- export/share: separate scope, destination/audience allowlist and immediate gate; default DENY.

### D. Gate contract and acceptance criteria
1. Define a schema version only after the actual issuer instrument is available; include explicit operations/scopes with no implicit defaults.
2. Validate requested operation membership in the authorized operation list, in addition to existing actor/dataset/purpose/retrieval/workflow/checkout/entrypoint checks.
3. Bind the operation to its required stage and entrypoint; reject operation-stage mismatches.
4. Require production-grade issuer trust verification; an APPROVED text field or self-authored JSON is insufficient.
5. Preserve current fail-closed behavior when verifier is absent or any field is missing.
6. Emit immutable decision receipts containing record ID/hash, operation, full requested scope, entrypoint, timestamp, ALLOW/DENY and reason; do not log secrets.
7. Offline tests must use synthetic TEST-ONLY fixtures and must not access NSE or alter the live permission register.
8. Required negative tests: collection-only approval cannot run Security Master/backtest; validation-only cannot retrieve; expired/not-yet-effective/wrong actor/dataset/purpose/route/branch/entrypoint/operation denies; missing verifier denies; direct invocation denies; partial scope denies; sharing denies unless expressly granted.
9. Positive tests may be added only after a real issuer instrument defines the exact permitted tuple; never manufacture an APPROVED fixture that could be mistaken for live permission.
10. Runtime/CI execution is a separate future decision; no tests or workflows were run in Part-69.

## Minimum cohort / data evidence
- Cohort: SHUKRAPHAR → SHUKRAMED / ISIN INE551C01044 / EQ; symbol change effective 2026-11-20.
- Reused PASS: retained UDiFF Bhavcopy format workbook SHA-256 b9f2fa369af20381374cdb40c3ebc96c43029401e057225599cfe63b288ba3e8 establishes CM Bhavcopy schema field ISIN; four retained MII payload byte/SHA anchors remain prior PASS (not rehashed).
- UNKNOWN: dated UDiFF CM Bhavcopy raw payload, per-file receipt, raw SHA-256, TradDt/BizDt and populated SHUKRAMED/INE551C01044/EQ row; 19-Nov MII cutoff/snapshot semantics; same-session activity.
- BLOCKED: G0 issuer permission; date-aligned PIT membership; historical per-session ISIN continuity. Accepted PIT rows = 0. No raw NSE acquisition was attempted.

## Acceptance state
- NEW PASS: design blueprint and operation-by-stage gate matrix recorded as a review artifact only; no authorization effect.
- BLOCKED: G0; PIT; historical ISIN continuity; live per-entrypoint enforcement; separate backtest scope.
- UNKNOWN: dated Bhavcopy payload/receipt/SHA/row; MII cutoff; same-session activity.
- NOT_DONE: implementation, runtime tests, CI, workflow dispatch, issuer contact/submission, raw acquisition, cohort admission and backtest.
- Backtest NOT_RUN_NO_AUTHORIZATION. ₹0.
- No download, endpoint probe, scraping, contact/submission, tests, CI/workflow dispatch, simulation, backtest, production edit, merge or spend.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

Decision: PART69_DESIGN_ONLY_OPERATION_SCOPE_BLUEPRINT_RECORDED__NO_AUTHORIZATION_CREATED__G0_BLOCKED__PIT_BLOCKED__NO_IMPLEMENTATION_NO_TESTS_NO_DOWNLOAD_NO_BACKTEST_NO_SPEND
