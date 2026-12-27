# PRECISION-WIRES V11.3 — Research Verification 109 / Part-60
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — official Bhavcopy-to-ISIN linkage gate
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | no simulation/backtest | no production changes

## 1. Mandatory ledger preflight
- Current Master Continuity Ledger fetched first from main; pre-Part-60 blob SHA-1: 18477f73236fca3454c80aa3c49797761eb6e0d6.
- Part-59 report/QA fetched and read back. Part-54 through Part-59 PASS findings reused; no repeated file audit.
- Repository PUBLIC / main.

## 2. NEW official NSE evidence — DAT field limitation
- NSE Data & Analytics official “Market Feed - CM (Real Time Snapshot Data)” Version 1.35 dated 25-Nov-2026, section 4.6, describes EOD Bhavcopy Information as one record per security traded that day, generated once EOD.
- Its documented 101-byte INFO DATA fields are Symbol, Series, Trade High Price, Trade Low Price, Opening Price, Closing Price, Previous Close Price, Total Traded Quantity and Total Traded Value, plus CR/LF. No ISIN field is specified. Official NSE PDF: https://nsearchives.nseindia.com/web/mediaattachment/2026-11/Snapshot_MDR_RT_CM_v1.35_20261125085847.pdf#page=25
- Therefore the official DAT feed's documented record can establish symbol+series and same-day traded quantity/value for securities in the file, but it cannot by itself establish ISIN. ISIN linkage requires a separate authoritative, date-aligned identity source; joining on symbol alone is not acceptable.
- NSE All Reports lists “Bhavcopy File (DAT)” and “CM-UDiFF Common Bhavcopy Final (zip)” as distinct report types. Official catalogue: https://www.nseindia.in/all-reports (also surfaced via official NSE catalogue search result).
- The official NSE Forms & Formats page lists a separate CM UDiFF Bhavcopy File format and test files, confirming a distinct schema resource exists: https://betanseapi.nseindia.com/static/resources/forms-formats-members. The actual workbook/schema was not retrieved or inspected in this task; no claim is made that a particular field exists in that schema.
- This is a schema/methodology PASS only. No data file downloaded, no historic date tested, and no file SHA-256 computed.

## 3. Minimum EQ cohort application
- Candidate remains SHUKRAPHAR → SHUKRAMED / ISIN INE551C01044 / EQ.
- For same-session trade activity, the official DAT specification provides symbol, series and total traded quantity/value. A valid positive quantity in a genuine session DAT row could support same-session activity, after file/session provenance and schema checks.
- For ISIN continuity, DAT alone is insufficient: the documented schema has no ISIN field. Need a separately evidenced official date-aligned mapping (for example a verified UDiFF report schema/row or contemporaneous official security master plus receipt/population/cutoff evidence); no join or mapping accepted in this part.
- UDiFF Common Bhavcopy Final is a distinct official report candidate; its exact schema and ISIN content remain UNKNOWN pending inspection of the official format workbook or an already retained authorized sample.
- Four retained MII payload raw SHA/gzip/schema/unique-key PASS reused from Part-54; official per-file receipt/origin/variant/population/cutoff UNKNOWN 4/4.
- 19-Nov pre-effective SHUKRAMED content conflict remains unresolved; dated active/eligible PIT BLOCKED; same-session cohort activity UNKNOWN; accepted PIT rows 0; historical per-session ISIN continuity UNKNOWN; G0 BLOCKED.

## 4. Acceptance matrix
| Gate | Result |
|---|---|
| Current ledger preflight | PASS |
| Part-59 report/QA read-back | PASS |
| NSE CM DAT EOD/traded-security description | PASS_REUSED_AND_CORROBORATED |
| NSE v1.35 DAT documented fields omit ISIN | NEW PASS — schema limitation |
| DAT symbol+series+quantity can support activity only after raw provenance checks | NEW PASS — conditional method |
| UDiFF distinct official report entry and schema resource | PASS — candidate identified |
| UDiFF schema/ISIN field actually inspected | UNKNOWN |
| Four retained MII raw SHA/gzip/schema/keys | PASS_REUSED_PART54 |
| Official MII receipt/origin/variant/population/cutoff | UNKNOWN 4/4 |
| Dated active/eligible PIT | BLOCKED |
| Same-session activity for minimum cohort | UNKNOWN |
| Accepted PIT rows | 0 |
| Historical per-session ISIN continuity | UNKNOWN |
| G0 | BLOCKED |
| Backtest/simulation | NOT_RUN_NO_AUTHORIZATION |

## 5. Controls
- No NSE/BSE download, scraping, endpoint probing, institutional contact/application, workflow dispatch, simulation, backtest, production edit or spend.
- ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and separate GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

## Decision
PART60_OFFICIAL_NSE_DAT_SCHEMA_OMITS_ISIN_PASS__DAT_SYMBOL_SERIES_ACTIVITY_FIELDS_METHOD_PASS__UDIFF_ISIN_SCHEMA_CANDIDATE_IDENTIFIED_SCHEMA_UNINSPECTED_UNKNOWN__MII_RECEIPTS_UNKNOWN_4_OF_4__DATED_PIT_BLOCKED__ACCEPTED_PIT_0__G0_BLOCKED__NO_BACKTEST_NO_SPEND
