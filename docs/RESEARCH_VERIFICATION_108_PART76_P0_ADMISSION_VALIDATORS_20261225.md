# PRECISION-WIRES V11.3 — Research Verification 108, Part-76
Date: 25-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — implement isolated fail-closed admission validators for Part-75 P0 blockers
Branch: `research/part76-p0-admission-gates-20261225`
Parent: Part-75 ledger commit `04f0fa2350e29d96a894e216b4e81b2757c01a5f`

## Decision
`PART76_P0_ADMISSION_VALIDATORS_IMPLEMENTED__14_OFFLINE_FIXTURE_TESTS_PASS__NO_MARKET_DATA_OR_REPLAY__P0_EVIDENCE_GATES_STILL_BLOCKED_PENDING_REAL_SOURCE_PROOF`

## 1. Mandatory continuity preflight
- Read the Master Continuity Ledger, Part-75 report, Part-75 QA and Part-75 ledger addendum at the exact Part-75 branch.
- Reused the Part-75 P0 findings: official session-spine verification, dated PIT identity and cutoff feature/signal lineage. No prior PASS task repeated.
- Reused Part-70's existing consolidated permission request draft; no duplicate request created and nothing sent.
- New isolated branch created from Part-75 ledger commit `04f0fa2350e29d96a894e216b4e81b2757c01a5f`.
- No default-branch, production selector, ranking, Engines A–E, CORE-672 or GCR changes.

## 2. Implementation delivered
New isolated research-only module:
- `pipeline/v11_3_replay_admission.py`
- GitHub blob SHA-1: `abb09d6e76d9625fc80177c61b0b3c2f2953c3f9`
- Local source SHA-256: `059cd5656d1d08611b049e1d406883f4691927813ca7248edc434fb9452ac994`

New deterministic regression tests:
- `tests/research/test_v11_3_replay_admission.py`
- GitHub blob SHA-1: `c9fa20d6103246580fc5ed15be0ed3b697dce0d9`
- Local test SHA-256: `f031b285d0a880c870c8bb8d3c1a8d64a3f8bf07993e371a17b9e1654874abdf`

### Gate A — official session spine
`validate_session_spine` requires canonical ISO dates, unique observed and official dates, and exact equality of observed vs official sessions inside an explicitly declared date window. It fails closed on a missing whole-market session, unexpected date, duplicate date, invalid date or empty official window. It does not fetch or authenticate the official calendar; the caller must supply an independently sourced, versioned calendar and receipt.

### Gate B — point-in-time identity
`validate_pit_identity` requires an exact symbol + series + ISIN match, exactly one effective-dated row at cutoff, explicit boolean Active and Eligible flags, `VERIFIED_PRIMARY` identity source status and a syntactically valid SHA-256. It fails closed on missing, ambiguous, inactive, ineligible or unverified identity. It does not itself validate the source document's bytes against the digest; the upstream source/receipt verifier must do that.

### Gate C — signal/feature lineage
`validate_signal_lineage` requires a real timezone-aware signal timestamp on the declared cutoff date and non-empty feature lineage. Every feature must carry its name, maximum source timestamp, availability timestamp, source reference and SHA-256. Any source observation or availability timestamp later than the signal timestamp is rejected; naive timestamps, missing hashes/references and duplicate feature names are rejected.

## 3. Offline regression results
Executed locally with Python standard-library unittest; no market data, network or NSE files were read.

- Test methods: 14
- Passed: 14
- Failed: 0
- Errors: 0
- `py_compile`: PASS for module and test file
- Runtime: approximately 0.001 seconds for the unit suite

Coverage includes:
- exact official session spine PASS;
- missing whole-market session FAIL;
- unexpected session FAIL;
- duplicate observed/official sessions FAIL;
- unique effective PIT identity PASS;
- inactive/ineligible, missing/ambiguous identity and invalid digest FAIL;
- cutoff-safe signal lineage PASS;
- post-cutoff source and post-cutoff availability FAIL;
- timezone-naive timestamp FAIL;
- missing digest/reference and duplicate feature lineage FAIL.

All dates, symbols, ISINs and hashes in the test file are isolated toy fixtures used only to test validator behavior. They are not NSE observations, market evidence, performance data or stock outcomes.

## 4. Important integration boundary
- The new module is deliberately not wired into `pipeline/v11_3_cost_aware_backtest.py` in this Part. The existing replay engine remains unchanged.
- The validators are admission primitives, not proof that any real dataset passes. No real official NSE calendar, PIT source file, ISIN history, signal manifest or feature lineage was supplied/validated in this Part.
- The validators do not acquire data, establish legal permission, validate all source bytes, check circuits/liquidity, resolve +2/+15 target horizons, or replace independent ledger reconciliation.
- Existing Part-75 engine acceptance therefore remains NOT_ACCEPTED. Market-data rolling backtest remains BLOCKED_NOT_RUN.

## 5. Exact status
| Item | Status |
|---|---|
| Isolated session-spine validator | IMPLEMENTED; fixture tests PASS |
| Isolated PIT identity validator | IMPLEMENTED; fixture tests PASS |
| Isolated signal lineage validator | IMPLEMENTED; fixture tests PASS |
| Offline regression suite | 14/14 PASS |
| Real official session calendar verified | NOT_PROVIDED / UNKNOWN |
| Real PIT Active/Eligible + SERIES/ISIN | 0 accepted rows / BLOCKED |
| Real signal/feature provenance | NOT_PROVIDED / UNKNOWN |
| V11.3 replay integration | NOT_DONE |
| V11.3 engine acceptance | NOT_ACCEPTED |
| NSE raw files / receipts / SHA-256 | 0 / 0 / 0 new |
| Market-data rolling backtest | BLOCKED_NOT_RUN |
| External contact / workflow dispatch / spend | NONE / NONE / ₹0 |

## 6. Next action
After separate approval, add an integration wrapper that invokes all three validators before the existing replay engine, while keeping the engine research-only. Then add unit tests proving the replay refuses to start whenever any gate is absent or fails. Do not run it against NSE market data until the applicable legal/use gate, source receipts, official session calendar, PIT and ISIN continuity evidence are independently accepted.

## 7. Invariants
No raw market data, synthetic market observations outside isolated unit fixtures, forward-fill, guessed mapping, fabricated timestamp, look-ahead, endpoint probing, automated collection, paid API, spend, external contact, workflow dispatch, merge or production modification. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR remain unchanged. V11.3 replay, V11.4 selector and GCR remain separate. UNKNOWN is neither PASS nor FAIL.

## Decision
`PART76_P0_ADMISSION_VALIDATORS_IMPLEMENTED__14_OFFLINE_FIXTURE_TESTS_PASS__NO_MARKET_DATA_OR_REPLAY__P0_EVIDENCE_GATES_STILL_BLOCKED_PENDING_REAL_SOURCE_PROOF`
