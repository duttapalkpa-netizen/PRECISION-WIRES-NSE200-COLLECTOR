# PRECISION-WIRES V11.3 — Research Verification 108, Part-75
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — independent static audit of the isolated V11.3 cost-aware replay engine
Branch: `research/part75-v11-3-replay-static-audit-20261225`
Parent: Part-74A ledger commit `52f7879816c928d8c0d46e4a3c50b841549bb2ca`

## Decision
`PART75_STATIC_AUDIT_COMPLETE__V11_3_REPLAY_NOT_ACCEPTED__P0_SESSION_PIT_AND_CUTOFF_PROVENANCE_GAPS__NO_DATA_BACKTEST_OR_PRODUCTION_CHANGE`

## 1. Continuity preflight and evidence reuse
- Re-read Part-74 report and both Part-74 ledger addenda; reused the Part-69 to Part-73 legal/data gate chain and Part-70 written permission request package. Did not create another external-contact request and did not repeat previous MII/PIT/ISIN or raw-file tasks.
- Part-74 report blob SHA-1: `c24b86d97fd2d8ab7bb9d8a72ac855cde84cee3b`.
- Part-74 ledger addendum blob SHA-1: `082613e24d65aa540347f0ce721d37c4898ef9bd`.
- Part-74A supplemental SEBI 2026 addendum blob SHA-1: `f233c33254b442e8c398371be44f40a465381ff4`.
- Existing V11.3 engine: `pipeline/v11_3_cost_aware_backtest.py`, blob SHA-1 `32b556717dab70d0b37de69a6e3d98105edd1702`.
- Existing engine tests: `tests/research/test_v11_3_cost_aware_backtest.py`, blob SHA-1 `e8e0cae0fdbd86ef199fed63dd9c23ad6f80a045`.
- Existing test workflow: `.github/workflows/v11_3_cost_aware_backtest_tests.yml`, blob SHA-1 `9d0cbac5f7fa7373437cbdd6adc5f3c38832b6aa`.
- Frozen V11.3 contract: `docs/V11_3_COST_AWARE_ROLLING_BACKTEST_RESEARCH_CONTRACT_20261115.md`, blob SHA-1 `d06734cce715eacc609d663bead7e1853af5a79f`.
- The existing unit-test file contains 10 test methods. The workflow is push/PR path-triggered, has a five-minute timeout, and runs only this research replay unit-test file. No workflow was dispatched or triggered in this Part.

## 2. Static implementation findings

### Confirmed implemented mechanics
- Round-trip cost defaults to 0.22 percentage points and is deducted once from gross return: lines 9, 75.
- The replay selects future dates after cutoff and uses the first global future date as next-session OPEN entry: lines 35–42.
- It requires all symbol rows for the selected future dates; missing symbol-session rows are excluded rather than filled: lines 44–50.
- OHLC validity and positive traded quantity are checked: lines 13–18, 48–50.
- Stop gap, same-bar stop-first, intraday HIGH target, and horizon-final CLOSE exit are coded: lines 62–72.
- The manifest discloses slippage is not modelled and records input data/signals SHA-256: lines 126–129.
- Existing 10 tests cover cost deduction, stop-first ambiguity, stop-gap fill, horizon-close exit, missing symbol-session, immature horizon, zero volume, invalid costs, invalid target/horizon and duplicate symbol-date rejection.

### P0 — blockers to acceptance
1. **No authoritative exchange-session spine.** The engine derives its global session list from dates present in the supplied OHLC file (`sorted(parsed_dates.unique())`, line 35). It does not load or verify an official NSE session calendar. If a complete market date is missing from the file, later sessions can be compressed and the nominal H+1/H+3/H+5 horizon can be wrong. A missing symbol row is rejected, but a missing whole-market session cannot be detected by this code alone.
2. **No PIT universe or identity proof.** Required input columns are only SYMBOL, DATE, OHLC and quantity (line 11). There is no SERIES, ISIN, dated Active/Eligible status or point-in-time membership check. The engine cannot independently establish that the symbol was eligible at cutoff T or that the security identity is continuous.
3. **No cutoff-feature/signal provenance or leakage guard.** The replay reads a signal file with CUT_OFF and SYMBOL (lines 97–100) but does not verify feature timestamps, signal-generation commit/config, source vintage, or that each feature used only data available at cutoff. `SIGNAL_TIMESTAMP` is generated as the cutoff date at midnight (line 76), not sourced from an actual signal timestamp. The engine cannot prove no look-ahead from the input signal file.

### P1 — material contract gaps
4. **Cost unit guard absent.** Any finite non-negative `cost_pct` is accepted (lines 22–23). The frozen contract requires percentage-point units and explicitly rejects ambiguous input such as 0.0022 when the configured unit is percentage points. Current code would accept 0.0022 silently.
5. **Target coverage is incomplete relative to the programme objective.** `TARGETS` contains only (+5,H+1), (+10,H+3), (+20,H+5) (line 10). It does not generate +2% or +15% target rows. The existing contract's three-target specification and the programme's broader 2%–20% capture reporting must be reconciled explicitly; do not silently assign horizons to +2/+15.
6. **Execution restrictions are not represented.** The engine rejects zero-volume bars but does not establish circuit/price-band lock, executable liquidity, auction/odd-lot restrictions or actual fill availability. Such rows cannot yet be called verified executable trades.
7. **Reproducibility manifest is incomplete.** It stores input paths and input hashes, package versions and selected assumptions, but does not store Git commit SHA, script SHA-256, config/parameter hash, source URL/retrieval receipt, official calendar version, PIT universe version, unique session count, cutoff range, row-key provenance or a unique run ID.
8. **Metrics are below the frozen acceptance contract.** Current output provides signal/executable/excluded counts, exclusion reasons, gross hit rate, target exit rate, net-profitable target exit rate and mean/median net return. It omits required net-return quantiles, win/loss ratio, average win/loss, expectancy, MAE/MFE, confidence intervals/cutoff dispersion, cost sensitivity at 0.00/0.22/0.44, and independently reconciled eligible/matured denominators.
9. **Target-hit field semantics are mixed.** Per-trade `TARGET_HIT` is true only when exit reason is TARGET and net return is non-negative (line 80). This combines gross target execution with net profitability. Keep separate fields for `TARGET_TOUCHED_OR_EXITED` and `NET_PROFITABLE` in any accepted schema.

### P2 — robustness / explicit assumption gaps
10. **Volume finiteness is not explicitly checked.** `_valid_bar` checks positive quantity but does not explicitly reject positive infinity. Add a finite numeric guard before treating quantity as valid.
11. **Gap-through-target execution is an assumption.** If the session opens above target, code assumes exit at the open (`max(target, open)`, line 69). This needs a documented order type/fill assumption and must not be described as a guaranteed fill.
12. **Slippage and market impact remain unmodelled.** The manifest discloses this; net returns are therefore net only of the simplified 0.22% cost assumption, not a fully executable all-in return.

## 3. Existing unit-test coverage — what is not tested
The current 10 tests do not cover:
- official session-calendar mismatch or a missing whole-market session;
- cutoff-date PIT Active/Eligible membership and SERIES+ISIN identity;
- post-cutoff feature/signal perturbation and signal timestamp provenance;
- rejection of 0.0022 under percentage-point cost units;
- +2% and +15% target coverage / horizon mapping;
- circuit/price-band or non-executable liquidity conditions;
- source URL/vintage/manifest provenance and script/config hash;
- positive-infinite quantity rejection;
- target-hit versus net-profitable field separation;
- 0.00/0.22/0.44 cost sensitivity and ledger-to-metric denominator reconciliation.

These are identified coverage gaps, not claimed test failures. No new test was run in this Part.

## 4. Policy / authorization reconciliation (Parts 69–74)
- Part-69 correctly identified that the project's declared speculative swing-momentum purpose is outside the stated no-cost academic research-data description; institutional affiliation alone would not cure that purpose mismatch.
- Part-71/72/73 narrowed the position: SEBI's public regulatory-disclosure/value-addition framework may apply to qualifying publicly disclosed datasets; that does not settle every dataset's terms or NSE Terms clause 8's separate simulation wording.
- Part-70 already contains the transparent NSE permission-scope request draft addressed to `nseri@nse.co.in` and `dl-epr-all@nse.co.in`, marked NOT_SENT. Part-74's separate clarification draft is duplicative and must be reconciled into the Part-70 request rather than sending two separate requests.
- Part-74A's SEBI 08-May-2026 circular sets 30-day sharing/usage lag for investor education/awareness and a narrowly stated one-day NISM simulation-lab exception. It does not grant this project the NISM exception or resolve private speculative historical backtesting.
- No request was sent, no external contact was made, and no legal clearance is claimed. Sending the existing consolidated request still requires explicit user approval.

## 5. Status
| Item | Status |
|---|---|
| V11.3 source static review | COMPLETE |
| Existing unit tests | 10 methods inspected; runtime NOT_RUN in Part-75 |
| V11.3 engine acceptance | NOT_ACCEPTED |
| Official session spine | NOT_VERIFIED_BY_ENGINE |
| PIT Active/Eligible + SERIES/ISIN | NOT_IMPLEMENTED / NOT_PROVEN |
| Cutoff signal provenance / no-look-ahead | NOT_PROVEN |
| Cost unit guard | FAIL — missing |
| +2% / +15% target rows | NOT_IMPLEMENTED |
| Execution/circuit checks | NOT_IMPLEMENTED |
| Manifest and metric acceptance | PARTIAL |
| New NSE raw data / receipts / SHA-256 | 0 / 0 / 0 |
| Market-data rolling backtest | BLOCKED_NOT_RUN |
| External contact / workflow dispatch / spend | NONE / NONE / ₹0 |

## 6. Next safe action
1. Keep the engine blocked; do not run it on NSE data.
2. After separate approval, implement only isolated research-branch fixes and deterministic unit tests for cost units, authoritative session spine, PIT identity, cutoff provenance, target semantics, and manifest completeness. Do not alter production selector/ranking/engines.
3. Reconcile the Part-74 clarification questions into the existing Part-70 permission request. Do not send without the user's explicit approval.
4. Only after written permission/use scope and source/session/PIT/ISIN gates pass, consider a market-data rolling backtest. No performance claim before independent ledger reconciliation.

## 7. Invariants
No raw market data, synthetic market observations, forward-fill, guessed mapping, fabricated timestamp, look-ahead, endpoint probing, automated collection, paid API, spend, external contact, workflow dispatch, merge or production modification. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR remain unchanged. V11.3 replay, V11.4 selector and GCR remain separate. UNKNOWN is neither PASS nor FAIL.

## Decision
`PART75_STATIC_AUDIT_COMPLETE__V11_3_REPLAY_NOT_ACCEPTED__P0_SESSION_PIT_AND_CUTOFF_PROVENANCE_GAPS__NO_DATA_BACKTEST_OR_PRODUCTION_CHANGE`
