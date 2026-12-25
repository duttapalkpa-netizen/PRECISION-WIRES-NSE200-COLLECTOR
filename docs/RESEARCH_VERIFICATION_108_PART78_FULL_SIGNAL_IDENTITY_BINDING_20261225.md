# PRECISION-WIRES V11.3 — Research Verification 108, Part-78
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — bind replay admission and OHLC rows to full PIT identity
Branch: `research/part78-signal-identity-key-20261225`
Parent: Part-77 latest ledger commit `c44882200043beb9b224096735bb94ae3f3c2aae`

## Decision
`PART78_FULL_SIGNAL_IDENTITY_BINDING_IMPLEMENTED__15_OF_15_TESTS_PASS__PY_COMPILE_PASS__REAL_REPLAY_BLOCKED`

## Preflight
- Re-read Part-77 report, QA, ledger addendum, admission module, replay engine and the Master Continuity Ledger's project invariants.
- Part-77's 12 tests and validators were not rerun or claimed as new PASS.
- Reused Part-77's permission, official-calendar, PIT and feature-lineage admission gates.

## P0 correction
- Admission identity key is now the four-tuple `(cutoff_date, symbol, series, isin)`.
- Admission records require non-empty symbol, series and ISIN; duplicate full identities are rejected.
- Expected keys must be four-element tuples/lists; malformed, blank and duplicate expected keys fail closed.
- Replay signals CSV now requires `CUT_OFF, SYMBOL, SERIES, ISIN`.
- OHLC input now requires `SYMBOL, SERIES, ISIN`; duplicate detection uses `SYMBOL/SERIES/ISIN/DATE`.
- Replay selection filters OHLC rows by exact symbol, series and ISIN, preventing same-symbol cross-series/ISIN mixing.
- Excluded trade rows retain the requested series and ISIN fields.
- Added three regression cases: series/ISIN mismatch, missing identity field, duplicate full identity. Total focused test methods: 15.

## Verification
- GitHub Actions Run #3 / ID 51798317892: SUCCESS; head commit `d6311bffa0068ad8c1e6193cd907da0dace71dfa`.
- Python 3.12 `py_compile` PASS for both admission and replay modules; focused unittest PASS 15/15 (15 tests, 0.001s). The first run exposed one test-fixture assertion mismatch; fixture was corrected so the cutoff is inside the declared window but absent from the official-session list; rerun passed.
- Run URL: https://github.com/duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR/actions/runs/51798317892
- Engine runtime against market data: NOT_RUN.
- No real NSE data, permission document, official calendar bytes, PIT rows or feature lineage admitted.
- No backtest, stock outcome or performance metric produced.
- The test fixture's example.invalid calendar URL is synthetic fixture metadata only, not a source receipt.

## Exact state
| Gate | Status |
|---|---|
| Full signal identity binding in admission | IMPLEMENTED |
| Full identity required in signal/ohlc CSV schemas | IMPLEMENTED |
| Exact OHLC identity filtering | IMPLEMENTED |
| Focused integration tests | PASS 15/15 (Run #3) |
| Written permission | NOT_ESTABLISHED / BLOCKED |
| Official calendar receipt | NOT_PROVIDED / UNKNOWN |
| PIT Active/Eligible + historical ISIN evidence | 0 accepted rows / BLOCKED |
| Signal/feature lineage | NOT_PROVIDED / UNKNOWN |
| Real-data rolling replay | BLOCKED_NOT_RUN |

## Safety
Research-only branch. No production selector, ranking, CORE-672, Engines A–E, IPO-PLX V2.0 or GCR changes. No acquisition, external contact, merge, production deployment or spend. ₹0. UNKNOWN is neither PASS nor FAIL.
