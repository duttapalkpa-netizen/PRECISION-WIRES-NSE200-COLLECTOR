# PRECISION-WIRES V11.3 — Research Verification 108, Part-4
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — NSE collection automation / permission-control static audit

Decision: PART4_DEFAULT_BRANCH_NSE_COLLECTOR_HAS_CONFIGURED_AUTOMATIC_AND_MANUAL_EXECUTION_PATHS_CONFLICTING_WITH_PART3_PERMISSION_HOLD__NO_EXECUTION_OR_MUTATION_PERFORMED

## 1. Mandatory continuity preflight
- Re-fetched default-branch Master Continuity Acceptance Ledger; current blob SHA: 735d7a54bf357fbcc5eb81a29bbc8b6062b05d78.
- Re-read Part-3 report (blob SHA ab08cb542909466bcc17baab1c94ab0e9bbb919b) and QA (blob SHA 6d0e445a94fff59299a2040086e6e839978bea83).
- Reused Part-1/2/3 MII, source-receipt and intended-use findings. Reused existing Parts 73–91 and 80–81 artifacts where listed; no repeat of raw payload, MII semantics, rolling-backtest logic, Engine A–E, CORE-672, or prior static replay audit.
- Targeted Library search found no new exact original MII specification, Annexure-10 attachment or Part-91 source receipt. Existing Library archive and prior discovery results were not treated as new evidence.

## 2. Static files inspected (read-only)
| File | Git blob SHA | Finding |
|---|---|---|
| .github/workflows/nse_collector.yml | f1b87584fd2b859c7b0e57f60804f0ab0b47a423 | Configured workflow_dispatch, push to main, weekday cron; job invokes NSE download and subsequent research pipeline |
| collector/nse_download.py | 1450b0ad5f577187c426f4be42cf9e65fce1d816 | Direct requests to NSE archive hosts; writes normalized historical session files |
| .github/workflows/nse_57_backfill.yml | e8356ecd1fe43e858e1968a13443085c25d04d40 | Default-branch registration job has if:false; inert on main as written |
| .github/workflows/cancel_accidental_nse_runs.yml | 68e685d9e89f983fab1894f04dc4c798eacd6210 | Cancels a fixed list of historical run IDs; not a general future-run permission gate |
| .github/workflows/nse_cancel_accidental_probe_run.yml | 98b7ab6ba4243dbbba07289042186c9f53274d3f | Also cancels a fixed list of historical run IDs; not a general future-run permission gate |
| .github/workflows/v11_3_cost_aware_backtest_tests.yml | 9d0cbac5f7fa7373437cbdd6adc5f3c38832b6aa | Push/PR path-triggered isolated unit-test workflow; no test was run |

## 3. Verified static control findings
1. The default-branch NSE collector workflow declares three trigger classes: manual workflow_dispatch, push to main (subject to paths-ignore), and cron schedule 30 4 * * 1-5 UTC.
2. Its job has no visible job-level false guard or explicit permission/authorization condition in the inspected YAML.
3. The first substantive acquisition step runs `python collector/nse_download.py --sessions 200`; the script contains direct requests to NSE archive hosts and writes local raw/normalized files.
4. The same workflow then runs data building, QA, walk-forward, the existing A–E pipeline, IPO-PLX, context/live acquisition, risk modifier, 672 diagnostics and final selection.
5. Part-3's current permission decision explicitly keeps NSE website simulation/backtest and automated collection BLOCKED pending an applicable written permission basis. Therefore the configured main collector entry paths are a high-severity control mismatch with the current project gate.
6. The default-branch backfill stub is explicitly disabled by `if: false`; this PASS is not expanded into a claim about other branches.
7. The two cancellation workflows are run-ID allowlists, not durable prevention controls for future run IDs. Their presence does not neutralize the collector's configured triggers.

## 4. Important limits
- The GitHub workflow metadata/runs endpoint could not be retrieved through the available read connector. Consequently, whether `nse_collector.yml` is currently enabled, whether a schedule is actively registered, and whether any run is queued/in progress are UNKNOWN.
- This is a static source/configuration audit only. No workflow dispatch, run cancellation, test, code edit, branch edit, data download, endpoint probe, or backtest was performed.
- The finding does not assert a legal conclusion; it compares the checked-in automation configuration with the already-recorded Part-3 permission hold.

## 5. Required disposition
- Keep Part-3 permission hold authoritative. Do not dispatch, schedule, or manually run the default-branch collector for NSE collection/simulation while permission remains unestablished.
- Treat configured main-branch collector triggers as BLOCKED_BY_POLICY / remediation required, not as permission PASS.
- Do not alter production workflows or disable anything in this task: the prior project rules prohibit workflow/code changes without explicit authorization. A separately authorized remediation should add a fail-closed permission gate and verify the workflow's actual enabled state before any future execution.
- Continue to mark accepted PIT rows = 0, Full PIT Decision Ledger = BLOCKED_NOT_BUILT, V11.4 = BLOCKED_NOT_ADMISSIBLE, Fixed Rolling Backtest = BLOCKED_NOT_RUN, and prospective 2%-20% accuracy = UNKNOWN_NOT_ACCEPTED.

## 6. Invariants and actions
- INR 0; no paid API/licence; no external contact or application; no NSE download or automated collection; no endpoint probe; no raw processing; no tests; no code/workflow/production/ranking changes; no workflow dispatch/cancellation; no Engine A–E rebuild; CORE-672 unchanged.
- UNKNOWN remains distinct from PASS and FAIL.

Next admissible action: obtain explicit user authorization for a narrowly scoped fail-closed workflow remediation, or continue permission-independent static review. Do not use the collector before the permission gate is resolved.
