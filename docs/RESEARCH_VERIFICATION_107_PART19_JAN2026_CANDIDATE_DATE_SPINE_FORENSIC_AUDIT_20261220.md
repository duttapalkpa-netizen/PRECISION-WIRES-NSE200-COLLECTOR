# Research Verification 107 — Part-19
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Scope:** Forensic review of an already-retained Library workbook as a *candidate* January-2026 date-spine source. No new market-data acquisition, code changes, workflow dispatch or backtest.

## Decision
PART19_CANDIDATE_WORKBOOK_CONTAINS_20_PRE_CUTOFF_DATES_AND_5_CUTOFFS_BUT_ONLY_4_OF_5_FORWARD_DATES__NOT_FROZEN_MANIFEST__BACKTEST_STILL_BLOCKED

## 1. Mandatory continuity preflight
- Re-read current Master Continuity Ledger, Part-18 report and Part-18 QA from GitHub; all contain the latest Part-18 record.
- Reused the Part-17/18 search findings and prior canonical 200-session manifest/Part-94 evidence. No duplicate Part-18 work or Engine A–E/CORE-672 rebuild.
- New lead identified in Library: `NSE_MASTER_DATA_1.xlsx`, file ID `file_00000000608082119a46115d216d569b`. It was not treated as an original raw ZIP or frozen manifest.

## 2. Workbook identity and stated coverage
- File: `NSE_MASTER_DATA_1.xlsx`
- Size: 62,676,512 bytes
- SHA-256: `d98a484dfe32474cf9a31d7a21c95dadaaafa543185d2c0790ab0d794097e676`
- README says the Bhavcopy tab is a merged NSE equity bhavcopy (all series), daily, 01-Dec-2025 to 05-Oct-2026, 666,867 rows; sources are described as index price files, an NSE master workbook, Bhavcopy CSV and corporate-action workbook merged together.
- Bhavcopy tab inspected: 666,868 worksheet rows including header; columns include SYMBOL, SERIES, DATE1, OHLC/close, quantity, turnover, trades and delivery fields.
- The workbook does not provide the original per-session raw CSV byte payloads, original NSE request URL/retrieval receipt/publication timestamp, a frozen January 30-session manifest, or point-in-time MII membership evidence. Its merged provenance is insufficient to promote it to the original raw archive.

## 3. Candidate DATE1 audit (not an accepted frozen manifest)
Scanning the Bhavcopy tab's DATE1 values yielded:
- 208 distinct observed DATE1 dates over 01-Dec-2025 to 05-Oct-2026.
- The 20 latest distinct dates before the previously specified first cutoff 05-Jan-2026 are listed below as workbook-derived candidates only:
1. 2025-12-05
2. 2025-12-08
3. 2025-12-09
4. 2025-12-10
5. 2025-12-11
6. 2025-12-12
7. 2025-12-15
8. 2025-12-16
9. 2025-12-17
10. 2025-12-18
11. 2025-12-19
12. 2025-12-22
13. 2025-12-23
14. 2025-12-24
15. 2025-12-26
16. 2025-12-29
17. 2025-12-30
18. 2025-12-31
19. 2026-01-01
20. 2026-01-02
- All five previously specified cutoff dates appear in the workbook:
- 2026-01-05
- 2026-01-06
- 2026-01-07
- 2026-01-08
- 2026-01-09
- Only four of the five previously specified forward dates appear:
- 2026-01-12
- 2026-01-13
- 2026-01-14
- 2026-01-16
- `2026-01-15` is not present in the workbook's observed DATE1 set. Do not infer whether this is a holiday, missing source data, or a data-assembly omission from this workbook alone.
- The candidate grouping is therefore 20 + 5 + 4 = 29 observed date keys, not the required 30-session frozen window. The candidate warm-up keys do not establish that these were the exact keys in the original frozen design.

## 4. Row-level structural checks on candidate dates
- For each of the 29 candidate dates, the Bhavcopy tab contains rows and distinct symbols (counts recorded in the QA JSON).
- Duplicate (SYMBOL, SERIES, DATE1) keys across the candidate 29-date population: 0.
- These checks establish internal workbook structure only; they do not independently verify source authenticity, full-market completeness, official session calendar, publication vintage, PIT universe, or raw-file integrity.
- NIFTY index/constituent or consolidated workbook rows must not be substituted for the original NSE raw per-session source files.

## 5. Gate matrix
| Gate | Result |
|---|---|
| Workbook identity and SHA-256 | PASS (file integrity identity only) |
| Candidate DATE1 extraction | PASS (workbook-internal) |
| 20 candidate pre-cutoff date keys | FOUND (not frozen-manifest verified) |
| 5 cutoff date keys | FOUND (workbook-internal) |
| 5 forward date keys | NOT FOUND: only 4/5; 15-Jan absent |
| Original January 30-session frozen manifest | UNKNOWN / NOT RECOVERED |
| Original January raw CSV payloads and acquisition provenance | UNKNOWN / NOT RECOVERED |
| PIT MII / SYMBOL-SERIES-ISIN continuity | UNKNOWN |
| NSE data-use / simulation permission | UNRESOLVED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| 2%–20% performance accuracy | UNKNOWN / NOT ACCEPTED |

## 6. Next action
Use the 20 dates above only as a candidate reconciliation aid. Recover the original frozen manifest and the missing original per-session raw files/provenance, then reconcile every date, file hash, DATE1, source vintage, PIT MII/ISIN and matured H+1/H+3/H+5 label. Resolve the 15-Jan discrepancy from an authoritative retained source; do not guess or silently shift the window. No backtest until every mandatory gate is PASS.

## 7. Invariants
₹0 spend; no paid API or external contact; no new NSE requests/downloads; no synthetic rows, fabricated timestamps, guessed dates, date relabelling, forward-fill or proxy promotion. No code/test/workflow/merge/deployment/backtest. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
