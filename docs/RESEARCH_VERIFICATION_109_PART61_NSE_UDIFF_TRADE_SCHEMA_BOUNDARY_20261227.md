# PRECISION-WIRES V11.3 — Research Verification 109 / Part-61
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — official UDiFF identity/activity schema boundary
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | no simulation/backtest | no production changes

## 1. Mandatory ledger preflight
- Current Master Continuity Ledger fetched first: docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md
- Pre-Part-61 ledger blob SHA-1: c4e6726a5d5904949830f27b153548e948e75d00.
- Part-60 report and QA were fetched/read back. Part-54 to Part-60 PASS findings reused; no repeat of byte/hash audits.
- Repository public; main branch. An initial incorrect root-level ledger path returned 404; correct path was discovered from repository tree and verified before work continued.

## 2. NEW official NSE UDiFF evidence
- Official NSE Forms & Formats page lists UDiFF Trade File and Bhavcopy File separately for CM, each with a separate file-format and test-file resource. The page was updated 18-Dec-2026. URL: https://www.nseindia.in/static/resources/forms-formats-members
- Official NSE Circular NSE/MSD/62142 dated 22-May-2024 (Circular 43/2024), Annexure C / embedded UDiFF schema table, documents the Exchange Trade file fields:
  * Trade Date — TradDt
  * Business Date — BizDt
  * Instrument ISIN — ISIN, VarChar(12), Required-Conditional, populated for CM
  * Instrument Symbol — TckrSymb, populated for CM
  * Instrument Series — SctySrs, populated for CM
  * Traded Quantity — TradQty, actual traded quantity
- The cited field table is explicitly headed “Field Name in Trade file”. It is NOT the CM Bhavcopy field table. Therefore this evidence proves a schema route for transaction-level Trade files, not the Bhavcopy schema.
- The official page lists the CM Bhavcopy format and test file (35 KB and 90 KB respectively), but the actual CM Bhavcopy workbook/test file could not be opened/retrieved and its fields were not inspected. CM Bhavcopy ISIN field remains UNKNOWN.
- Circular also documents Bhavcopy dummy field numbers separately (31–34) and the go-live date for its dummy-tag update as 21-Jun-2024; this does not disclose whether Bhavcopy has ISIN.
- UDiFF guidance establishes CSV headers are ISO tags, date fields ISO 8601, and the catalogue is the format-specific field authority. No assumption from trade schema may be transferred to Bhavcopy.
- Sources:
  * NSE Forms & Formats: https://www.nseindia.in/static/resources/forms-formats-members
  * NSE Circular NSE/MSD/62142: https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/32105/NSE_issued_a_circular_regarding_the_Standardization_of_Exchange_to_Member_Interface_files_in_Unified_Distilled_File_Formats_UDiFF_May222024.pdf
  * Search/open evidence for exact field rows: Instrument ISIN / ISIN, CM=Yes; TckrSymb, CM=Yes; SctySrs, CM=Yes; TradQty actual traded quantity.

## 3. Minimum cohort application
- Cohort remains SHUKRAPHAR -> SHUKRAMED / INE551C01044 / EQ.
- NEW PASS: official UDiFF Exchange Trade schema defines date + ISIN + symbol + series + actual traded quantity fields for CM. A properly provenance-verified Trade file could support an exact date-aligned ISIN and transaction activity check.
- NOT ACCEPTED: no official date-specific Trade file row for this cohort was obtained; no receipt/origin/coverage evidence or raw SHA-256 exists for a cohort Trade file. No trade row or session activity is admitted.
- CM UDiFF Bhavcopy schema / ISIN field: UNKNOWN. Do not use the Trade schema as a substitute for Bhavcopy.
- Prior DAT limitation PASS remains: documented DAT schema omits ISIN.
- Four retained MII payload raw SHA/gzip/schema/unique-key PASS reused from Part-54. Official per-file MII receipt/origin/variant/population/cutoff UNKNOWN 4/4.
- 19-Nov pre-effective SHUKRAMED content conflict remains unresolved.
- Dated active/eligible PIT BLOCKED; same-session activity UNKNOWN; accepted PIT rows 0; historical per-session ISIN continuity UNKNOWN; G0 BLOCKED.

## 4. Acceptance matrix
| Gate | Result |
|---|---|
| Current ledger preflight | PASS |
| Part-60 report/QA read-back | PASS |
| NSE UDiFF Trade schema includes CM ISIN / symbol / series / trade date / quantity | NEW PASS |
| Trade schema can be used as Bhavcopy schema | FAIL — distinct report types; not interchangeable |
| CM UDiFF Bhavcopy format resource listed | PASS_REUSED |
| CM UDiFF Bhavcopy field table / ISIN field inspected | UNKNOWN |
| Date-specific cohort Trade file row and raw SHA-256 | UNKNOWN / NOT_CAPTURED |
| Four retained MII raw SHA/gzip/schema/keys | PASS_REUSED_PART54 |
| Official MII receipt/origin/variant/population/cutoff | UNKNOWN 4/4 |
| Dated active/eligible PIT | BLOCKED |
| Same-session cohort activity | UNKNOWN |
| Accepted PIT rows | 0 |
| Historical per-session ISIN continuity | UNKNOWN |
| G0 | BLOCKED |
| Backtest/simulation | NOT_RUN_NO_AUTHORIZATION |

## 5. Controls
- No NSE/BSE data download, scraping, endpoint probing, institutional contact/application, workflow dispatch, simulation, backtest, production edit or spend.
- ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 Steps × 12 Filters), IPO-PLX V2 and separate GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

## Decision
PART61_OFFICIAL_NSE_UDIFF_TRADE_SCHEMA_CM_ISIN_SYMBOL_SERIES_DATE_QTY_PASS__TRADE_SCHEMA_NOT_BHAVCOPY_FAIL_GUARD__CM_BHAVCOPY_SCHEMA_ISIN_UNKNOWN__NO_DATE_SPECIFIC_COHORT_TRADE_ROW__MII_RECEIPTS_UNKNOWN_4_OF_4__DATED_PIT_BLOCKED__ACCEPTED_PIT_0__G0_BLOCKED__NO_BACKTEST_NO_SPEND
