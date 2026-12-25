# PRECISION-WIRES V11.3 — Research Verification 108/63
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100 Impact
Branch: `research/part63-permission-evidence-integrity-20261225`
Base: `140f4351a2e8ed3039bde0ce4786514db7b2bf42`

## Decision
`PART63_PERMISSION_EVIDENCE_RECONCILIATION_COMPLETE__NO_PROJECT_SPECIFIC_WRITTEN_PERMISSION_EVIDENCED__G0_BLOCKED__NO_NSE_EXECUTION_OR_PRODUCTION_CHANGE`

## 1. Continuity preflight — PASS work reused
- Verified Part-62 branch head `140f4351a2e8ed3039bde0ce4786514db7b2bf42`.
- Re-fetched the Master Continuity Acceptance Ledger (blob SHA-1 `5468ee8a8ec6edc881d00db5035d4600f188ab9f`) and Part-62 report (blob SHA-1 `b89c70e24ef5255b58b3fc562576f3c5ac7910ac`) and QA JSON (blob SHA-1 `d7c61b82c9e8e0ab1b7a3868d3f7302550dfad77`).
- Reused existing Part-23 permission clarification package, Part-6 fail-closed design and Part-7 independent static audit. No completed PASS tests or acquisition work repeated.
- The continuity ledger's last-reconciled date is 20-Dec-2026; Part-62 is a later continuation checkpoint. No claim is made that the ledger itself was updated after that date.

## 2. Permission evidence reconciliation
| Evidence item | Verified state | Acceptance |
|---|---|---|
| Project-specific written NSE permission covering trading-oriented research/backtesting | Not evidenced in inspected records | BLOCKED_NOT_ESTABLISHED |
| Part-23 eligibility/intended-use clarification package | Prepared review copy; explicitly NOT_SUBMITTED | PASS_DOCUMENT_PREPARED_ONLY |
| Written NSE response / contract / approval reference | None evidenced | UNKNOWN / NOT_ESTABLISHED |
| Exact datasets, purpose, manual/automated retrieval, storage, derived outputs and sharing scope | Questions documented; no written grant | BLOCKED |
| Durable fail-closed gate at all configured execution surfaces and direct collector entrypoints | Part-7 found no evidenced master gate at four workflow surfaces and two direct entrypoints | NOT_IMPLEMENTED |
| Technical gate design | Part-6 design only; not implementation | DESIGN_ONLY |

A public catalogue entry or the existence of a download route is not treated as project-specific permission. The Part-23 draft is not an application, approval or waiver. No permission is inferred from silence.

## 3. Execution-surface coverage carried forward
Part-7's static audit identified six enforcement points requiring a common authoritative permission decision:
1. Main `.github/workflows/nse_collector.yml`.
2. Main `.github/workflows/prospective_watchlist_tracking.yml` (operative scheduled definition and its audit-branch checkout).
3. Audit-branch prospective workflow_dispatch.
4. `research/nse-57-session-backfill` workflow_dispatch.
5. Direct `collector/nse_download.py` invocation.
6. Direct `collector/nse_backfill_57.py` invocation.

A workflow-only check is insufficient if either collector can be invoked directly. A disabled stub on main does not gate the separate backfill branch. Part-63 did not modify or execute any of these paths.

## 4. Artifact-integrity boundary
- Part-62 report and QA file identities were re-fetched and their GitHub blob SHA-1 values matched the recorded values above.
- GitHub blob SHA-1 is not SHA-256. No raw NSE archive or downloadable workflow artifact was fetched and re-hashed in this task.
- Therefore raw-file SHA-256, original publication/download receipt provenance, and live Actions artifact upload/read-back remain UNKNOWN / NOT_VERIFIED here.
- No hash is invented or promoted from a Git blob identifier to a SHA-256 claim.

## 5. Project acceptance gates
| Gate | State after Part-63 |
|---|---|
| G0 project-specific NSE permission | BLOCKED_NOT_ESTABLISHED |
| PIT accepted rows | 0 |
| Historical per-session ISIN continuity accepted | 0 |
| Official raw publication/download receipt provenance | UNKNOWN |
| January-2026 Week-2 30-session raw evidence | 0/30 evidenced in latest checkpoint |
| Matured full-universe H+1/H+3/H+5 | BLOCKED / NOT_RUN |
| Fixed rolling backtest | BLOCKED / NOT_RUN |
| 2%-20% stock-capture objective | NOT_VALIDATED |
| Prospective stock picks promoted | NONE |

No stock is labelled 2%-20% probable without a valid PIT universe, identity continuity, eligible raw data and matured outcome evidence.

## 6. Highest-impact next admissible sequence
1. Obtain an actual written permission instrument through a separately authorized, legitimate process; verify issuer, recipient/entity, effective dates, exact datasets, purpose, retrieval mode, storage, transformations, derived outputs and sharing scope. Until then G0 stays BLOCKED.
2. Only after G0 is established and implementation is separately authorized, implement and independently test the same fail-closed permission decision at all six enforcement points; test offline only.
3. Separately establish lawful raw-source provenance; preserve exact original bytes, request/publication metadata and independently computed SHA-256. Do not use Git blob SHA-1 as a substitute.
4. Build and accept PIT membership and per-session ISIN continuity from evidenced official records; keep unknown membership/identity rows excluded.
5. Only after those gates pass, run the fixed rolling backtest and matured H+1/H+3/H+5 validation; apply the >=50 matured-observation H+3 calibration rule per State.

## 7. Actions and preservation
- No NSE contact, application submission, download, endpoint probe, scraping, raw-data processing or simulation.
- No workflow dispatch/cancellation, code remediation, test execution, PR, merge, production change or spend.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A-E, CORE-672 (56x12), IPO-PLX V2.0 and GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

Final decision: Part-63 completed as a documentation-only permission-evidence and integrity reconciliation. It does not remove G0 or authorize data collection/backtesting. Evidence-based Final Acceptance is NOT_YET_MET.
