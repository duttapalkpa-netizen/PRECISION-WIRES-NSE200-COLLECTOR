# PRECISION-WIRES V11.3 — Research Verification 108, Part-5
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — alternate NSE workflow execution-surface audit

Decision: PART5_ADDITIONAL_NSE_COLLECTION_PATHS_FOUND_IN_PROSPECTIVE_AUDIT_AND_57_SESSION_BACKFILL_BRANCHES__DEFAULT_BRANCH_SCHEDULE_USES_120_MINUTE_MAIN_WORKFLOW_DEFINITION__ALL_NSE_EXECUTION_REMAINS_BLOCKED_BY_PART3_PERMISSION_HOLD

## 1. Mandatory continuity preflight
- Re-fetched current Master Continuity Ledger; pre-Part-5 blob SHA: be1ccfe4abe1de4834175a10940ed5abfaa528d0.
- Re-read Part-4 report blob 6c66c4ec57fc13dfb9071e2cd6aa5f8a6b0009e2 and QA blob 6c8397b85b4f0f8c882e8a92bd55d5cc184bfe24.
- Reused Part-3 permission decision and Part-4 default collector findings. Targeted Library search found no new exact MII Annexure-10/MSD attachment or Part-91 receipt; no broad Library re-search.
- No Engine A–E, CORE-672, MII raw parsing, rolling-backtest or Part-4 static audit repeated.

## 2. Newly discovered NSE collection paths (read-only)
| Workflow / branch | Blob SHA | Static configuration |
|---|---|---|
| `.github/workflows/prospective_watchlist_tracking.yml` on main | 850b7c266bfa29e01f70722dbf342988730fc351 | workflow_dispatch, weekday schedule 30 11 UTC, push restricted to audit branch; timeout 120 min; checks out audit branch; directly runs `collector/nse_download.py --sessions 200`, builds dataset and executes walk-forward and prospective selector audits |
| Same workflow on `audit/prospective-selector-tracking` | b0baec361494d502dbb59a5c876898a1d013b916 | no push trigger; timeout 10 min; still has workflow_dispatch and schedule in its branch copy; directly downloads 200 NSE sessions and performs extensive audit/data-acquisition steps |
| `.github/workflows/nse_57_backfill.yml` on `research/nse-57-session-backfill` | 85a848eb0f2b97503249ad01a67c048d3da33bdd | workflow_dispatch; timeout 10 min; calls `collector/nse_backfill_57.py` for 57 prior sessions |
| `collector/nse_backfill_57.py` on backfill branch | a5f5bcdb051bff1abba50bcf262961c8514e872a | direct requests to NSE archive hosts; writes original CSV files and records observed retrieval timestamps, bytes and SHA-256 |
| `collector/nse_download.py` on audit branch | 1f5ffe8a06eb7797f5e453fa15723ab63ba9828e | direct NSE archive requests; includes source/retained-file provenance manifest support |

Branch existence was verified for `audit/prospective-selector-tracking`, `research/fii-dii-contract-tests-20261116`, and `research/nse-57-session-backfill`.

## 3. Crucial default-branch schedule resolution
- GitHub's official Actions documentation says scheduled workflows run only on the default branch, use the latest default-branch commit, and the workflow file must exist on the default branch.
- Therefore the schedule declared in the prospective workflow is controlled by the MAIN/default-branch YAML (blob 850b7c...), not by the shorter 10-minute branch copy (blob b0baec...). The default-branch definition has a 120-minute timeout and its own older step sequence, then checks out the audit branch for code/data.
- The configured cron `30 11 * * 1-5` is 17:00 Asia/Kolkata on weekdays. This is a configured schedule only; whether it is currently enabled or will actually run remains UNKNOWN because Actions workflow status/run metadata was not available from the connector.
- The existence of a branch copy with no push trigger and 10-minute timeout does not remove the default-branch schedule or establish that scheduled runs use the branch copy.

Official GitHub reference: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows (schedule: default branch only; latest default-branch commit; scheduled workflows may be delayed or disabled after 60 days of repository inactivity).

## 4. Additional classification
- `nse_fii_dii_capture_unit_tests.yml` blob e2c4449e79d7a1f83e896d759291b9e944215f10: workflow_dispatch, but inspected steps compile utility and run offline unit/mapping tests only; no live collection command in this workflow file.
- `nse_udiff_validator_tests.yml` blob 118a3abe914cdd30ea374ea242e53775773f79a6: push/workflow_dispatch, offline validator tests only.
- `v11_3_cost_aware_backtest_tests.yml` blob 9d0cbac5f7fa7373437cbdd6adc5f3c38832b6aa: push/PR isolated tests only; not run.
- `nse_57_backfill.yml` on main remains the earlier if:false registration stub (blob e8356ecd1fe43e858e1968a13443085c25d04d40); that PASS applies only to the default-branch stub, not the separate branch implementation.

## 5. Impact and gate decision
1. Part-4 did not capture the full execution surface: at least two additional checked-in workflow paths can invoke direct NSE collection (prospective audit workflow and branch-scoped 57-session backfill).
2. The prospective audit schedule on main is a second configured scheduled acquisition path; its workflow definition checks out the audit branch but the scheduled workflow YAML itself is the main/default-branch version.
3. The backfill branch provides a manual collection route. The branch's existence and checked-in code do not prove that any dispatch has occurred.
4. All these collection routes conflict with Part-3's current permission hold. Mark their configured execution path as VERIFIED_CONFIGURED / BLOCKED_BY_POLICY; do not claim current runtime enabled status or actual execution.
5. Future-run cancellation allowlists do not constitute a durable fail-closed permission gate.

## 6. Actions and limits
- No workflow dispatch, run cancellation, tests, code edit, branch edit, workflow edit, endpoint probe, NSE download, raw data processing, or backtest was performed.
- Workflow runtime enabled/queued/running status remains UNKNOWN. The Actions workflow metadata endpoint was unavailable via the connected GitHub read action.
- No legal opinion is offered; this is a checked-in configuration comparison against the Part-3 project permission decision.
- INR 0; no paid source; no external contact/application; no production/ranking change; Engine A–E and CORE-672 unchanged.

## 7. Required next control
- Treat the default-branch collector, default-branch prospective schedule, audit-branch prospective workflow_dispatch, and 57-session backfill branch workflow_dispatch as separate collection entry paths requiring the same fail-closed permission gate.
- Do not run any of them while the Part-3 permission hold remains unresolved.
- Any future remediation must inventory and gate all branch-specific workflow definitions, not only main. It requires explicit user authorization before changing workflow files.
- Accepted PIT rows 0; Full PIT Decision Ledger BLOCKED_NOT_BUILT; V11.4 BLOCKED_NOT_ADMISSIBLE; Fixed Rolling Backtest BLOCKED_NOT_RUN; prospective 2%-20% accuracy UNKNOWN_NOT_ACCEPTED.

Decision: PART5_ADDITIONAL_NSE_COLLECTION_PATHS_FOUND_IN_PROSPECTIVE_AUDIT_AND_57_SESSION_BACKFILL_BRANCHES__DEFAULT_BRANCH_SCHEDULE_USES_120_MINUTE_MAIN_WORKFLOW_DEFINITION__ALL_NSE_EXECUTION_REMAINS_BLOCKED_BY_PART3_PERMISSION_HOLD
