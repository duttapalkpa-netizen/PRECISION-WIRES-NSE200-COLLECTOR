# PRECISION-WIRES V11.3 — Research Verification 108, Part-36: Archived NSE Raw CSV Extraction & Sunday-Session Admissibility Audit

Date: 24-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Branch: research/part36-sunday-session-raw-csv-audit
Scope: Inspect the two previously retained NSE multiple-report ZIP archives at member level, extract the exact security bhavdata CSVs, verify bytes/schema/row keys, and decide whether their embedded dates are admissible trading sessions. This is an archive-local validation only, not an independent NSE provenance or permission attestation.

## 1. Mandatory continuity preflight
- Re-fetched Part-35 branch Master Continuity Ledger before work; blob SHA-1 `d74c1e8f75fbfc6d4b4103f8d5e000ab44026a31`, 6,152 lines.
- Re-read Part-35 report blob `cb9eb4494efab58de10b4ffe5d54852036751c50` and QA blob `f67add9a36584e069e814c5cc259132c8ced108f`.
- Part-35 gate states retained: G0 permission BLOCKED_NOT_ESTABLISHED; PIT membership 0 accepted; ISIN continuity BLOCKED; session spine/maturity BLOCKED; Fixed Rolling Backtest BLOCKED/NOT_RUN. No previous PASS work repeated.
- Created research-only branch from Part-35. No merge or production integration.

## 2. Archive and member byte verification
### 01-Feb-2026 archive
- Library object: `Reports-Archives-Multiple-01022026.zip`, 11,843,268 bytes.
- Archive SHA-256: `f2c56354374feb02ee1c0d4244f4eae46f05da377e485d0511aa140e36b515ac`.
- Exact member: `sec_bhavdata_full_01022026.csv`; 349,303 bytes; ZIP CRC32 `0xada4f9aa`; extracted SHA-256 `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247`.
- Rows: 3,079; unique SYMBOL: 3,078; unique SYMBOL+SERIES: 3,079; duplicate SYMBOL+SERIES keys: 0.
- DATE1 is exactly `01-Feb-2026` for all rows; calendar weekday is Sunday.

### 08-Nov-2026 archive
- Library object: `Reports-Archives-Multiple-08112026.zip`, 8,567,501 bytes.
- Archive SHA-256: `d42e556338b128885046a2fec04558e4520e936fb59a9f8e46ecee1207584d2e`.
- Exact member: `sec_bhavdata_full_08112026.csv`; 387,893 bytes; ZIP CRC32 `0x59796508`; extracted SHA-256 `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8`.
- Rows: 3,474; unique SYMBOL: 3,474; unique SYMBOL+SERIES: 3,474; duplicate SYMBOL+SERIES keys: 0.
- DATE1 is exactly `08-Nov-2026` for all rows; calendar weekday is Sunday.

## 3. Structural QA
- Both CSVs decode as UTF-8 with BOM handling and contain the same 15-column security bhavdata schema: SYMBOL, SERIES, DATE1, PREV_CLOSE, OPEN_PRICE, HIGH_PRICE, LOW_PRICE, LAST_PRICE, CLOSE_PRICE, AVG_PRICE, TTL_TRD_QNTY, TURNOVER_LACS, NO_OF_TRADES, DELIV_QTY, DELIV_PER (source headers contain leading spaces on all but SYMBOL; normalized only for QA, original bytes unchanged).
- Required fields SYMBOL, SERIES, DATE1, OPEN_PRICE, HIGH_PRICE, LOW_PRICE, CLOSE_PRICE and TTL_TRD_QNTY are nonblank in every row.
- Duplicate SYMBOL+SERIES keys: 0 in both files.
- Basic OHLC range consistency violations: 0 in both files.
- These checks establish structural consistency only; they do not establish that market trading occurred on the embedded date, official source provenance, PIT membership, or downstream permission.

## 4. Critical admissibility result
- `01-Feb-2026` and `08-Nov-2026` are Sundays. Neither date is an admissible regular NSE equity trading-session date.
- Therefore both extracted files receive `STRUCTURE_PASS__SESSION_DATE_FAIL__RESEARCH_BACKTEST_INADMISSIBLE`.
- Do not relabel either date, shift it to Friday/Monday, treat it as a valid trading session, include its rows in a session spine, or use it for H+1/H+3/H+5 labels. Do not infer that the files are fabricated; the evidence only proves the embedded dates conflict with the weekly market calendar.
- Archive bytes and member bytes are hash-identified in the retained Library copy, but original NSE publication provenance, source receipt, publication vintage, and permission remain unverified.

## 5. Library persistence
The exact extracted bytes were saved under their own embedded-date filenames in `/Full Bhavcopy and Security Deliverable data/`:
- `sec_bhavdata_full_01022026.csv`
- `sec_bhavdata_full_08112026.csv`
These are retained for traceability and explicitly not certified as valid trading-session input.

## 6. Gate register after Part-36
| Gate | Status |
|---|---|
| Two archive member byte extraction/hash | PASS |
| CSV schema/required fields/duplicate keys/basic OHLC QA | PASS |
| 01-Feb-2026 session admissibility | FAIL (Sunday) |
| 08-Nov-2026 session admissibility | FAIL (Sunday) |
| Original publication provenance/receipt | UNKNOWN |
| NSE downstream simulation/backtest permission | BLOCKED_NOT_ESTABLISHED |
| PIT active/eligible membership | BLOCKED (0 accepted) |
| Historical per-session ISIN continuity | BLOCKED |
| Exchange-wide session spine and matured H+1/H+3/H+5 | BLOCKED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| Prospective 2%–20% stock-capture objective | NOT VALIDATED |

## 7. Actions not taken
- No NSE website access, endpoint probing, scraping, new download, external contact, email, application, or purchase.
- No date correction, date substitution, guessed session mapping, synthetic data, forward-fill, label generation, backtest, workflow dispatch, production change, merge, or spend. INR 0.

Decision: PART36_ARCHIVE_MEMBER_EXTRACTION_AND_STRUCTURAL_QA_PASS__BOTH_CSV_SESSION_DATES_FAIL_SUNDAY_ADMISSIBILITY__FILES_SAVED_TO_LIBRARY__NO_DATE_RELABELLING__NO_BACKTEST__CORE_OBJECTIVE_NOT_VALIDATED
