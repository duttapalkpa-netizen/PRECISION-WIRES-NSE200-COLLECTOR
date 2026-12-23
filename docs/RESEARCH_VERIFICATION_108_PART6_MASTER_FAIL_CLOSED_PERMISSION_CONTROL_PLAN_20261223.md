# PRECISION-WIRES V11.3 — Research Verification 108, Part-6
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Master Fail-Closed Permission Control Plan (design-only)

Decision: PART6_FAIL_CLOSED_CONTROL_DESIGN_DOCUMENTED__NSE_PERMISSION_UNRESOLVED__NO_WORKFLOW_OR_PRODUCTION_MUTATION

## 1. Mandatory continuity preflight
- Re-fetched the current Master Continuity Acceptance Ledger; blob SHA: 24e54784e74c0e3297c25a743fb62906066080da.
- Re-read the controlling Part-3 permission decision (blob ab08cb542909466bcc17baab1c94ab0e9bbb919b), Part-4 collector automation audit (blob 6c66c4ec57fc13dfb9071e2cd6aa5f8a6b0009e2), and Part-5 alternate execution-surface audit (blob e32f7593a5befb4fe91f9e7d084ed769f6362a7b).
- Reused existing findings; no repeated broad Library search, raw-data parsing, hashing, tests, backtest, or Engine A–E / CORE-672 rebuild.

## 2. Scope and explicit boundary
This is a documentation/design task only. It does not implement or activate a permission gate. No workflow, collector, branch, production selector, ranking logic, or repository runtime configuration was changed. No workflow was dispatched/cancelled; no tests were run; no NSE endpoint was contacted or downloaded.

## 3. Execution surfaces that the future control must cover
All four separately identified collection entry paths remain in scope:
1. Default-branch `.github/workflows/nse_collector.yml`: workflow_dispatch, push-to-main and weekday schedule; invokes the 200-session NSE collector.
2. Default-branch `.github/workflows/prospective_watchlist_tracking.yml`: workflow_dispatch and weekday schedule; main/default-branch YAML controls the schedule and checks out the audit branch for the job.
3. Audit-branch `.github/workflows/prospective_watchlist_tracking.yml`: branch-specific manual dispatch surface.
4. `research/nse-57-session-backfill` branch `.github/workflows/nse_57_backfill.yml`: branch-specific manual 57-session acquisition surface.

The default-branch 57-session registration stub with `if: false` is not evidence that the separate backfill branch is gated. Existing cancellation workflows with fixed run-ID lists are not durable permission controls.

## 4. Proposed master fail-closed design (not implemented)
A. **Single authoritative permission record:** maintain a versioned, reviewable permission register. Default state is BLOCKED. It must identify the issuer, document/contract reference, effective and expiry dates, authorized user/entity, exact datasets, purpose, retrieval mode, storage/retention, transformations, derived outputs, publication/sharing and reporting/NDA conditions. Missing, expired, ambiguous or out-of-scope evidence means BLOCKED.

B. **No user-input bypass:** manual workflow inputs, repository variables, branch names, labels, schedule triggers or operator convenience flags must never independently change BLOCKED to PASS.

C. **Gate every entry surface:** each workflow/job that can reach an NSE acquisition or downstream simulation step must evaluate the same authoritative permission record before any acquisition or processing step. Apply the gate separately to default-branch collector, default-branch prospective schedule, audit-branch prospective workflow and 57-session backfill branch. A gate missing from any branch/path means the overall collection system remains BLOCKED.

D. **Defense in depth:** the collector entrypoint itself must refuse to acquire data unless a valid, in-scope permission decision is supplied by the approved control mechanism. Workflow-only gating is insufficient where scripts can be invoked independently.

E. **Least privilege and auditability:** separate read-only documentation/QA workflows from data-acquisition workflows; restrict who can approve permission-record changes; record the permission-record version/hash, decision, workflow/ref, actor and time for any future authorized execution. Do not fabricate timestamps or approvals.

F. **Fail-closed acceptance:** missing file, parse error, unknown status, invalid signature/approval, expired permission, scope mismatch, unavailable gate service or branch drift must stop execution before network access and leave an auditable BLOCKED result.

G. **Independent verification before activation:** static review every default and branch-specific workflow and collector call path; verify no alternate dispatch route bypasses the gate; run only specifically authorized offline tests after separate authorization. Never use a test or a green workflow as proof of legal permission.

## 5. Evidence required before any permission PASS
Part-3 requires authoritative written permission whose scope explicitly covers:
- the exact datasets (MII/security master, Bhavcopy/price-volume, corporate actions and derived records as applicable);
- this project's trading-oriented/speculative research purpose;
- historical simulation/backtesting and prospective stock-selection decision support;
- manual and/or systematic/automated retrieval;
- storage, retention, hashing, transformations and derived outputs;
- publication, redistribution, external sharing and model-training use;
- eligible user/entity, institutional status, dates, NDA and reporting conditions.

No such project-specific permission was evidenced in the inspected record. The design cannot manufacture permission or reinterpret a public catalogue listing as a licence.

## 6. Current status register
| Item | Status |
|---|---|
| Part-3 permission / intended-use gate | BLOCKED / NOT ESTABLISHED |
| Default-branch NSE collector execution paths | VERIFIED_CONFIGURED / BLOCKED_BY_POLICY; runtime enabled state UNKNOWN |
| Default-branch prospective schedule | VERIFIED_CONFIGURED / BLOCKED_BY_POLICY; runtime enabled state UNKNOWN |
| Audit-branch prospective workflow_dispatch | VERIFIED_CONFIGURED / BLOCKED_BY_POLICY; runtime enabled state UNKNOWN |
| 57-session backfill branch workflow_dispatch | VERIFIED_CONFIGURED / BLOCKED_BY_POLICY; actual dispatch UNKNOWN |
| Durable fail-closed implementation | NOT_IMPLEMENTED |
| Accepted full-universe PIT rows | 0 |
| Full PIT Decision Ledger | BLOCKED_NOT_BUILT |
| V11.4 | BLOCKED_NOT_ADMISSIBLE |
| Fixed Rolling Backtest | BLOCKED_NOT_RUN |
| Prospective 2%-20% accuracy | UNKNOWN_NOT_ACCEPTED |

## 7. Next action and authorization boundary
Next admissible step under current constraints: continue permission-independent static documentation/review or inspect a newly surfaced exact-identity permission artifact. Any workflow/collector/code/branch remediation, offline test execution, workflow enablement change, or future data acquisition requires separate explicit user authorization and must not be represented as permission to use NSE data. Even after technical remediation, actual collection/backtesting remains blocked until the applicable written permission is evidenced.

## 8. Invariants
INR 0; no paid APIs/licences; no external contact/application; no NSE download, scraping, endpoint probe or raw processing; no synthetic data, guessed mappings, fabricated receipts/timestamps, forward-fill or look-ahead leakage; no production/ranking/Engine A–E/CORE-672 change. UNKNOWN is neither PASS nor FAIL.

Final decision: PART-6 DESIGN DOCUMENTED ONLY. Permission remains unresolved; no execution or production mutation authorized or performed.
