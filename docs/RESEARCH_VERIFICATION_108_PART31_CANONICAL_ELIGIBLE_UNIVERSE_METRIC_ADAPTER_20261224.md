# Research Verification 108 — Part-31 Canonical Eligible-Universe Metric Adapter (24-Dec-2026)

## Decision
PART31_RESEARCH_ONLY_ROW_LEVEL_METRIC_ADAPTER_CREATED__STATIC_CONTRACT_REVIEWED__UNIT_TEST_EXECUTION_NOT_RUN__PRODUCER_INTEGRATION_NOT_AUTHORIZED

## Mandatory preflight and reuse
- Re-fetched the current Master Continuity Ledger before work; exact ledger blob SHA-1: 23b3d8c62618f604679a0c6ee2a1bb69cb318dd9.
- Reused Part-30 producer source identity and denominator defect, Part-57 aggregate-count contract, Part-58 offline validator, and Parts 82/83 exact Run #553 reconciliation. No artifact ZIP redownload, data rebuild, raw NSE acquisition, or duplicate aggregate audit.
- Main branch and production pipeline were not modified. Work was isolated on branch research/part31-canonical-metrics.

## Implementation
- Added research/part31_eligible_universe_adapter.py. It accepts an already-exported eligible universe and selected rows; does not acquire data, rank securities, fit models, call NSE, or import production selectors.
- Canonical row identity is CUT_OFF+SYMBOL. Duplicate keys, blank keys, selected rows outside the universe, selected/universe label mismatch, missing selected labels, invalid/non-finite numeric labels, and TP greater than eligible positives fail closed.
- Uses Decimal parsing and exact >= thresholds for T5_H1, T10_H3, T20_H5. Missing forward labels are censored UNKNOWN, not negatives.
- Universe positives, selected TP, FP, FN, precision, recall and base rate are calculated from the same eligible row-level population. Raw date-only population is not accepted as a denominator input.
- CSV and JSON serialize the same canonical metric rows; no separate metric recomputation occurs.
- Added qa/test_part31_eligible_universe_adapter.py with eight small unit tests covering conservation, censored labels, Decimal threshold semantics, duplicate keys, outside-universe selection, label mismatch, missing selected labels and zero denominators. Test fixtures are explicitly tiny unit fixtures, not market observations.

## Validation boundary
- Static implementation review: PASS.
- Test cases authored: 8. Test fixture corrected so selected rows have complete forward labels; final test blob SHA-1 49bbcfd25d29b2240d4b807bc3e83ef079f0ffc7.
- Unit-test execution: NOT_RUN in this task; no GitHub Actions workflow was dispatched. Therefore runtime test result is UNKNOWN, not PASS.
- Integration into pipeline/walk_forward_backtest.py: NOT_DONE. The original producer's denominator defect remains open until a separately authorized integration and end-to-end validation.
- Run #553 historical aggregate counts are not re-computed or represented as new test output. Previously reconciled counts remain as recorded in Part-30.
- No actual Run #553 artifact rows were fed into this adapter during Part-31; no new performance metric is claimed.

## Permission and project gates
- G0 project-specific NSE permission: BLOCKED_NOT_ESTABLISHED.
- PIT membership and historical per-session ISIN continuity: BLOCKED.
- Exchange-wide valid session spine / matured H+1/H+3/H+5 labels: BLOCKED / NOT_RUN.
- Fixed rolling backtest and stock-capture objective: BLOCKED / NOT_VALIDATED.
- No NSE contact/application, download, endpoint probe, member-extranet access, raw MII processing, simulation/backtest, workflow dispatch, production modification, merge, or spend. ₹0.

## Git evidence
- Branch: research/part31-canonical-metrics (created from main).
- Adapter file commit: 840aa34a5c70fdafaf189d69718cbb0716770eeb (final adapter blob SHA-1 7d11f4a833cc6507aa0591706c63e16b26470c91).
- Initial test file commit: b9facf3f5cc7d2ef9688cd69fbf3b085f926a6c2.
- Test expectation correction commit: 765312ca49a2e18aa53983ea5a3eac46666368e4; final fixture correction commit f455b01f041916a6ce8f9452b46f839389220a48.
- Adapter path: research/part31_eligible_universe_adapter.py
- Test path: qa/test_part31_eligible_universe_adapter.py
- No branch merge or production integration.

## Next critical action
Run the eight unit tests in an isolated, non-production environment, then feed only the previously authorized/available Run #553 row-level exports through the adapter and reconcile every integer count and CSV/JSON value against the exact Decimal validator. Producer integration requires separate explicit approval and must remain isolated from production engines. Do not claim empirical stock-selection success until G0, PIT, session maturity and independent backtest gates pass.

## Invariants
₹0; official/free sources only; no synthetic market data, guessed mappings, fabricated timestamps, forward-fill, look-ahead leakage or proxy substitution. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.
