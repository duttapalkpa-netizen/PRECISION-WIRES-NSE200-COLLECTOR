# PRECISION-WIRES V11.3 — Research Verification 108, Part-9
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 Impact
Classification: PRE-IMPLEMENTATION CHECKLIST / FILE PLAN / OFFLINE TEST DESIGN — NOT IMPLEMENTED

Decision: PART9_PREIMPLEMENTATION_REVIEW_AND_SIX_POINT_FILE_PLAN_COMPLETED__IMPLEMENTATION_NOT_AUTHORIZED_OR_PERFORMED__NSE_PERMISSION_REMAINS_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched main Master Continuity Acceptance Ledger; current pre-Part-9 blob SHA: 940f165a5abdab3e65ba7569a238eb6f2551bd38 (5,957 lines before this entry).
- Re-read Part-8 specification; blob SHA: e9ee1dc63b82b14fd20f26b493cf3f23fc0f653a.
- Re-read Part-8 QA; blob SHA: 9150d1884f205fea562437ce4703dc56e4af2e11.
- Targeted Library search for exact project-specific NSE written permission and Part-8 remediation context did not surface a new NSE permission instrument. The Master Research Paper and historical project evidence were not treated as proof of permission.
- Re-fetched all six enforcement-point source files and confirmed their current refs/blob SHAs below. Existing PASS design is reused; no Engine A–E / CORE-672 rebuild.

## 2. Current source baseline — six enforcement points
| ID | Ref | File | Current blob SHA | Static implication |
|---|---|---|---|---|
| EP-1 | main | .github/workflows/nse_collector.yml | f1b87584fd2b859c7b0e57f60804f0ab0b47a423 | NSE acquisition step runs before any master permission decision is evidenced. |
| EP-2 | main | .github/workflows/prospective_watchlist_tracking.yml | 850b7c266bfa29e01f70722dbf342988730fc351 | Main workflow checks out audit branch and reaches NSE history acquisition; both workflow ref and checkout ref must be recorded and checked. |
| EP-3 | audit/prospective-selector-tracking | .github/workflows/prospective_watchlist_tracking.yml | b0baec361494d502dbb59a5c876898a1d013b916 | Branch-specific workflow_dispatch/schedule surface independently needs the gate. |
| EP-4 | research/nse-57-session-backfill | .github/workflows/nse_57_backfill.yml | 85a848eb0f2b97503249ad01a67c048d3da33bdd | Separate 57-session backfill workflow; main-branch if:false registration stub does not gate this branch. |
| EP-5 | main | collector/nse_download.py | 1450b0ad5f577187c426f4be42cf9e65fce1d816 | Direct entrypoint creates output directory/session and bootstraps NSE before any evidenced permission gate. |
| EP-6 | research/nse-57-session-backfill | collector/nse_backfill_57.py | a5f5bcdb051bff1abba50bcf262961c8514e872a | Direct entrypoint creates output directory/session and bootstraps NSE before any evidenced permission gate. |

This is a static source review, not a GitHub Actions runtime-state query. Enabled/queued/running/dispatch state remains UNKNOWN_NOT_QUERIED.

## 3. File-by-file implementation plan — proposed only
No file below was changed in Part-9.

| Proposed file | Action if separately authorized | Required implementation boundary |
|---|---|---|
| config/permissions/nse_research_permission.json | ADD | Commit a default BLOCKED record only. No APPROVED state absent original authoritative instrument, scope review, provenance and hash. No workflow input or environment variable may override it. |
| collector/permission_gate.py | ADD | One pure, shared fail-closed evaluator; no network or filesystem mutation except a separately controlled safe decision receipt. Missing/malformed/unverified/out-of-scope inputs => DENY. |
| .github/workflows/nse_collector.yml (main) | MODIFY | Add pre-acquisition gate before the first NSE request; all market-data-dependent downstream jobs/steps must be blocked on DENY. |
| .github/workflows/prospective_watchlist_tracking.yml (main) | MODIFY | Gate before any acquisition and bind main workflow definition + explicit audit checkout ref + checked-out commit SHA into the decision receipt. |
| .github/workflows/prospective_watchlist_tracking.yml (audit branch) | MODIFY | Add an independent gate for this branch's schedule/manual trigger; do not rely on the main workflow gate. |
| .github/workflows/nse_57_backfill.yml (research branch) | MODIFY | Gate the separate backfill workflow before it can invoke the collector; verify exact branch/ref and requested scope. |
| collector/nse_download.py (main) | MODIFY | Call evaluator before mkdir/session creation, homepage bootstrap, or any request; reject direct invocation on DENY. |
| collector/nse_backfill_57.py (research branch) | MODIFY | Call evaluator before mkdir/session creation, homepage bootstrap, or any request; reject direct invocation on DENY. |
| tests/test_permission_gate.py (proposed) | ADD | Unit tests for schema, scope, provenance, time validity, stable reason codes, fail-closed exceptions and controlled positive fixture. |
| tests/test_nse_permission_gate_integration.py (proposed) | ADD | Mocked direct-entrypoint tests proving zero HTTP calls and zero raw-file writes on every DENY path. |
| qa/validate_permission_gate_static.py (proposed) | ADD | Static inventory check: six enforcement points all call/use same evaluator, no bypass flag, and workflow ordering/ref binding are correct. |
| .github/workflows/permission_gate_offline_tests.yml (proposed) | ADD | Offline-only test workflow; no NSE secrets, network, endpoints or acquisition steps. Do not attach it to acquisition triggers in a way that runs collectors. |

Implementation order, if authorized: (1) preserve the default-BLOCKED register; (2) implement evaluator and unit tests; (3) guard both direct Python entrypoints; (4) gate each workflow independently and bind refs; (5) run offline tests only; (6) independent static bypass review; (7) only after separate G0 permission evidence and explicit approval, consider any permitted acquisition. No step auto-promotes the next gate.

## 4. Pre-implementation checklist
- [ ] G0: original, applicable, project-specific written NSE permission instrument supplied and independently scope-reviewed; exact datasets, purpose, automated/manual mode, retention, derived outputs and sharing conditions established.
- [ ] G1: explicit user authorization names the exact files/branches allowed to be modified and whether offline tests may be run.
- [ ] Freeze and record current branch heads and all six baseline blob SHAs immediately before any authorized change.
- [ ] Confirm the permission register defaults to BLOCKED and is protected against caller-controlled promotion.
- [ ] Confirm one evaluator module and one semantics contract; no duplicated allow logic.
- [ ] Confirm every NSE request call-site in both direct collectors is dominated by the evaluator, including bootstrap requests and fallback URLs.
- [ ] Confirm every workflow trigger (schedule, workflow_dispatch, push) reaches the gate before data acquisition.
- [ ] Confirm workflow-definition ref and checkout ref/commit are both bound and verified.
- [ ] Confirm DENY prevents downstream data-dependent steps and cannot be bypassed by continue-on-error.
- [ ] Confirm no secrets or original permission-document contents enter logs or public artifacts.
- [ ] Confirm tests use only local temporary directories, mocked clocks, mocked filesystem and mocked HTTP; no DNS, sockets or NSE endpoint access.
- [ ] Confirm all existing Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE files remain untouched.
- [ ] Confirm no PR merge, external contact, account/permission change or production rollout without explicit approval.

## 5. Offline acceptance-test matrix — design only, NOT RUN
| Test ID | Fixture / scenario | Expected decision | Mandatory observable |
|---|---|---|---|
| T01 | Register absent | DENY / PERMISSION_REGISTER_MISSING | 0 HTTP calls; 0 raw files |
| T02 | Empty or malformed JSON | DENY / REGISTER_PARSE_ERROR | 0 HTTP calls; 0 raw files |
| T03 | Unsupported schema | DENY / SCHEMA_UNSUPPORTED | 0 HTTP calls; 0 raw files |
| T04 | BLOCKED, missing or unknown decision | DENY / RECORD_NOT_APPROVED | 0 HTTP calls; 0 raw files |
| T05 | Original instrument missing | DENY / SOURCE_DOCUMENT_MISSING | 0 HTTP calls; 0 raw files |
| T06 | Source hash/provenance absent or mismatch | DENY / APPROVAL_PROVENANCE_UNVERIFIED or RECORD_HASH_MISMATCH | 0 HTTP calls; 0 raw files |
| T07 | Future effective date / expired / timezone ambiguous | DENY / NOT_YET_EFFECTIVE, PERMISSION_EXPIRED or schema/date error | 0 HTTP calls; 0 raw files |
| T08 | Actor, dataset, purpose or retrieval mode outside scope | DENY / corresponding stable scope reason | 0 HTTP calls; 0 raw files |
| T09 | Storage, retention, derived output or sharing outside scope | DENY / corresponding stable scope reason | 0 HTTP calls; 0 raw files |
| T10 | Workflow ref / checked-out ref mismatch | DENY / REF_OR_BRANCH_MISMATCH | 0 HTTP calls; 0 raw files |
| T11 | Evaluator unavailable, exception or receipt-write failure | DENY / EVALUATOR_UNAVAILABLE or DECISION_RECEIPT_WRITE_FAILED | 0 HTTP calls; 0 raw files |
| T12 | Caller supplies --permission-approved, env flag or workflow input | DENY unless authoritative register independently passes | caller input cannot change decision |
| T13 | Direct invocation of either collector with DENY | DENY before setup/bootstrap | 0 HTTP calls; output directory/raw files not created |
| T14 | Workflow static ordering on all four refs | PASS only if gate precedes every acquisition route | all four workflow surfaces covered |
| T15 | Isolated in-memory positive fixture with test-only trusted verifier | ALLOW only for exact fixture scope | mocked transport only; no real collector/network |
| T16 | Repeat same fixture and compare receipt | deterministic identical decision/reason/scope | no secret/document contents in receipt |

Positive-fixture tests are not permission grants. They must be isolated from real collection and must not create or modify a production permission register. Any untested or ambiguous branch remains NOT_VERIFIED, not PASS.

## 6. Stop conditions and gate separation
- G0 project-specific written data-use permission: BLOCKED_NOT_ESTABLISHED.
- G1 user authorization for named repository implementation: NOT_GRANTED_IN_PART9.
- G2 implementation: NOT_IMPLEMENTED.
- G3 offline tests: NOT_RUN.
- G4 independent bypass review: NOT_RUN.
- G5 actual GitHub workflow runtime state: UNKNOWN_NOT_QUERIED.
- G6 NSE collection, raw processing, simulation and backtest: BLOCKED.
G0 and G1 are independent. User permission to edit code cannot grant NSE data rights; a provider instrument cannot authorize repository mutations. If G0 cannot be established, do not collect; preserve the research as blocked or exclude the restricted source rather than bypassing its terms.

## 7. Scope exclusions and preserved invariants
- No code, workflow, permission register, branch, repository setting, issue, PR or production mutation.
- No tests executed, workflow dispatch/cancellation, NSE request/download, endpoint probe, raw-file creation/processing or backtest.
- No external contact/application, credentials, paid API/licence or spend (INR 0).
- No synthetic rows, fabricated timestamps, guessed mappings, forward-fill or look-ahead.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E and CORE-672 (56 × 12 = 672) unchanged.
- V11.4, V11.3 cost-aware replay and GCR remain separate.
- UNKNOWN is neither PASS nor FAIL.

## 8. Next admissible action
The next step is a separate authorization decision, not automatic implementation. The user must explicitly authorize the named repository file/branch changes and offline tests; independently, the applicable written NSE permission must be evidenced before any NSE acquisition or backtest. Part-9 is complete as a reviewable implementation plan only.
