# PRECISION-WIRES V11.3 — Research Verification 108, Part-77
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — wire Part-76 admission gates into the research replay entrypoint
Branch: `research/part77-v11-3-replay-admission-integration-20261225`
Parent: Part-76 ledger addendum commit `884ae94a64467b3aac958c83afc62299cf34e39c`

## Decision
`PART77_REPLAY_ENTRYPOINT_FAIL_CLOSED_ADMISSION_WIRED__OFFLINE_GATE_LOGIC_CHECKS_PASS__ENGINE_RUNTIME_TESTS_NOT_EXECUTED__REAL_DATA_REPLAY_BLOCKED_BY_PERMISSION_AND_EVIDENCE`

## 1. Mandatory continuity preflight
- Re-read the Master Continuity Ledger and Part-76 report, QA and ledger addendum; re-read the exact Part-76 validators and existing replay engine before editing.
- Reused Part-76 session-spine, PIT identity and signal/feature-lineage validators; no repeated Part-76 fixture tests.
- Ledger's latest NSE policy gate still records written permission NOT_ESTABLISHED, PIT accepted rows 0, historical session-wise ISIN continuity rows 0, and rolling replay BLOCKED_NOT_RUN.
- No production selector, ranking, Engines A–E, CORE-672, IPO-PLX or GCR code was changed.

## 2. Implementation
- Extended `pipeline/v11_3_replay_admission.py` with `validate_replay_admission`: requires schema version 1.0, explicit `VERIFIED_WRITTEN_PERMISSION`, official-calendar receipt reference + SHA-256, exact official-vs-observed session spine, exact signal-key coverage, one effective PIT identity per signal, and cutoff-safe feature lineage.
- Wired `pipeline/v11_3_cost_aware_backtest.py` to require an `--admission` JSON manifest. Before any trade simulation, it hashes the exact OHLC and signal input bytes, compares both hashes to the manifest, derives the observed session spine, and validates every signal's admission record. Missing/extra signal keys, absent permission, calendar/PIT/lineage failures or input-byte mismatch stop execution.
- The admission result is embedded in the output metrics manifest. The engine remains research-only; no selector or live-trading behavior is introduced.
- Added `tests/research/test_v11_3_replay_admission_integration.py` with seven focused cases: one complete admission PASS and fail-closed cases for missing written permission, missing calendar receipt, missing session, signal-key mismatch, missing PIT identity and post-cutoff feature availability.

## 3. Verification and limitations
- A separately reconstructed logic-level harness exercised the same admission contract: positive case PASS and six negative cases rejected (6/6 expected outcomes).
- The newly committed repository unittest file was NOT executed in the repository runtime. The modified replay engine was NOT executed or bytecode-compiled in this environment. Therefore repository test-suite PASS and engine runtime integration PASS are NOT_CLAIMED.
- No real written permission, official calendar receipt, dated PIT rows or signal/feature lineage was supplied. The literal permission gate intentionally rejects the current project state.
- The SHA-256 fields on the calendar/PIT/feature evidence are format-checked by the admission layer; independent verification of those source bytes remains an upstream evidence responsibility. The two replay input files are byte-hashed and matched directly by the engine.
- No NSE data was read, no backtest/replay was run, and no stock outcome or performance metric was generated.

## 4. Exact status
| Item | Status |
|---|---|
| Part-76 three validators reused | PASS (no repeat execution claimed) |
| Complete admission orchestrator | IMPLEMENTED |
| Replay entrypoint admission wiring | IMPLEMENTED |
| Input data/signals byte-hash binding | IMPLEMENTED |
| Repository integration unittest | ADDED / NOT_EXECUTED |
| Logic-level positive/negative harness | 1 PASS + 6 fail-closed / PASS |
| Engine runtime integration | NOT_EXECUTED |
| Written permission | NOT_ESTABLISHED / BLOCKED |
| Real official calendar receipt | NOT_PROVIDED / UNKNOWN |
| Dated PIT Active/Eligible + ISIN evidence | 0 accepted rows / BLOCKED |
| Real signal/feature lineage | NOT_PROVIDED / UNKNOWN |
| NSE raw files / receipts / new SHA-256 | 0 / 0 / 0 |
| Market-data rolling backtest | BLOCKED_NOT_RUN |
| Merge / production integration / workflow dispatch | NONE |
| Spend | ₹0 |

## 5. Safety and invariants
No market-data acquisition, synthetic market data, forward-fill, guessed mapping, fabricated timestamps, look-ahead, endpoint probing, paid API, external contact, workflow dispatch, merge or production change. No attempt to bypass NSE's written-permission requirement. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR remain unchanged. V11.3 replay, V11.4 selector and GCR remain separate. UNKNOWN is neither PASS nor FAIL.

## Next admissible action
Obtain and independently verify written permission expressly covering this speculative research/simulation use, plus actual official calendar, dated PIT/ISIN and feature-lineage evidence. Then run the repository integration tests in a controlled offline environment; only after all gates pass may an independently approved research replay be considered.
