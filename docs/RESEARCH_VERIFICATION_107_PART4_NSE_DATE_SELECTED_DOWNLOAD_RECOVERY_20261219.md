# PRECISION-WIRES V11.3 — Research Verification 107, Part-4
**Date:** 19-Dec-2026 (Asia/Kolkata) | **Priority:** 100/100
**Scope:** Recover the actual date-selected NSE All Reports download response for Jan-2026 Week-2; acquire 30 original session files; verify SHA-256, embedded DATE1, PIT Universe and ISIN continuity; run Fixed Rolling Backtest only after all gates pass.

## Decision
`PART4_OFFICIAL_ALL_REPORTS_DATE_SELECTOR_CONFIRMED__DATE_SELECTED_DOWNLOAD_RESPONSE_NOT_CAPTURED__RAW_FILES_0_OF_30__PIT_ISIN_NOT_ESTABLISHED__BACKTEST_BLOCKED`

## 1. Continuity preflight and reuse
- Re-read Master Continuity Acceptance Ledger, Part-3 report, Part-3 QA and the append-only 30-session acquisition ledger.
- Reused the frozen 30 sessions: 20 warm-up (2025-12-05 through 2026-01-02), five target (2026-01-05 through 2026-01-09), five forward-maturity (2026-01-12 through 2026-01-16).
- All 30 prior entries were confirmed NOT_ATTEMPTED; no original session payload or hash was present. No PASS work was rebuilt.
- Library search found UDiFF file-format reference material and MII identity crosswalk evidence, but no original daily NSE raw files for the 30 required dates and no Jan-2026 date-aligned PIT MII master series.

## 2. Official NSE date-selector discovery
- Current indexed official NSE Beta All Reports page (https://betanseapi.nseindia.com/all-reports) exposes a date input and lists distinct CM report options including “Full Bhavcopy and Security Deliverable data”, “CM-UDiFF Common Bhavcopy Final (zip)”, “CM - Security-wise Delivery Positions”, and “CM - MII - Security File (.gz)”.
- The same page representation shows “CM - Bhavcopy(csv)” and “CM - Common Bhavcopy(csv)” as discontinued since 08-Jul-2024; it directs users to CM-UDiFF Common Bhavcopy Final(zip). Do not use discontinued formats as substitutes.
- The page's date-selected generated response and actual download href were not exposed in the web-readable representation. Opening the beta All Reports page returned an internal error. Therefore no exact date-specific request URL, response headers/body, HTTP status or download receipt was captured.
- Official NSE Raw Data for Research portal (https://data.nseindia.com/raw-data) still shows Dataset and Year selectors and a Download now control; no date-specific generated response or download URL was exposed.
- Official NSE Data List under its Data Sharing Policy classifies ordinary historical reports / daily Bhavcopy archives among freely available research data, while separately classifying voluminous (>2GB) historical EOD datasets as chargeable. This is a distinction between daily reports and bulk historical datasets; it does not itself provide the required raw files or download permission for automated scraping.
- NSE circular NSE/MSD/74764 (18-Jun-2026) says CM Bhavcopy DAT is available through All Reports and the Extranet path /cmftp/common/bhavcopy in phased manner; it does not identify a January-2026 website download URL.
- The UDiFF format workbook in Library confirms the general final BhavCopy filename structure and that website distribution is through All Reports, but its examples are nomenclature examples only, not actual January 2026 files or URLs.

## 3. Acquisition and validation results
| Gate | Result |
|---|---|
| Official All Reports page / date selector visible in indexed representation | PASS (discovery only) |
| Exact date-selected download response / href | NOT CAPTURED |
| Original daily files acquired | 0/30 |
| Raw byte count and SHA-256 | NOT RUN |
| Embedded DATE1 and schema / row QA | NOT RUN |
| PIT Universe per-session membership | NOT ESTABLISHED |
| ISIN continuity across all 30 sessions | NOT ESTABLISHED |
| Matured H+1/H+3/H+5 labels | NOT RUN |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |

No guessed URLs, inferred filename substitutions, mirrors, merged workbooks or current-date masters were promoted. No file was marked attempted when no per-session request was sent. No backtest percentage or performance result is claimed.

## 4. Existing identity evidence boundary
- Library contains an NSE UDiFF format reference workbook (30-Jun-2026) and an MII field crosswalk built from 08-Nov and 09-Nov-2026 payloads. These are useful schema/semantics references only.
- The MII crosswalk confirms identity should be reconciled on TckrSymb + SctySrs + ISIN and keeps market-specific status/eligibility fields distinct. It does not establish January-2026 PIT membership or historical ISIN continuity.
- A prior Part-39 report states that historical per-session ISIN continuity was not accepted and no Jan-2026 PIT master evidence was located. This blocker remains open.

## 5. No prohibited or duplicate work
- No NSE automated scraping, guessed endpoint probing, workflow dispatch, production code change, merge or production integration.
- No Engine A–E, CORE-672, Production Selector, RANKING_SCORE or +1 PRESSURE_FADE rebuild/change.
- ₹0 spend; official/free sources only; UNKNOWN is neither PASS nor FAIL.

## 6. Exact next action
Use an authorized interactive session on the official NSE All Reports page, select each frozen historical date and the exact report type, and capture the generated network response/download URL plus original filename and receipt. If the selected-date historical export is not available through the interface, preserve that exact UI response as evidence; do not synthesize a URL. Once original bytes are provided, hash and parse them, verify DATE1 equals the requested session, validate schema/row keys, then obtain date-aligned PIT MII masters and reconcile symbol+series+ISIN. Run the frozen backtest only when every gate is PASS.

## Sources
- Official NSE All Reports page: https://betanseapi.nseindia.com/all-reports
- Official NSE Raw Data for Research: https://data.nseindia.com/raw-data
- Official NSE Data List under Data Sharing Policy (2025-07-28): https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf
- Official NSE circular NSE/MSD/74764 (2026-06-18): https://nsearchives.nseindia.com/content/circulars/MSD74764.pdf
- Library reference: UDiFF Trade and Bhavcopy File Formats - 30 Jun 2026.xlsx
- Library identity reference: NSE_MII_identity_eligibility_crosswalk_page25_manifest(1).txt
