# PRECISION-WIRES V11.3 — Research Verification 107, Part-6
**Date:** 20-Dec-2026 (Asia/Kolkata) | **Priority:** 100/100
**Task:** Recheck official NSE archive route for frozen Jan-2026 Week-2 30-session raw-data acquisition.

## Decision
`PART6_OFFICIAL_CAPITAL_MARKET_ARCHIVE_ROUTE_CORROBORATED__DATE_SPECIFIC_DOWNLOAD_RESPONSE_NOT_CAPTURED__RAW_0_OF_30__PIT_ISIN_NOT_ESTABLISHED__BACKTEST_BLOCKED`

## 1. Continuity preflight
- Re-read Master Continuity Acceptance Ledger, Part-5 report and Part-5 QA.
- Retained the frozen 30-session window unchanged: 20 warm-up sessions (2025-12-05 through 2026-01-02, exact dates retained in prior ledger), 5 target sessions (2026-01-05..09), and 5 forward-maturity sessions (2026-01-12..16).
- Reused prior source and UI findings. No Engine A-E, CORE-672, Production Selector, RANKING_SCORE or +1 PRESSURE_FADE rebuild/change.

## 2. New official-source corroboration
- Official NSE Beta “Daily Market Reports - Capital Market” page is indexed and identifies an “Archives of Daily / Monthly Reports (EQ)” route alongside security-wise price/volume archives and index data.
- Official NSE Beta All Reports page is indexed with an “Archives of Daily Reports” selector, Date input and View Data control. This independently corroborates the archive UI route identified in Part-5.
- Official NSE Data Sharing Policy (2025-07-28) lists Historical Reports and describes website archives of daily/monthly reports including Bhavcopy. It also points to the official All Reports and historical-report pages.
- Official NSE circular NSE/CMTR/53595 (2022-09-08) states the Bhavcopy(PR)(Zip) report is published on the All Reports website path and gives the PRddmmyy.zip nomenclature and daily publication window. This is a report-family reference only; it is not accepted as the required Full Bhavcopy + delivery / UDiFF raw file.
- The indexed official pages could not be opened interactively by the web reader. No date was selected, no generated response/download href was captured, and no raw file bytes were obtained.

## 3. Gate status
| Gate | Status |
|---|---|
| Official NSE Capital Market archive route corroborated | PASS (discovery only) |
| All Reports date selector corroborated | PASS (UI discovery only) |
| Exact selected-date response / download href | NOT CAPTURED |
| Original raw files | 0/30 |
| SHA-256 / embedded DATE1 / schema / row and duplicate-key QA | NOT RUN |
| PIT universe / date-aligned MII-ISIN continuity | NOT ESTABLISHED |
| Matured H+1/H+3/H+5 labels | NOT RUN |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |

## 4. Interpretation and next operational step
The new evidence confirms the official archive route exists; it does not establish that the requested historical files are downloadable for each frozen date, nor does it provide file bytes or a date-specific link. The remaining blocker is interactive use of the official NSE page: select each frozen date and the exact report row, download the original unchanged, preserve the browser filename and retrieval receipt/time, and upload the files here. If NSE returns no file or an error, retain that actual UI result as evidence. Do not infer availability or non-availability from indexed snippets.

Once originals are uploaded, compute SHA-256 from bytes; verify embedded DATE1, schema, row counts, duplicate keys, SYMBOL+SERIES+ISIN and PIT eligibility. Only after all 30 session files and PIT identity/maturity gates PASS may the frozen backtest run.

## 5. Invariants
₹0; official/free sources only; no paid APIs, external contact, mirrors, guessed URLs, undocumented endpoints, scraping/reverse engineering, synthetic rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling or proxy substitution. UNKNOWN is neither PASS nor FAIL. No workflow dispatch, merge, production integration or engine rebuild.

## Sources
- Official NSE Beta Daily Market Reports - Capital Market: https://betanseapi.nseindia.com/resources/historical-reports-capital-market-daily-monthly-archives
- Official NSE Beta All Reports: https://betanseapi.nseindia.com/all-reports
- Official NSE Data Sharing Policy (2025-07-28): https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf
- Official NSE circular NSE/CMTR/53595 (2022-09-08): https://nsearchives.nseindia.com/content/circulars/CMTR53595.pdf
