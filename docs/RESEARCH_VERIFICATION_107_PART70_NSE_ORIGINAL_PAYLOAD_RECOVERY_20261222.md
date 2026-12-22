# PRECISION-WIRES Research Verification 107 — Part-70
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — exact original NSE daily payload recovery
Decision: PART70_OFFICIAL_DATE_SPECIFIC_ARCHIVE_ROUTE_RETESTED__NO_ORIGINAL_PAYLOAD_BYTES_RECOVERED__198_OF_200_GATE_REMAINS_BLOCKED

## 1. Mandatory continuity and duplicate-work preflight
- Re-read the current GitHub Master Continuity Ledger through Part-69; current ledger blob SHA before this update: 3c28080610ef73cf3585a6231ee6612f0d07680e.
- Reused Part-65 source-recovery inventory, Part-66 special-session/route audit, Part-68 Raw Data For Research route audit, Part-69 NSE research-data eligibility audit, and the canonical Part-94 raw recovery manifest/QA.
- Existing verified 198-session set was not rebuilt or rehashed; only the two unresolved dates were targeted.
- Repository HEAD observed before Part-70 writes: ebebc262d8455c3a71dab1922c503539ed4228eb.

## 2. Exact unresolved canonical manifest references
| Session | Canonical filename | Expected bytes | Expected SHA-256 |
|---|---|---:|---|
| 2026-02-01 | sec_bhavdata_full_01022026.csv | 349303 | 18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247 |
| 2026-11-08 | sec_bhavdata_full_08112026.csv | 387893 | 0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8 |

Both are confirmed special NSE sessions from the prior Part-66 circular audit: 01-Feb-2026 Budget-day CM session (NSE/CMTR/72349; Circular 11/2026) and 08-Nov-2026 Muhurat session (NSE/CMTR/76941; Circular 149/2026). Neither was excluded as a weekend.

## 3. Official date-specific daily archive route retest
- Retested the NSE archive filename convention documented by independent NSE archive clients: https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{DDMMYYYY}.csv
- Exact URL 1: https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_01022026.csv
- Exact URL 2: https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_08112026.csv
- Retested the alternate archive host pattern at https://archives.nseindia.com/products/content/ for both exact filenames.
- Also checked the NSE All Reports page and the documented date-filtered /api/reports route concept for Full Bhavcopy and Security Deliverable data. The All Reports UI lists this daily report, but the retrieval environment did not return either exact file.
- Web open and runtime download attempts did not yield a successful HTTP response or payload bytes for either official archive URL. Therefore no NSE response status/body, receipt, acquisition timestamp, byte count, SHA-256 or embedded DATE1 can be asserted for either target.
- The exact date-filtered /api/reports request did not resolve to a readable response in this environment; it is not recorded as a successful alternate retrieval.

## 4. Secondary mirror rejection — not a substitute
- A public GitHub mirror contained a file named sec_bhavdata_full_08112026.csv, but its source code documents filtering to selected security series rather than retaining the full NSE raw file.
- Retrieved mirror copy: 376251 UTF-8 bytes; computed SHA-256 33cfb2a99ae5a822fc752ed15a3a75d1d3e894e32c015355e86ee51b919328b8; embedded DATE1 values contained only 08-Nov-2026.
- Canonical expected file is 387893 bytes and SHA-256 0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8. Both size and SHA-256 mismatch. This filtered mirror is explicitly rejected; it is not a recovered raw payload and does not change the gate.
- The same mirror did not contain the 01-Feb-2026 file (404/not found). No inference is made about NSE archive availability from the mirror.

## 5. Acceptance result
| Gate | Result |
|---|---:|
| Canonical sessions | 200 |
| Previously verified raw bytes + SHA-256 + DATE1 | 198 |
| New exact original payloads recovered | 0 |
| Remaining UNKNOWN originals | 2 |
| Mismatches in accepted canonical raw set | 0 |
| Full 200/200 integrity | NOT PASS |
| Backtest-ready | NOT READY; PIT gates also remain open |

Decision remains BLOCKED at 198/200. No payload substitution, filtered mirror acceptance, synthetic rows, date relabelling, guessed mapping, forward-fill, or status promotion.

## 6. Invariants
- Engine A–E, CORE-672 (56×12), Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2 unchanged.
- No 200-session rebuild, no fresh backtest, no workflow dispatch, no production changes, no external contact, no paid source, and ₹0 spend.
- UNKNOWN remains neither PASS nor FAIL.

## 7. Next admissible action
Continue only with retrieval of the two exact original NSE daily archive payloads under the ₹0/free official-source constraint. If NSE does not return the exact bytes, keep 198/200 and both sessions UNKNOWN; do not accept the filtered mirror or another format as a replacement.
