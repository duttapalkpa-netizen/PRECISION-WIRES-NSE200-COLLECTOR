# PRECISION-WIRES V11.3 — Research Verification 108, Part-37: Fail-Closed Session Admission Contract

Date: 24-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Branch: research/part37-fail-closed-session-admission-contract
Scope: Convert the Part-36 Sunday-date finding into a strict, reusable research admission contract. Documentation and adversarial decision-matrix QA only; no production code or data labels changed.

## 1. Mandatory continuity preflight
- Re-fetched Part-36 ledger blob `d2f9c1edb37d71b06beadfb24bede42981605cf2`, Part-36 report blob `9d8ea56969eded0e2f838e80e98e1815089b5bd0`, and Part-36 QA blob `e20e6f9996135a4dd5377c73acf0eaf1940004e3`.
- Part-36 exact archive/member hashes and statuses were reused, not recomputed. Its two CSVs remain quarantined: structure PASS, session-date FAIL.
- Part-35/36 accepted structural checks were not rerun. Created research-only branch from Part-36; no merge.

## 2. New fail-closed admission contract
A raw file may enter a research session spine only if every required gate is PASS:
1. Exact original bytes and SHA-256 recorded; archive/member identity and extraction integrity reconciled.
2. Source provenance and publication vintage are supported by a retained source receipt or independently verifiable official publication record.
3. Embedded DATE1 parses unambiguously and agrees across all rows.
4. Date is a candidate exchange session under a retained authoritative exchange calendar/session record. Weekday screening is necessary only as a coarse rejection check; weekday alone never proves a trading session.
5. Exact session identity is independently corroborated; no nearest-date, previous/next-session, filename-derived or manually guessed substitution.
6. Schema, required fields, duplicate business keys and OHLC invariants pass.
7. PIT universe membership and SYMBOL+SERIES+ISIN identity are valid for the exact cutoff.
8. Project-specific downstream use permission is established before any restricted data use.
9. Forward label horizons are complete and matured before outcome metrics are admitted.

Decision function: any FAIL => REJECT/QUARANTINE; any missing or unproven required evidence => UNKNOWN/BLOCKED; only all-PASS => ELIGIBLE. Structural PASS cannot override any other gate. A weekday PASS is not an exchange-calendar PASS. Filename dates never override DATE1. No date repair or imputation is permitted.

## 3. Part-36 records under this contract
- `sec_bhavdata_full_01022026.csv`: DATE1 01-Feb-2026, Sunday; STRUCTURE_PASS; SESSION_DATE_FAIL; RESEARCH_BACKTEST_INADMISSIBLE.
- `sec_bhavdata_full_08112026.csv`: DATE1 08-Nov-2026, Sunday; STRUCTURE_PASS; SESSION_DATE_FAIL; RESEARCH_BACKTEST_INADMISSIBLE.
- Both remain traceability-only Library objects; do not include in eligible session count, PIT universe, feature generation, H+1/H+3/H+5 labels or any backtest denominator.

## 4. Adversarial decision-matrix QA
12 deterministic scenarios reviewed against the contract:
- Sunday with otherwise clean CSV => REJECT.
- Weekday without authoritative session record => UNKNOWN/BLOCKED.
- Weekday confirmed by authoritative session record but provenance absent => UNKNOWN/BLOCKED.
- Official provenance but inconsistent row DATE1 => REJECT.
- Filename/DATE1 mismatch => REJECT pending source reconciliation.
- Missing SHA-256 or archive/member mismatch => BLOCKED/REJECT pending byte reconciliation.
- Duplicate SYMBOL+SERIES => REJECT.
- Missing required OHLC field => REJECT.
- Valid session date but missing PIT MII vintage => BLOCKED.
- Valid symbol but no cutoff ISIN continuity => BLOCKED.
- Permission not established => BLOCKED; no restricted downstream use.
- All nine gates PASS with complete matured horizons => ELIGIBLE (logical contract case only; not asserted for current project data).
Result: 12/12 expected classifications PASS. This is a documented rule-table review, not a CI run or deployed code test.

## 5. Gate status
| Gate | Status |
|---|---|
| Part-36 Sunday CSVs | QUARANTINED / INADMISSIBLE |
| Session admission contract | DOCUMENTED / REVIEW PASS |
| Production validator implementation | NOT IMPLEMENTED |
| G0 permission | BLOCKED_NOT_ESTABLISHED |
| PIT membership | BLOCKED (0 accepted) |
| Historical ISIN continuity | BLOCKED |
| Canonical session spine and maturity | BLOCKED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| 2%–20% stock-capture objective | NOT VALIDATED |

## 6. Actions not taken
No NSE access/download, external contact, scraping, date relabeling, guessed mapping, synthetic data, forward-fill, label generation, backtest, workflow dispatch, production/engine change, merge or spend. INR 0.

## 7. Next admissible work
Implement this contract only in an isolated research branch after an explicit code-change task; add executable tests and prove the production selector/Engine A–E/CORE-672 invariants remain byte-identical. Separately, obtain admissible source provenance, permission, PIT/ISIN and matured session evidence before any rolling replay.

Decision: PART37_FAIL_CLOSED_SESSION_ADMISSION_CONTRACT_DOCUMENTED__12_OF_12_DECISION_CASES_PASS__PART36_SUNDAY_FILES_QUARANTINED__NO_PRODUCTION_CODE_CHANGE__NO_BACKTEST__CORE_OBJECTIVE_NOT_VALIDATED
