# PRECISION-WIRES V11.3 — Research Verification 109 / Part-62
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — UDiFF Bhavcopy schema and lawful zero-cost evidence boundary
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | no simulation/backtest | no production changes

## 1. Mandatory ledger preflight
- Current Master Continuity Ledger fetched first: docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md
- Pre-Part-62 blob SHA-1: 0033a97989754246c1b5b78ea3a5ba812ca3546f.
- Part-61 report and QA read-back from main; Part-54 to Part-61 PASS findings reused, not repeated.
- Repository public; branch main.

## 2. NEW official NSE source-lineage and schema-resource evidence
- Official NSE Forms & Formats page (updated 18-Dec-2026) explicitly lists separate Exchange Trade File and Bhavcopy File resources for CM. Both point to the same 35 KB format workbook link, but the test-file links differ: Trade test file 102 KB; CM Bhavcopy test file 90 KB.
- Exact official CM Bhavcopy format workbook URL surfaced by the NSE page: https://nsearchives.nseindia.com/web/mediaattachment/2026-06/UDiFF_trade_and_Bhavcopy_file_formats_20260630115803.xlsx
- Exact official CM Bhavcopy test-file URL surfaced by the NSE page: https://nsearchives.nseindia.in/web/mediaattachment/2026-12/Bhavcopy_20261218154925.zip
- Both direct resource opens returned an access/internal error in this research interface. No workbook/test bytes were retrieved, no sheet or header inspected, and no SHA-256 computed. Thus the exact official resource identity/path is newly VERIFIED, but the actual CM UDiFF Bhavcopy field list and ISIN presence remain UNKNOWN.
- Official All Reports catalogue separately lists Bhavcopy File (DAT), CM-UDiFF Common Bhavcopy Final (zip), and two CM MII Security File populations. This confirms report-type separation, not data content or historical receipt.
- Official NSE CM Market Feed v1.33 section 4.5 (11-May-2026) describes its legacy product Bhavcopy record as Symbol, Series, high/low/open/close/previous close, Total Traded Quantity and Total Traded Value (101 bytes); no ISIN field is specified. This corroborates the DAT limitation from Part-60, but it is not proof of the separate UDiFF CSV schema.
- Official NSE EOD/Historical Data subscription page states EOD data and historical trade data are subscription products and provides technical specs/sample files. This means historical Trade data cannot be assumed to be a free public archive. No subscription, contact or paid access pursued.
- Sources:
  * NSE Forms & Formats: https://www.nseindia.in/static/resources/forms-formats-members
  * CM UDiFF format workbook: https://nsearchives.nseindia.com/web/mediaattachment/2026-06/UDiFF_trade_and_Bhavcopy_file_formats_20260630115803.xlsx
  * CM UDiFF Bhavcopy test file: https://nsearchives.nseindia.in/web/mediaattachment/2026-12/Bhavcopy_20261218154925.zip
  * NSE All Reports: https://www.nseindia.in/all-reports
  * NSE Market Feed CM v1.33: https://nsearchives.nseindia.com/web/mediaattachment/2026-05/Snapshot_MDR_RT_CM_v1.33.pdf
  * NSE EOD/Historical Data subscription: https://www.nseindia.in/static/market-data/eod-historical-data-subscription

## 3. Minimum cohort application
- Cohort remains SHUKRAPHAR -> SHUKRAMED / INE551C01044 / EQ.
- NEW PASS: exact official CM UDiFF Bhavcopy format workbook and dated test-file resource identities are published in NSE's official Forms & Formats catalogue.
- NEW PASS: official catalogue keeps Trade File and Bhavcopy File as separate formats/test resources; no cross-use of Trade schema as Bhavcopy schema.
- NEW PASS: historical Trade/EOD datasets are identified by NSE as subscription products; no zero-cost historical Trade archive entitlement can be presumed.
- UNKNOWN: actual CM UDiFF Bhavcopy field table / ISIN field, because workbook and test-file bytes could not be inspected.
- NOT_CAPTURED: no date-specific UDiFF Bhavcopy row for SHUKRAMED, no raw file receipt/origin proof and no SHA-256.
- Four retained MII raw SHA/gzip/schema/unique-key PASS reused from Part-54. Official MII origin/receipt/variant/population/cutoff UNKNOWN 4/4; 19-Nov pre-effective SHUKRAMED content conflict unresolved.
- Dated active/eligible PIT BLOCKED; same-session cohort activity UNKNOWN; accepted PIT rows 0; historical per-session ISIN continuity UNKNOWN; G0 BLOCKED.

## 4. Acceptance matrix
| Gate | Result |
|---|---|
| Current ledger preflight | PASS |
| Part-61 report/QA read-back | PASS |
| Official CM UDiFF format workbook URL identified | NEW PASS |
| Official CM UDiFF Bhavcopy test-file URL identified | NEW PASS |
| Trade and Bhavcopy separate catalogue resources | NEW PASS |
| CM UDiFF Bhavcopy actual workbook/test bytes inspected | UNKNOWN — access error |
| CM UDiFF Bhavcopy ISIN field | UNKNOWN |
| NSE historical Trade/EOD access is subscription product | NEW PASS — zero-cost historical entitlement not presumed |
| CM DAT documented legacy schema omits ISIN | PASS_REUSED/CORROBORATED |
| Four retained MII raw SHA/gzip/schema/keys | PASS_REUSED_PART54 |
| Official MII receipt/origin/variant/population/cutoff | UNKNOWN 4/4 |
| Dated active/eligible PIT | BLOCKED |
| Same-session cohort activity | UNKNOWN |
| Accepted PIT rows | 0 |
| Historical per-session ISIN continuity | UNKNOWN |
| G0 | BLOCKED |
| Backtest/simulation | NOT_RUN_NO_AUTHORIZATION |

## 5. Controls
- No data download, scraping, endpoint probing, paid subscription, institutional contact/application, workflow dispatch, simulation, backtest, production edit or spend.
- ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and separate GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

## Decision
PART62_OFFICIAL_UDIFF_BHAVCOPY_FORMAT_AND_TEST_RESOURCE_URLS_IDENTIFIED_PASS__ACTUAL_SCHEMA_BYTES_INACCESSIBLE_UNKNOWN__BHAVCOPY_ISIN_UNKNOWN__TRADE_BHAVCOPY_DISTINCT_PASS__HISTORICAL_TRADE_DATA_SUBSCRIPTION_BOUNDARY_PASS__MII_RECEIPTS_UNKNOWN_4_OF_4__DATED_PIT_BLOCKED__ACCEPTED_PIT_0__G0_BLOCKED__NO_BACKTEST_NO_SPEND
