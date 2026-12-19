# PRECISION-WIRES V11.3 — Research Verification 107, Part-5
**Date:** 19-Dec-2026 (Asia/Kolkata) | **Priority:** 100/100
**Task:** Official NSE Historical Reports / daily archive path inspection and exact historical download recovery continuation for the frozen Jan-2026 Week-2 30-session window.

## Decision
`PART5_OFFICIAL_HISTORICAL_REPORTS_AND_DAILY_ARCHIVE_UI_CONFIRMED__DATE_SELECTED_RESPONSE_AND_DOWNLOAD_HREF_NOT_EXPOSED__RAW_0_OF_30__PIT_ISIN_NOT_ESTABLISHED__BACKTEST_BLOCKED`

## 1. Continuity preflight
- Re-read Master Continuity Acceptance Ledger, Part-4 report and Part-4 QA.
- Frozen session scope retained unchanged: 20 warm-up dates (2025-12-05, 2025-12-08..12, 2025-12-15..19, 2025-12-22..24, 2025-12-26, 2025-12-29..31, 2026-01-01..02), 5 target dates (2026-01-05..09), and 5 forward-maturity dates (2026-01-12..16).
- Prior completed audits reused; no raw-file or Engine A-E/CORE-672 rebuild.

## 2. New official NSE page evidence
- Opened the official NSE All Reports page at https://nseindia.in/all-reports (also indexed under the NSE All Reports domain). The page source representation contains Current Reports and Historical Reports tabs.
- In the Capital Market report list, the official page exposes separate entries for “Full Bhavcopy and Security Deliverable data”, “CM-UDiFF Common Bhavcopy Final (zip)”, “CM - Security-wise Delivery Positions”, “Bhavcopy File (DAT)”, and two MII Security File variants (NSE Listed securities; NSE Listed and BSE Exclusive securities).
- The same page explicitly marks “CM - Bhavcopy(csv)” and “CM - Common Bhavcopy(csv)” as discontinued w.e.f. 08-Jul-2024 and directs users to CM-UDiFF Common Bhavcopy Final(zip).
- The page has a Historical Reports tab and an “Archives of Daily Reports” section with a Select control, Date input and View Data control. The static page representation does not expose the selected-date response or generated download href.
- The currently displayed daily report section includes actual 18-Dec-2026 filenames such as sec_bhavdata_full_18122026.csv, BhavCopy_NSE_CM_0_0_0_20261218_F_0000.csv.zip and NSE_CM_security_18122026.csv.gz. This demonstrates current-date file listing only; it is not evidence that the same historical files are available for January 2026.
- Official NSE circular NSE/MSD/60315 (19-Jan-2024) states that CM MII security master files are disseminated daily on the website, with filename pattern NSE_CM_security_ddmmyyyy.csv.gz. This establishes the report family/nomenclature, not historical bytes or a direct file URL.
- Official NSE circular NSE/CMTR/70563 (01-Oct-2025) confirms PR ZIP nomenclature/path but is not treated as equivalent to full Bhavcopy+delivery or UDiFF.

## 3. Acquisition status
| Gate | Status |
|---|---|
| Official All Reports / Historical Reports UI inspected | PASS (UI discovery only) |
| Historical Daily Reports date input located | PASS (UI discovery only) |
| Exact date-selected response / generated href | NOT EXPOSED |
| 30 original raw files | 0/30 |
| SHA-256 / raw bytes / embedded DATE1 | NOT RUN |
| Schema / row count / duplicate keys | NOT RUN |
| PIT Universe | NOT ESTABLISHED |
| Date-aligned ISIN continuity | NOT ESTABLISHED |
| H+1/H+3/H+5 labels | NOT RUN |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |

No exact download response or original bytes were available in the retrieved official page representation. No guessed URLs were generated, no non-official mirror was accepted, and no unsupported endpoint reverse engineering was performed. No per-session requests were sent; the 30-session ledger is not marked as attempted.

## 4. Safe next operation / handoff
The remaining operation requires an interactive browser session with the NSE UI:
1. Open https://nseindia.com/all-reports.
2. Choose Historical Reports / Equities / Capital Market as applicable.
3. Select one frozen date and the exact required report row; use the official Download control.
4. Save the original file unchanged and retain the browser download filename and time.
5. Repeat for the 30 frozen sessions and the date-aligned MII Security File where available.
6. Upload the originals here. Then independently compute SHA-256 from raw bytes; inspect embedded DATE1, schema, row counts, duplicate keys, SYMBOL+SERIES+ISIN and PIT eligibility.
7. Run Fixed Rolling Backtest only after every required raw and identity gate is PASS.

If the official UI does not return a historical file for a selected date, capture the actual UI error/response as evidence. Do not infer nonexistence from a missing indexed result and do not invent a download URL.

## 5. Invariants
₹0; official/free sources only; no paid API, no external contact, no third-party mirror acceptance, no synthetic rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling, proxy substitution or unapproved automation. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX remain unchanged. No workflow dispatch, merge or production integration.

## Sources
- Official NSE All Reports: https://nseindia.in/all-reports
- Official NSE Beta All Reports: https://betanseapi.nseindia.com/all-reports
- Official NSE Daily Market Reports / Historical Reports: https://betanseapi.nseindia.com/resources/historical-reports-capital-market-daily-monthly-archives
- Official NSE MII dissemination circular NSE/MSD/60315: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- Official NSE press-file nomenclature circular NSE/CMTR/70563: https://nsearchives.nseindia.com/content/circulars/CMTR70563.pdf
