# PRECISION-WIRES V11.3 — Research Verification 108, Part-79
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — explicit replay transaction-cost unit guard
Branch: `research/part79-cost-unit-guard-20261225`
Parent: Part-78 ledger addendum `bd44b76f6f74555dea7e02b28f810ab32cacca8e`

## Decision
`PART79_COST_UNIT_EXPLICIT_PERCENTAGE_POINTS_IMPLEMENTED__8_REGRESSION_TESTS_ADDED_NOT_EXECUTED__REAL_REPLAY_BLOCKED`

## Preflight
- Re-read Part-78 report, QA, ledger addendum, replay engine and 15-test integration suite.
- Reused Part-78 full-identity and admission gates; no Part-78 PASS tests repeated.
- Part-75's unresolved cost-unit ambiguity was confirmed in the replay code: default 0.22 was stored under a generic `cost_pct` name and the CLI used `--cost-pct`, while the output manifest called the value percentage points.

## Change
- Cost input is now explicitly named `cost_pct_points`; denomination is `PERCENTAGE_POINTS`.
- CLI option is `--cost-pct-points`; the ambiguous `--cost-pct` option is no longer exposed.
- Existing numeric default 0.22 is preserved, but is not represented as a verified brokerage/tax/fee rate.
- No fraction-to-percentage conversion is inferred. For example, 0.0022 is accepted and retained as 0.0022 percentage points when explicitly supplied through the percentage-point input.
- Fail-closed validation rejects booleans, non-numeric values, negatives, NaN and infinities; zero and finite non-negative values are accepted.
- Trade rows emit `COST_PCT_POINTS`; metrics manifest emits `cost_pct_points` and `cost_unit: PERCENTAGE_POINTS`.
- Round-trip deduction remains applied once, unchanged.

## Regression coverage added (not executed)
Eight tests cover default unit declaration, no silent rescaling, zero, negative, NaN, infinity, boolean and non-numeric input.
A bounded Python 3.12 GitHub Actions workflow was added for py_compile and focused unittest execution.

## Verification and limitations
- Engine source read-back blob: `6674bd2012adbe4e134c18bc9f44ba7e8d5250c8`.
- Test source read-back blob: `816ebb385d9b71a312545f118f202a2e6f735e13`.
- Workflow source read-back blob: `965fcae805f921aa5b0fd6097679158492a43506`.
- Latest branch head at report time: `5c74e29638cd791988044c5785e455ed668350ce`.
- GitHub Actions run: NOT_OBSERVED; the connector did not expose workflow dispatch. The PR opened solely to test PR-triggered CI revealed a 74-file / 130-commit comparison against main because this research branch descends from the Part-78 research head; it was closed unmerged to avoid implying a narrow review. No CI PASS is claimed.
- Local execution of the 8 new tests: NOT_RUN. Syntax/runtime verification: NOT_RUN.
- No replay or market data was run.

## Exact state
| Item | Status |
|---|---|
| Explicit percentage-point naming and manifest unit | IMPLEMENTED |
| Legacy ambiguous CLI option removed | IMPLEMENTED |
| Invalid cost values fail closed | IMPLEMENTED in source; tests NOT_RUN |
| Eight focused regression tests | ADDED / NOT_EXECUTED |
| GitHub Actions verification | UNKNOWN / NOT_OBSERVED |
| Real-data V11.3 replay | BLOCKED_NOT_RUN |
| Written NSE permission | NOT_ESTABLISHED |
| Official calendar, PIT/ISIN and feature lineage | UNKNOWN / NOT_PROVIDED |

## Safety
Research-only branch. No market-data acquisition, external contact, merge, production modification or spend. ₹0. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged. V11.3 replay, V11.4 selector and GCR remain separate. UNKNOWN is neither PASS nor FAIL.
