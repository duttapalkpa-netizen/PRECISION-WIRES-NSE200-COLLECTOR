# PRECISION-WIRES V11.3 — Research Verification 107, Part-38
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — Fixed Rolling Backtest session-spine admission  
**Decision:** `PART38_200_DATE_LABELS_UNIQUE_SORTED__BOTH_SUNDAY_DATES_OFFICIALLY_AUTHENTICATED__RAW_BYTES_198_OF_200__BACKTEST_BLOCKED`

## 1. Mandatory continuity preflight
- Re-read the current GitHub Master Continuity Ledger through Part-37 and reused the Part-37 Run #553 report/QA and Parts 93–94 raw-session recovery evidence.
- Reused the Library canonical 200-session manifest (SHA-256 `ad31c8b18cb3261211e0a7809e558d57159fbae5a68f4eb5746e05a963e1723d`) and Part-94 reconciliation manifest. No Engine A–E, CORE-672, canonical panel, or 200-session raw archive rebuild.
- No new raw download, workflow dispatch, production code change, external contact, paid source, or spend.

## 2. Canonical date-spine structural audit
- Canonical manifest entries: 200; distinct date labels: 200; distinct source filenames: 200.
- Date labels are strictly ascending; first date 2026-02-01 and last date 2026-11-20.
- Two entries fall on Sunday: 2026-02-01 and 2026-11-08. They were not automatically rejected as weekend anomalies; both dates were checked against official NSE circular evidence.
- This establishes structural uniqueness/order and authenticates the two Sunday dates as scheduled exchange trading sessions. It does not independently prove the raw payload bytes for either file.

## 3. Official Sunday-session authentication
- **2026-02-01:** NSE Clearing circular NCL/CMPT/72384 dated 19-Jan-2026 explicitly references NSE Capital Market circular NSE/CMTR/72349 dated 16-Jan-2026 and gives the settlement schedule for the live trading session on Sunday 01-Feb-2026. NSE circular NSE/COM/72351 also independently states that the Exchange conducted a live trading session on that date for the Union Budget. Evidence: https://nsearchives.nseindia.com/content/circulars/CMPT72384.pdf and https://nsearchives.nseindia.com/content/circulars/COM72351.pdf
- **2026-11-08:** NSE Capital Market circular NSE/CMTR/76941 dated 19-Oct-2026 explicitly confirms a special live Capital Market session on Sunday 08-Nov-2026 for Diwali Muhurat trading. Evidence: https://archives.nseindia.com/content/circulars/CMTR76941.pdf
- Result: both Sunday labels are legitimate exchange-session dates; no date relabelling or synthetic session was introduced.

## 4. Raw-byte admission remains partial
Reused Part-94's independent raw archive reconciliation:
- Canonical sessions: 200.
- Raw files independently verified by exact byte size + SHA-256 + embedded DATE1: 198/200.
- Mismatches among recovered files: 0.
- Remaining UNKNOWN raw payloads:
  1. `sec_bhavdata_full_01022026.csv` — 2026-02-01; expected 349,303 bytes; expected SHA-256 `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247`.
  2. `sec_bhavdata_full_08112026.csv` — 2026-11-08; expected 387,893 bytes; expected SHA-256 `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8`.
- The expected hashes are reference values only. Since the original raw bytes were not retrieved in this Part, neither file is admitted as raw-byte PASS. The two official circulars authenticate the dates, not the missing CSV payloads.

## 5. Gate decision
| Gate | Part-38 result |
|---|---|
| 200 manifest date labels unique | PASS |
| Manifest dates strictly ascending | PASS |
| 2026-02-01 Sunday exchange session | OFFICIAL SESSION CONFIRMED |
| 2026-11-08 Sunday exchange session | OFFICIAL SESSION CONFIRMED |
| Raw-byte + SHA-256 + DATE1 integrity | PARTIAL PASS 198/200 |
| Full 200/200 raw integrity | NOT PASS |
| PIT active/eligible membership | NOT ACCEPTED |
| Historical per-session ISIN continuity | NOT ACCEPTED |
| Source-vintage / applicable NSE simulation-use permission | UNRESOLVED / BLOCKED |
| Matured H+1/H+3/H+5 labels and no-lookahead | NOT VERIFIED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |

## 6. Next admissible work
1. Recover the exact two original raw CSV payloads from already-retained user Library/GitHub evidence only; verify exact bytes, SHA-256 and embedded DATE1. Do not use the manifest's expected hashes as a substitute.
2. In parallel only if independently evidenced in existing records, resolve dated PIT active/eligible membership and per-session ISIN continuity; do not rebuild the crosswalk or infer membership from the 20-Nov anchor.
3. Keep the fixed rolling backtest unstarted until every mandatory gate is PASS, including source vintage/permission and matured labels.

## 7. Invariants
- Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
- No synthetic rows, fabricated timestamps, guessed mappings, date relabelling, forward-fill, or proxy labels.
- UNKNOWN is neither PASS nor FAIL.
- Research spend ₹0; free official evidence only.
- No production integration, code edit, workflow dispatch, new NSE acquisition, or external contact.

