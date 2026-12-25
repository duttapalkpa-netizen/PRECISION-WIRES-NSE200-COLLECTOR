# PRECISION-WIRES V11.3 — Research Verification 108, Part-8
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Master Permission Gate Technical Remediation Specification
Classification: DESIGN / REVIEW ONLY — NOT IMPLEMENTED

Decision: PART8_REMEDIATION_SPECIFICATION_COMPLETED_FOR_ALL_SIX_ENFORCEMENT_POINTS__NO_IMPLEMENTATION_OR_TEST_AUTHORIZED__NSE_PERMISSION_REMAINS_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched current main Master Continuity Acceptance Ledger; pre-Part-8 blob SHA: ec640fc71e555878b035dd0c525aac8eb1849ef1; read 5,941 lines and confirmed Part-7 is the latest recorded continuation.
- Re-read Part-7 report; blob SHA: 5a4895b465db59c94299401836556ff39f91561b.
- Re-read Part-7 QA; blob SHA: bde8460863352424e6c951a240b9525b58420a95.
- Targeted Library search performed for Part-7 remediation, Part-6 permission design and exact project-specific NSE permission evidence. No new exact permission instrument surfaced. Older PASS work reused; no broad Library sweep or duplicate Engine A–E / CORE-672 work.
- Part-7 finding carried forward: four workflow surfaces and two direct collector entrypoints lack an evidenced master permission gate. Actual workflow runtime state remains UNKNOWN.

## 2. Purpose and authorization boundary
This report specifies how to remediate the six enforcement points identified in Part-7. It is a design artifact only.
- No workflow, collector, branch, repository setting, production selector, ranking logic or permission register was changed.
- No tests, workflow dispatch/cancellation, NSE request/download, endpoint probe, raw-data processing or backtest was performed.
- This specification does not grant permission to use NSE data. Technical authorization from the user to edit code is distinct from the applicable written permission/rights required from the data provider or other competent rights holder.
- Until both the technical change is separately authorized and the applicable project-specific written permission is evidenced, all NSE acquisition and simulation/backtesting remain BLOCKED.

## 3. Control architecture — one decision, six enforcement points
Use one authoritative, version-controlled permission decision and one shared fail-closed evaluator. Do not duplicate permission semantics independently in YAML and collector scripts.

### 3.1 Authoritative permission register
Proposed path: config/permissions/nse_research_permission.json
Default state: BLOCKED.
The register is a controlled record, not a manual workflow input or a user-supplied boolean. It must contain:
- schema_version and permission_record_id;
- decision: BLOCKED or APPROVED (no implicit default to APPROVED);
- issuer / rights-holder identity and exact instrument title, reference, document hash and source provenance;
- named authorized person/entity and any institutional eligibility conditions;
- effective_at and expires_at with timezone and evidence of the issuer's dates;
- exact datasets and product/report families (e.g. MII/security master, price-volume/Bhavcopy, corporate actions, delivery data) individually allow-listed;
- permitted purpose explicitly covering this project's trading-oriented research, historical simulation/backtesting and/or prospective decision support, as applicable;
- retrieval mode: manual / automated, including any stated limits;
- permitted transformations, hashing, local storage, retention and deletion conditions;
- derived outputs, publication, redistribution, external sharing and model-training conditions;
- geography, account/member eligibility, NDA/reporting restrictions and other scope limitations;
- approval provenance and reviewer identity; immutable record version/hash.
Unknown or omitted fields needed to prove scope are not interpreted favourably. A public availability page, generic terms, catalogue listing, or permission for a different research purpose is not project-specific approval.

### 3.2 Approval and integrity model
- The permission record may become APPROVED only after the underlying authoritative written instrument has been reviewed and its exact scope recorded.
- Record the source-document SHA-256 and the permission-record SHA-256; preserve the original document and retrieval/provenance details without fabricating them.
- Protect changes to the permission register using repository branch protection / required review and a restricted approval path. The exact GitHub enforcement settings must be verified at implementation time; they are not asserted as currently configured.
- Workflow inputs, repository variables, secrets, branch names, commit messages, labels, schedule triggers, operator flags or environment variables must never independently promote BLOCKED to APPROVED.
- A missing approval record, missing original instrument, failed integrity/provenance check, invalid date, expired permission, unrecognized schema, scope mismatch or unavailable approval metadata means DENY.

### 3.3 Shared evaluator contract
Proposed shared module: collector/permission_gate.py (or an equivalent single shared module selected during implementation).
Required pure decision interface:
- Input: register path/content, requested operation, requested dataset set, purpose, retrieval mode, current UTC time supplied by the runtime, and verified approval/provenance metadata.
- Output: structured decision containing ALLOW or DENY, stable reason codes, permission_record_id/version/hash, requested scope, and evaluated time.
- No network calls, data collection, workflow side effects or silent register mutation inside the evaluator.
- Default on every exception or missing input: DENY.
- Only an explicit APPROVED record with every requested scope item covered and current validity can return ALLOW.
- Unknown datasets, wildcard scope, ambiguous purpose, absent retrieval mode, missing expiry, malformed timestamp or unverified approval provenance: DENY.
- Evaluate immediately before each first NSE network operation, not only once at a distant upstream workflow step. Re-evaluate on each independently callable collector entrypoint.
- The workflow and Python script must consume the same evaluator semantics and the same permission-record version. Do not create a YAML-only bypass or a Python-only alternate allow flag.

### 3.4 Six enforcement-point map
| ID | Enforcement point | Required control |
|---|---|---|
| EP-1 | main .github/workflows/nse_collector.yml | Evaluate before the 200-session acquisition step; downstream market-data-dependent steps must not run after DENY. |
| EP-2 | main .github/workflows/prospective_watchlist_tracking.yml | Evaluate in the default-branch scheduled/manual definition before checkout-to-audit data acquisition path and before any NSE acquisition step; bind the decision to the exact audit ref subsequently checked out. |
| EP-3 | audit/prospective-selector-tracking workflow file | Independently evaluate before its workflow_dispatch can reach the 200-session collector; a main-branch gate does not cover this ref. |
| EP-4 | research/nse-57-session-backfill workflow | Independently evaluate before backfill job reaches the 57-session collector; main registration stub is not a substitute. |
| EP-5 | collector/nse_download.py | Refuse direct invocation before session bootstrap or any NSE request unless the shared evaluator returns ALLOW for the requested historical dataset and purpose. |
| EP-6 | collector/nse_backfill_57.py | Refuse direct invocation before session bootstrap or any NSE request unless the shared evaluator returns ALLOW for the backfill dataset, purpose and automated retrieval mode. |

The default-branch backfill registration stub (if:false) is only a disabled registration stub. It is not an enforcement point that protects the separately configured research branch. The main prospective workflow checks out the audit branch; both the controlling workflow definition and the checked-out code/ref must be bound into the audit record to prevent branch drift.

## 4. Decision algorithm and fail-closed states
Required decision order:
1. Load the exact authoritative register; if absent/unreadable, DENY.
2. Validate schema/version and required fields; unknown schema or parse error, DENY.
3. Verify record integrity and approval provenance against the protected approval process; failure or unknown, DENY.
4. Require decision exactly APPROVED; BLOCKED, missing or any other value, DENY.
5. Validate current UTC time against effective and expiry bounds; not-yet-effective or expired, DENY.
6. Match requested actor/entity, dataset, purpose, retrieval mode, storage/retention and output/sharing conditions to the instrument; any uncovered or ambiguous element, DENY.
7. Confirm the workflow ref and collector entrypoint are within the approved scope; mismatch or branch drift, DENY.
8. Emit a structured decision receipt. Only ALLOW may proceed to the first NSE request. Re-evaluate in the collector itself even if workflow preflight already passed.

Suggested stable DENY reason codes:
PERMISSION_REGISTER_MISSING; REGISTER_PARSE_ERROR; SCHEMA_UNSUPPORTED; RECORD_NOT_APPROVED; SOURCE_DOCUMENT_MISSING; APPROVAL_PROVENANCE_UNVERIFIED; RECORD_HASH_MISMATCH; NOT_YET_EFFECTIVE; PERMISSION_EXPIRED; ACTOR_OUT_OF_SCOPE; DATASET_OUT_OF_SCOPE; PURPOSE_OUT_OF_SCOPE; RETRIEVAL_MODE_OUT_OF_SCOPE; STORAGE_OR_RETENTION_OUT_OF_SCOPE; OUTPUT_SHARING_OUT_OF_SCOPE; REF_OR_BRANCH_MISMATCH; EVALUATOR_UNAVAILABLE; DECISION_RECEIPT_WRITE_FAILED.

A DENY receipt must not contain secret values or sensitive document contents. It should record only the safe reason code, register version/hash if available, requested scope, workflow/ref or script identity, and observed timestamp. If the receipt cannot be safely written, the operation remains DENY.

## 5. Workflow and collector implementation requirements
- Every acquisition workflow must place the gate before any NSE acquisition step. Avoid relying on a later QA step to detect unauthorized collection.
- Use job/step dependencies so a DENY prevents every downstream step that depends on NSE data; do not allow continue-on-error to convert DENY into continuation.
- A manual workflow_dispatch input may narrow an already approved scope but cannot widen it or override DENY.
- Scheduled, push, manual and branch-specific triggers must converge on the same evaluator.
- Direct Python invocation must be protected even when no GitHub Actions context exists.
- A caller-supplied flag such as --permission-approved, PERMISSION_OK=true, a workflow input, or an environment variable is not authoritative evidence.
- No collector should create a requests.Session, bootstrap NSE home pages, or issue a request before its own permission decision.
- Ensure all direct and indirect NSE network call sites in the two collector scripts are behind the guard; no alternate helper or fallback URL may bypass it.
- Record evaluator version, permission-record hash, decision, reason, operation, dataset, purpose, retrieval mode, script/workflow ref and observed time for any future authorized attempt.
- Keep read-only documentation and offline static checks separate from data-acquisition workflows.
- No secrets or full permission documents should be printed to Actions logs or uploaded as public artifacts.

## 6. Acceptance and test specification (not executed)
The following are design-time acceptance cases only. No tests were run in Part-8.

### 6.1 Negative tests — every one must DENY before first network call
- Missing register; empty file; malformed JSON; unsupported schema.
- decision BLOCKED, absent, misspelled or unrecognized.
- Missing original permission instrument; missing/invalid source hash; approval provenance not verified.
- Expired, future-effective, malformed or timezone-ambiguous validity dates.
- Dataset, purpose, automated/manual retrieval, actor, retention, derived-output or sharing scope mismatch.
- Wrong branch/ref or branch drift between workflow definition and checked-out code.
- Permission evaluator unavailable, exception raised, missing argument or failed receipt write.
- Direct CLI invocation with no GitHub context and no approved register.
- Caller attempts to force ALLOW with workflow input, environment variable, CLI flag or repository variable.
Expected invariant: zero outbound NSE requests and zero raw files created for every DENY case.

### 6.2 Positive tests — ALLOW only with a real, in-scope permission instrument
- A synthetic in-memory fixture may be used only in isolated offline unit tests to validate evaluator logic; it must never be used to authorize a real collector or to create research data.
- Positive fixture must cover every required scope dimension and valid dates; the test must assert the exact permission record version/hash is bound to the decision.
- Integration tests must replace/mock the network boundary and assert that ALLOW is evaluated before the first request; tests must never contact NSE.
- An offline test fixture cannot substitute for real legal/data permission. No real collection or backtest is implied by a green unit test.

### 6.3 Six-point coverage matrix
For EP-1 through EP-6, verify: missing permission DENY; malformed/expired DENY; scope mismatch DENY; branch/ref mismatch DENY where applicable; direct invocation DENY; no NSE network call before decision; safe audit receipt; and approved fixture ALLOW only in isolated offline tests.
Acceptance requires all six points to pass independently. Any uncovered path means the entire collection system remains BLOCKED.

## 7. Release gates — distinct statuses, no silent promotion
| Gate | Required evidence | Current status |
|---|---|---|
| G0 Project-specific data-use permission | Original authoritative written instrument with complete project scope | BLOCKED_NOT_ESTABLISHED |
| G1 User authorization for implementation | Explicit approval to edit named workflows/collectors/branches | NOT_GRANTED_IN_PART8 |
| G2 Shared evaluator and register implementation | Reviewed code plus immutable commit identities | NOT_IMPLEMENTED |
| G3 Six-point negative/positive offline test coverage | Test results with network-denial proof | NOT_RUN |
| G4 Independent static bypass review | Exact source identities and no uncovered NSE call paths | NOT_RUN |
| G5 Runtime workflow-state review | Authoritative GitHub state query at implementation time | UNKNOWN_NOT_QUERIED |
| G6 Data acquisition / simulation / backtest | G0 plus applicable G1–G5 and scope-specific authorization | BLOCKED |

G0 and G1 are independent. A user authorizing code edits does not itself grant NSE data rights; a data-use instrument does not itself authorize repository mutation. A technical test PASS does not prove G0.

## 8. Operational safety and repository governance
- Keep ₹0 spend; no paid API/licence, external contact or application.
- No secret tokens, credentials, personal data or complete confidential instruments in source-controlled public files.
- Permission evidence may be retained in a controlled/private evidence location; the public register should reference a safe document ID and digest only if public disclosure is allowed.
- Do not assume GitHub branch protection, required reviewers, environments or repository visibility settings; verify them independently before implementation.
- Any permission change must be a new versioned decision with an audit trail; never rewrite an expired or previous decision to appear retrospectively valid.
- No automatic transition to APPROVED based on a calendar date, a successful workflow, a passed test or a manually entered dispatch parameter.
- If the permission instrument is confidential, preserve only metadata/digest and controlled evidence location; do not publish the document or its sensitive clauses.

## 9. Part-8 acceptance result
| Deliverable | Status |
|---|---|
| Continuity preflight / Part-7 reuse | PASS |
| One authoritative register schema specified | PASS_DESIGN |
| Shared fail-closed evaluator contract specified | PASS_DESIGN |
| Six enforcement points mapped | PASS_DESIGN |
| Fail-closed decision order and reason codes specified | PASS_DESIGN |
| Negative/positive offline test specification | PASS_DESIGN_NOT_EXECUTED |
| Distinct G0/G1 permission and edit-authorization gates | PASS_DESIGN |
| Actual permission instrument located | NOT_FOUND / BLOCKED |
| Code/workflow implementation | NOT_DONE |
| Offline tests | NOT_RUN |
| NSE collection/backtest | BLOCKED |
| Production selector / ranking / Engines A–E / CORE-672 | UNCHANGED |

## 10. Next action
The next admissible task is a pre-implementation review checklist and exact file-by-file change plan, still design-only, unless the user separately authorizes named repository mutations. If the user provides an authoritative project-specific permission instrument, review it independently against G0 before any NSE acquisition. Do not start collection or backtesting merely because the technical specification is complete.

## 11. Invariants
INR 0; official/free sources only; no paid APIs/licences; no external contact/application; no NSE download/scraping/endpoint probe/raw processing; no synthetic research data, guessed mappings, fabricated receipts/timestamps, forward-fill or look-ahead; no workflow dispatch/cancellation; no code/branch/workflow/repository-setting/production/ranking mutation; no Engine A–E rebuild or CORE-672 change. UNKNOWN is neither PASS nor FAIL.

Final decision: PART-8 TECHNICAL REMEDIATION SPECIFICATION COMPLETED AND RECORDED. This is a design PASS only. No implementation, test, permission grant, data acquisition or backtest has occurred.
