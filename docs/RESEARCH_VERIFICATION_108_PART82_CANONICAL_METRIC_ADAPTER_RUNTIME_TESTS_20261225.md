# Research Verification 108 — Part-82 Canonical Eligible-Universe Adapter Runtime Tests
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Decision: PART82_CANONICAL_METRIC_ADAPTER_EXACT_SOURCE_RUNTIME_TESTS_8_OF_8_PASS__RUN553_ROW_LEVEL_REPLAY_NOT_RUN__PRODUCER_INTEGRATION_NOT_AUTHORIZED

## 1. Mandatory continuity preflight and reuse
- Read the main-branch Master Continuity Ledger (blob SHA-1: 2e97705ade56d8f0ba1cba3c86c46711b7291153) and the Part-31 report/QA on research/part31-canonical-metrics.
- Reused Part-30 producer denominator finding, Part-31 adapter and eight authored tests, Part-57 metric contract, Part-58 validator, and existing Run #416/#553 exact-Decimal reconciliation. No prior artifact ZIP was downloaded or recounted.
- Part-81's separate cost-unit CI job (Run 51806952783) was verified completed/success; it is not treated as evidence for this adapter's tests.
- Created isolated branch research/part82-canonical-metric-tests-20261225 from research/part31-canonical-metrics. No main-branch or production source change.

## 2. Exact source identity
- Adapter path: research/part31_eligible_universe_adapter.py
- Adapter Git blob SHA-1: 7d11f4a833cc6507aa0591706c63e16b26470c91 (matched fetched branch blob).
- Test path: qa/test_part31_eligible_universe_adapter.py
- Test Git blob SHA-1: 49bbcfd25d29b2240d4b807bc3e83ef079f0ffc7 (matched fetched branch blob).
- Both exact repository file contents were materialized byte-for-byte in an isolated local test directory before execution; Git blob SHA-1 was recomputed and matched for each file.

## 3. Runtime test result
- Runtime: Python 3.13.5, local isolated environment; adapter uses Python standard library only.
- Command: python -m unittest qa/test_part31_eligible_universe_adapter.py -v
- Result: 8 tests run, 8 passed, 0 failed, 0 errors.
- Covered: same eligible-population denominators and CSV/JSON serialization; Decimal threshold precision; duplicate universe keys; duplicate selected keys; selected keys outside universe; selected/universe label mismatch; missing selected labels; zero-selected/zero-positive safe handling.
- Fixtures are small deterministic unit fixtures only; they are not NSE observations or historical market data.
- This is a local exact-source runtime PASS, not GitHub Actions CI. No CI workflow for this test file was dispatched.

## 4. Acceptance boundary and unresolved high-impact work
- Part-31 adapter unit tests: PASS 8/8 (local exact-source runtime).
- Original Run #553 JSON/CSV denominator-population defect: OPEN; this test run does not fix or waive it.
- Run #553 actual row-level export replay through the adapter: NOT_RUN.
- Producer integration: NOT_AUTHORIZED / NOT_DONE.
- G0 project-specific NSE downstream-use permission: BLOCKED_NOT_ESTABLISHED.
- PIT active/eligible membership: BLOCKED; historical per-session SYMBOL+SERIES+ISIN continuity: BLOCKED.
- Official NSE raw-session evidence and January-2026 Week-2 30-session scope: not accepted by this test run.
- Exact exchange-wide session spine and fully matured H+1/H+3/H+5 labels: BLOCKED / NOT_RUN.
- Fixed rolling backtest and 2%–20% stock-capture objective: BLOCKED / NOT_VALIDATED. No stock picks or performance rates are produced.

## 5. Invariants and controls
- ₹0 spend; no NSE contact, download, endpoint probe, scraping, MII processing, or external data access.
- No synthetic market data, guessed mapping, fabricated timestamps, forward-fill, date substitution, or look-ahead.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2.0 and GCR unchanged.
- No merge, production integration, or production release.
- UNKNOWN is neither PASS nor FAIL.

## 6. Next mandatory action
Priority 100/100: only if the exact previously retained Run #553 row-level export is accessible and its original SHA-256 can be independently verified, run it through this adapter and reconcile every target's eligible rows, censored rows, positives, TP/FP/FN, precision/recall/base rate and CSV/JSON parity against the exact-Decimal source. Do not integrate into the producer without separate authorization. Do not run a market replay until G0, PIT/ISIN, source vintage, session spine and maturity gates pass.
