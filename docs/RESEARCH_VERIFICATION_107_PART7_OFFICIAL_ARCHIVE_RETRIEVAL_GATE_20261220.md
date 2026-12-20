# PRECISION-WIRES V11.3 — Research Verification 107, Part-7
**Date:** 20-Dec-2026 (Asia/Kolkata) | **Priority:** 100/100
**Scope:** Official NSE historical archive retrieval-path evidence review; frozen 30-session acquisition gate and Fixed Rolling Backtest authorization decision.

## Decision
`PART7_OFFICIAL_ARCHIVE_RETRIEVAL_ROUTE_CORROBORATED__DATE_SELECTED_RAW_RESPONSE_NOT_CAPTURED__RAW_0_OF_30__PIT_ISIN_NOT_ESTABLISHED__BACKTEST_BLOCKED`

## 1. Continuity preflight and reuse
- Re-read the current Master Continuity Acceptance Ledger through Part-6 and reused Parts-4–6 reports/QA and the frozen January-2026 Week-2 session scope.
- No Engine A–E, CORE-672, 200-session rebuild, prior PASS retest, workflow dispatch, production code change or production integration.
- Frozen 30 sessions remain: 20 warm-up dates (2025-12-05, 2025-12-08..12, 2025-12-15..19, 2025-12-22..24, 2025-12-26, 2025-12-29..31, 2026-01-01..02), five target dates (2026-01-05..09), and five forward-maturity dates (2026-01-12..16).

## 2. New official-source verification
- Official NSE Data List under its Data Sharing Policy places Historical Reports and the All Reports / Historical Reports URLs in the first basket of research data; it specifically lists daily/monthly archives such as Bhavcopy data. This supports the official research archive route and the ₹0/free-source approach, but does not establish any particular date's response or file bytes.
- Official NSE Beta All Reports page currently exposes Current Reports and Historical Reports, a Date input, report selectors, and separate Capital Market rows for Full Bhavcopy and Security Deliverable data, CM-UDiFF Common Bhavcopy Final (zip), Bhavcopy DAT, and MII Security File. It also identifies legacy CM Bhavcopy(csv) and CM Common Bhavcopy(csv) as discontinued from 08-Jul-2024.
- Official NSE Daily Market Reports - Capital Market page separately links to “Archives of Daily / Monthly Reports (EQ)”. This corroborates a second official navigation route to the EQ daily/monthly archive.
- Exact indexed searches for the frozen 05-Jan-2026 Full Bhavcopy, UDiFF and MII filename patterns returned no search results. This is recorded only as “not surfaced by indexed search”; it is NOT evidence of nonexistence or an HTTP 404.
- The accessible page representations still do not expose the generated date-selected download href, response headers/body, or downloadable original bytes. No authenticated interactive date selection was completed in this research session.

## 3. Acquisition and gate status
| Gate | Result |
|---|---|
| Official NSE All Reports / Historical Reports route | PASS (route discovery only) |
| Official Daily Market Reports EQ archive link | PASS (navigation discovery only) |
| Date selector / report categories visible | PASS (UI discovery only) |
| Actual frozen-date response / download href | NOT CAPTURED |
| Original raw files | 0/30 |
| SHA-256 / DATE1 / schema / row counts / duplicate keys | NOT RUN |
| Date-aligned PIT MII membership | NOT ESTABLISHED |
| SYMBOL + SERIES + ISIN continuity | NOT ESTABLISHED |
| Matured H+1/H+3/H+5 labels | NOT RUN |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |

## 4. Required next evidence (no guessed URL)
An authorized interactive NSE browser session is still required to select each of the 30 frozen dates and the exact Full Bhavcopy/Security Deliverable report, save the original unchanged, and retain the browser filename, download time and actual response/download receipt. Repeat for the date-aligned MII Security File where available. If NSE returns no file or an error for a selected date, preserve the actual UI result as evidence. Upload the originals for independent raw-byte SHA-256, embedded DATE1, schema, row count, duplicate composite-key and PIT identity checks.

## 5. Backtest authorization boundary
Do not run Fixed Rolling Backtest until every required raw-session, source-vintage, point-in-time membership, ISIN continuity, canonical session-spine and outcome-maturity gate is PASS. After acceptance, report target-wise 2%, 5%, 10%, 15% and 20% Precision/Hit Rate, Recall where definable, false positives/misses, sample size and confidence/limitations. No performance percentage is claimed in Part-7.

## 6. Invariants
₹0 spend; official/free sources only; no paid APIs, external contact, third-party mirror, guessed URL, undocumented endpoint probing, scraping, reverse engineering, synthetic rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling or proxy substitution. UNKNOWN is neither PASS nor FAIL. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE remain unchanged.

## Sources
- Official NSE Data List under NSE Data Sharing Policy: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf
- Official NSE Beta All Reports: https://betanseapi.nseindia.com/all-reports
- Official NSE Daily Market Reports - Capital Market: https://betanseapi.nseindia.com/resources/historical-reports-capital-market-daily-monthly-archives
