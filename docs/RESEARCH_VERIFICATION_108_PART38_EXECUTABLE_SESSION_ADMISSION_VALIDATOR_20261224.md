# PRECISION-WIRES V11.3 — Research Verification 108, Part-38: Executable Session Admission Validator & Special-Session Correction

Date: 24-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Branch: research/part38-executable-session-admission-validator
Scope: Implement an isolated research-only fail-closed validator, execute adversarial tests, and correct Part-36's overbroad Sunday rejection using already-retained official NSE special-session circular evidence. No NSE access, production integration, or backtest.

## 1. Mandatory continuity preflight
- Re-fetched Part-37 ledger blob `de1ed469873288fdcd8cd9ff88ecb859051e6931`, report blob `a5020bdb03de262c868345107bbdc2266f5bbe96`, and QA blob `3cb6c3885e56422d27dd25820cc32eac932a37d6`.
- Reused Part-37 fail-closed rule contract and Part-36 raw-byte/member hashes; did not rerun prior archive extraction or structural checks.
- Inspected existing Part-29 official special-session evidence gate, source evidence registry and Part-31 raw archive intake report. Those records establish official NSE Capital Market special live sessions on both Sundays:
  - 01-Feb-2026: NSE/CMTR/72349, dated 16-Jan-2026.
  - 08-Nov-2026: NSE/CMTR/76941, dated 19-Oct-2026.
- Part-29 source registry itself recorded security EOD raw files absent from the earlier 200-file archive (0/2 hash-verified at that time). Part-31 subsequently found user-supplied archive members for both dates and recorded their hashes/structural QA. These are distinct evidence layers.

## 2. Critical correction to Part-36 / Part-37 interpretation
Part-36 labelled both files SESSION_DATE_FAIL solely because their DATE1 values were Sundays. That conclusion was too broad: official NSE circular evidence already in the repository confirms both were Capital Market special live trading sessions. Part-37's weekday-only coarse rejection wording is therefore superseded.

Correct current classification:
- Official special-session calendar: PASS (2/2; Part-29 retained circular evidence).
- Raw archive member integrity / SHA-256 and structural checks: PASS (Part-36 exact member evidence reused).
- Sunday is not itself a rejection reason.
- Original NSE publication receipt/provenance and publication vintage: UNKNOWN.
- PIT membership / cutoff ISIN continuity: BLOCKED.
- Project-specific downstream permission G0: BLOCKED_NOT_ESTABLISHED.
- Therefore both files are **BLOCKED_UNKNOWN / NOT ELIGIBLE for research backtest**, not rejected because Sunday. Retain as traceability-only until all independent gates pass. No labels or metrics may use them.

## 3. Executable validator
Added `research/part38_session_admission.py` and `tests/research/test_part38_session_admission.py` on this isolated branch.
- Strict ISO DATE1 parsing; filename date must agree with embedded DATE1.
- Recomputes SHA-256 from immutable raw bytes and compares expected digest.
- Separates archive-member integrity and source provenance.
- Accepts a weekend session only when an exact-date HTTPS official NSE circular is marked CIRCULAR_VERIFIED, for CAPITAL MARKET SEGMENT, and identifies a regular or special live session.
- Separately requires exact session identity, schema, duplicate-key clearance, OHLC checks, PIT membership, ISIN continuity, project permission, and matured horizons.
- Explicit FAIL => REJECT_QUARANTINE; missing/unproven => BLOCKED_UNKNOWN; only all PASS => ELIGIBLE.
- No data repair, date substitution, external access, or production/backtest hooks.

## 4. Test result
13 adversarial cases executed in an isolated Python test harness against the fetched validator logic: 13/13 PASS, 0 FAIL.
Coverage: verified Sunday special session can pass; missing/wrong-date/wrong-segment/nonofficial session evidence blocks; explicit closed session rejects; SHA mismatch rejects; missing provenance blocks; filename mismatch rejects; duplicate keys reject; missing PIT blocks; missing permission blocks; non-ISO DATE1 rejects.
This was not a GitHub Actions run or full repository test-suite run. The tests are committed for reproducible execution in the repository.

## 5. Invariant audit
Compared Part-37 and Part-38 Git tree blob SHAs for:
- `pipeline/final_selection.py`
- `pipeline/v11_3_abcd_e.py`
- `pipeline/diagnostics_672.py`
- `pipeline/risk_modifier.py`
- `pipeline/forward_label_v2.py`
- `pipeline/ipo_plx_v2.py`
- `pipeline/walk_forward_backtest.py`
- `pipeline/v11_3_cost_aware_backtest.py`
All 8/8 file blob SHAs are identical. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 and Engines A–E were not changed.

## 6. Current gate register
| Gate | Status |
|---|---|
| Part-29 official special-session circulars | PASS (2/2) |
| Part-36 raw member SHA / structural QA | PASS (reused) |
| Sunday-only rejection | SUPERSEDED / CORRECTED |
| Source publication provenance/vintage | UNKNOWN |
| PIT membership | BLOCKED (0 accepted) |
| Historical ISIN continuity | BLOCKED |
| Project-specific NSE permission G0 | BLOCKED_NOT_ESTABLISHED |
| Session spine / matured H+1/H+3/H+5 | BLOCKED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| Core 2%–20% stock-capture objective | NOT VALIDATED |

## 7. Actions not taken
No NSE website access, endpoint probing, download, external contact, date relabel, synthetic data, forward-fill, label generation, backtest, workflow dispatch, production change, merge or spend. INR 0.

## 8. Next highest-impact gate
Resolve G0 permission and obtain independently verifiable source publication provenance, PIT MII vintage, cutoff SYMBOL+SERIES+ISIN continuity and complete matured session spine. Only then run the frozen research-only rolling replay. The two Sunday files are not admitted merely because the circulars verify their session dates.

Decision: PART38_EXECUTABLE_FAIL_CLOSED_VALIDATOR_ADDED__13_OF_13_ISOLATED_TESTS_PASS__PART36_SUNDAY_ONLY_REJECTION_CORRECTED_TO_BLOCKED_UNKNOWN__8_OF_8_PRODUCTION_INVARIANT_FILES_UNCHANGED__NO_BACKTEST__CORE_OBJECTIVE_NOT_VALIDATED
