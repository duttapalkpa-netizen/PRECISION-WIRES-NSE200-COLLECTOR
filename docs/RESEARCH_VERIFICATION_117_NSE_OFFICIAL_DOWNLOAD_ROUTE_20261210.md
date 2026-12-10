# Research Verification 117 — Official NSE Historical Download Route & PIT Security File (10-Dec-2026)

## Scope
Bounded source-route and terms review only. Reused RV115/RV116 findings. No automated data collection, API probing, scraping, endpoint guessing, download, workflow dispatch or production change.

## Official route discovered
NSE official All Reports page:
https://www.nseindia.in/all-reports?type=-
The page exposes a Historical Reports tab with a date input and these report types:
- CM-UDiFF Common Bhavcopy Final (zip)
- CM - MII - Security File (.gz) (NSE Listed securities)
- CM - MII - Security File (.gz) (NSE Listed and BSE Exclusive securities)
- Full Bhavcopy and Security Deliverable data
The official Historical Reports index also links Archives of Daily / Monthly Reports (EQ).
NSE Data List under its Data Sharing Policy for Research and Analysis identifies the historical reports and security-wise price-volume/historical report categories as website data sources.

## Exact minimal acquisition manifest (not downloaded)
A. 12 candidate session files — one official CM-UDiFF Common Bhavcopy Final (zip) for each date:
2026-01-29, 2026-01-30, 2026-02-02, 2026-02-03, 2026-02-04, 2026-02-05, 2026-02-06, 2026-02-09, 2026-02-10, 2026-02-11, 2026-02-12, 2026-02-13.
Acceptance per file: filename/report date, embedded DATE1 exactly equal to target date, valid schema/required fields, original bytes retained, SHA-256 recorded, no duplicate content/date substitution. Only then may unique sessions increase from 188 to 200.

B. One cutoff-matched universe file:
- Historical report date: 2026-11-20.
- Report: CM - MII - Security File (.gz) (NSE Listed securities).
- Acceptance: internal/as-of date (if provided) must be 2026-11-20; retain exact original bytes, report selection/date evidence, schema, row count, ISIN/symbol/series identity fields, SHA-256 and provenance manifest. Must not substitute the 2026-11-22 EQUITY_L.csv snapshot or assume daily MII equivalence without inspection.

## Terms / permission decision
NSE Terms of Use clauses 8–9 state that NSE content/data may not be copied/stored/reproduced without prior written permission where applicable, and prohibit systematic or automated collection (including scraping, data mining, extraction and harvesting). Clause 8 has an exception for information/content expressly available for download, but that does not override the separate prohibition on systematic/automated collection. The historical reports UI exposes download controls, but no project-specific written permission or research data licence was found in the existing project record.
Therefore: automated collection remains BLOCKED. The only compliant next route absent written permission is for the user to manually obtain files through NSE's official download UI, after reviewing any report-specific terms, and provide those exact files; alternatively obtain NSE written permission/data licence. No scraping or automated browser/API download.

## Decision
- Official historical-report route and required report types identified: PASS (route discovery only).
- 12 exact raw files: NOT DOWNLOADED / NOT VERIFIED.
- 20-Nov-2026 MII security file: NOT DOWNLOADED / NOT VERIFIED.
- Point-in-time security master gate: BLOCKED pending original file and metadata inspection.
- Corrected panel remains 188 verified DATE1 sessions; 200-session gate remains FAIL.
- Full-universe extractor remains NOT RUN; selection/performance/recall/missed-winner claims remain UNKNOWN.

## Next action
User to supply the 12 original official CM-UDiFF zip files and 20-Nov-2026 NSE Listed MII security .gz downloaded manually from the official Historical Reports UI (or first provide written NSE permission/licence authorizing a permitted collection workflow). Then perform offline hash/schema/DATE1/identity QA only. No need to resend existing 188 sessions or rebuild the archive.

## Sources
- NSE All Reports: https://www.nseindia.in/all-reports?type=-
- NSE Historical Reports index: https://www.nseindia.in/static/resources/historical-reports-capital-market-daily-monthly-archives
- NSE Terms of Use: https://www.nseindia.in/static/nse-terms-of-use
- NSE Data List under NSE Data Sharing Policy for Research and Analysis (28-Jul-2025): https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf

## Invariants
Research branch only. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. GCR remains PAUSED. ₹0; no paid APIs, no synthetic market rows, forward-fill, guessed timestamps, workflow dispatch or production integration.
