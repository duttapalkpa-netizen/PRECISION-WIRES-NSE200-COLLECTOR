# Research Verification 108 — Part-16 Part-15 Failure Root-Cause and Branch-Integrity Audit
Date: 2026-12-23 (Asia/Kolkata)
Review mode: Read-only GitHub source/diff/QA review. No code or test execution.

## 1. Scope and preflight
- Re-read the Master Continuity Ledger: `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md`, blob SHA `784ad952c8d3bdfde15d6cd28012e8993a126a26`. Its header says last reconciled 2026-12-20 and its latest appended Research Verification 108 section is Part-11; Part-15 evidence was therefore reconciled directly from its exact GitHub QA artifact rather than assumed present in the ledger.
- Re-read Part-14 QA `qa/results/part14_direct_entrypoint_bypass_reconfirmation_qa_20261223.json`, blob SHA `7262b060f37d2c8b54f7012c092d2e9bece41ee8`.
- Re-read Part-15 QA `qa/results/part15_isolated_direct_entrypoint_guard_qa_20261223.json`, blob SHA `7d6f95487c12b0ed64b03a10dc9ac3c5acb42946`.
- Reused prior PASS results. No repeat of the 22-test Part-12 PASS suite; no Engine A–E, CORE-672, raw NSE, PIT, or backtest work.

## 2. Static root cause of Main-copy workflow failures
The Main-copy workflow run `51374811344`, job `158728847023`, failed in the pre-existing `tests/test_permission_gate.py` suite. The Part-15 regression suite was skipped by normal fail-fast workflow sequencing. The original test file blob is `d0b032afb2c009ff49367d95fbe95d7feeb07bb1` on both Main and the Part-15 Main-copy branch; Part-15 did not modify it.

### Failure A — future-effective fixture has an invalid permission window
- `fixture()` sets `expires_at` to `2027-01-01T00:00:00Z`.
- `test_09_future_permission_denies` changes `effective_at` to the exact same timestamp, `2027-01-01T00:00:00Z`.
- The unchanged permission evaluator rejects `expires <= effective` as an invalid window and returns `SCHEMA_UNSUPPORTED` before it can return `NOT_YET_EFFECTIVE`.
- Static root cause: test fixture contradiction, not a demonstrated Part-15 collector regression.
- No proposed fixture correction was applied in Part-16.

### Failure B — Main suite invokes a collector file absent from Main
- `test_21_direct_collector_denies_before_output_or_network` unconditionally invokes both `collector/nse_download.py` and `collector/nse_backfill_57.py`.
- The second path is absent from Main (GitHub contents lookup returned NOT_FOUND). The Main workflow therefore receives Python exit code 2 (file not found), not the expected permission-denial exit code 77.
- The backfill collector is present on the separate `research/nse-57-session-backfill` branch, blob SHA `6c15fc0c3dd5879a2ca03722d51992dea4f4b954`; its presence on that separate branch does not make it available in a Main-based checkout.
- Static root cause: branch/suite scope mismatch. A future repair should make the test inventory branch-aware or keep the backfill test in a workflow checking out the branch that contains the script. No repair was applied.

## 3. Part-15 source and test re-review
- Main-copy collector diff commit `87e76a8a6edb988b96f5d00e936eb5804c04d262`: existing permission call retained; module-scope `requests` import removed and deferred until after the gate returns ALLOW.
- Audit-copy collector diff commit `e63afa06c1ab1dbda275d71f723e8bc48f9ee665`: shared fail-closed permission gate added before argument parsing, HTTP-client import, output directory creation and session/bootstrap setup.
- New regression test blob `bfbe45f2af04f63c3568554aa0e65b576907bdb0` includes a fake HTTP module marker and asserts DENY (exit 77), no HTTP-client import, no HTTP call, and no output directory.
- Audit-copy workflow run `51374708377`, job `158728490286`: 2/2 Part-15 regression tests PASS. This result is reused, not rerun.
- Main-copy workflow run `51374811344`, job `158728847023`: 20/22 existing permission-gate tests passed; failures A and B above; Part-15 regression suite SKIPPED. Main-copy Part-15 regression outcome remains NOT_RUN.

## 4. Branch-integrity and safety recheck
- Main baseline commit: `0567d7cceb08189d6da31f99bf187fad274e53b9`; Part-15 Main-copy branch remains based on it, ahead 6 / behind 0 after its QA artifact commit.
- Audit baseline commit: `d063905d27fa186135d45320723b5713499ae401`; Part-15 Audit-copy branch remains based on it, ahead 4 / behind 0 after its QA artifact commit.
- Re-fetched original Main collector blob SHA `21f826f4ee5ff401112b3c58f5f5a9216bf7d82f`; unchanged from Part-14 baseline.
- Re-fetched original Audit collector blob SHA `1f5ffe8a06eb7797f5e453fa15723ab63ba9828e`; unchanged from Part-14 baseline.
- Permission register blob SHA `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision remains `BLOCKED`.
- No merge, PR merge, production integration, deployment, branch force-push, destructive rollback, or direct Main/Audit mutation.

## 5. Part-16 execution accounting
- Static source/diff/QA inspection: completed.
- Tests executed in Part-16: 0 (read-only scope).
- Workflow dispatches in Part-16: 0.
- NSE network requests/downloads/scraping: 0.
- Raw-data processing/backtests: 0.
- External contact/application: 0.
- Spend: INR 0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E and CORE-672: unchanged.

## 6. Acceptance and decision
- Part-15 Main-suite failure root causes statically identified: PASS.
- Part-15 source diffs and test-run evidence reconciled: PASS.
- Main/Audit original branch collector integrity rechecked: PASS.
- Part-15 Audit-copy regression result: PASS (2/2; reused).
- Part-15 Main-copy regression result: NOT_RUN (skipped after pre-existing suite failures).
- Separate independent human review: NOT_RUN.
- Part-15 overall: PARTIAL / BLOCKED; not promoted to PASS.
- Part-16 decision: `PART16_READ_ONLY_FAILURE_ROOT_CAUSE_AND_BRANCH_INTEGRITY_AUDIT_COMPLETE__PART15_REMAINS_PARTIAL_BLOCKED__NO_REMEDIATION_OR_TEST_RERUN`.

Next admissible step: obtain explicit authorization for a narrowly scoped offline-only correction to the two pre-existing Main suite defects, then run the affected test suite in an isolated branch. Do not run any NSE collection or backtest without independently evidenced applicable written permission. Do not merge or deploy until all required tests and a separate review pass.
