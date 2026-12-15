# Part-26 — NSE DATE1 / NIFTY 50 Index Observation Reconciliation
Date: 2026-12-15 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## Continuity preflight
- Re-read the current Master Continuity Ledger and Part-25 report before work.
- Reused the retained security-level merged Bhavcopy CSV, the retained NIFTY 50 historical OHLC CSV, and the Part-25 calendar reconciliation. No new NSE acquisition, no rerun of Part-24/25 tests, and no Engine A work.
- Official NSE All Reports documentation confirms CM-UDiFF Common Bhavcopy Final is the current cash-market bhavcopy format; legacy CM Bhavcopy CSV was discontinued effective 08-Jul-2024. Official NIFTY Indices historical-data page provides Date/Open/High/Low/Close historical index data format.

## Retained input integrity
| Input | Bytes | SHA-256 |
|---|---:|---|
| `NSE_master_bhavcopy_merged_full-1.csv` | 64,718,029 | `e65146b4d466eec988d0d3b92a31d6f3b7acd316c45535ef283eafa2183781ce` |
| `NIFTY_50_Historical_Price_Return_2026-01-21_to_2026-12-09.csv` | 14,975 | `0fa0a211939a624522984e7720c279351255cd861081d38669c749182bcb5371` |
| `NIFTY50_calendar_reconciliation_2026-01-21_to_2026-12-09.csv` | 34,057 | `ad08b0791fae7169b6210844351ccb3913a3ec4778d6e10fc5ffb4c381998f7e` |

## Verified results
### NIFTY 50 index dates
- 219 rows, 219 unique dates, 0 duplicate dates.
- Date span: 2026-01-21 to 2026-12-09.
- Calendar expected sessions: 219.
- Missing expected index dates: 0; unexpected dates: 0.
- Date reconciliation: **PASS (219/219 exact)**.

### Security-level retained Bhavcopy DATE1
- 666,867 rows; 208 distinct DATE1 values from 2025-12-01 to 2026-10-05.
- 3,884 distinct symbols; 0 duplicate (SYMBOL, SERIES, DATE1) keys.
- Within the calendar period covered by this file (2026-01-21 to 2026-10-05): 174 expected sessions, 173 observed session dates.
- Missing expected date within this retained file's date window: **2026-02-01** (Union Budget special Sunday session).
- No observed security dates on a non-session calendar date.
- 45 later expected sessions are after this file's last date (2026-10-05); these are **outside file coverage**, not treated as within-window missing rows.

## Bounded regression
Command: `python -m unittest qa.test_part26_date1_index_reconciliation -v`
Result: 6 tests PASS, 0 FAIL.
Tests cover exact reconciliation, missing index session, missing security date, duplicate security key, duplicate index date, and duplicate calendar date.

## Source and acceptance limitations
- The NIFTY 50 CSV's exact Library bytes were hashed and reconciled to the retained calendar. Its original acquisition receipt / direct download URL was not independently available; therefore byte-level source provenance remains UNKNOWN even though date reconciliation is PASS.
- The security file is a merged historical CSV, not the 200-file raw NSE archive. Its per-file NSE acquisition manifest and original per-session raw bytes were not rejoined in this audit.
- No per-security date-by-date expected-universe denominator or 20-Nov-2026 point-in-time membership/ISIN join was performed.
- Part-25 calendar file is a calendar reconciliation; the actual 219-date NIFTY 50 OHLC file now independently confirms the index observation dates.

## Decision
**INDEX_DATE_RECONCILIATION_PASS_SECURITY_EOD_COVERAGE_PARTIAL**
- NIFTY 50 index date spine: PASS for 219/219 dates.
- Security-level DATE1: PARTIAL; one in-window missing special-session date (2026-02-01), plus later sessions beyond the retained file's end date.
- Original index file source receipt, per-security universe coverage, point-in-time membership and ISIN identity remain UNKNOWN / NOT VERIFIED.
- This does not upgrade 200-session semantic acceptance, full-universe Decision Ledger, historical performance acceptance or production release.

## Persistence and invariants
- Added an isolated research-only audit script, six regression tests, result JSON and this report.
- No workflow dispatched, no paid source, no new NSE download, no production selector/ranking/CORE-672/Engines A–E change, no merge/integration, no GCR expansion.
- ₹0; no synthetic market rows, fabricated timestamps, forward-fill or guessed identity mappings. UNKNOWN is neither PASS nor FAIL.
