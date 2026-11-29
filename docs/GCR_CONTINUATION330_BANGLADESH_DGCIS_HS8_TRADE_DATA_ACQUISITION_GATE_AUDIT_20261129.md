# GCR Continuation 330 — Bangladesh DGCIS HS8 Trade Data Acquisition Gate Audit
Date: 29-Nov-2026 (Asia/Kolkata)
Scope: Official Indian DGCIS Bangladesh bilateral merchandise-trade HS8 monthly data route, mapping vintage, extraction controls and byte-capture acceptance. Research-only. No national BOP, cohort, selector or production change.

## 1. Mandatory continuity and duplicate-prevention preflight
- Re-fetched current default-branch Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, fixed 63-country Q2-2026 matrix and C329 report before selecting the task.
- Reused C329's exact next action: acquire official DGCIS BGD FY2025-26 and monthly Apr–Sep-2026 HS8 export/import extracts, with filters, mapping vintage, units, publication date and original bytes/hash.
- Reused C239 Bangladesh Bank Q2-2026 net-only BOP source boundary. No repeat BB Quarterly PDF extraction, no net-to-leg back-solving, no IMF query, no cohort rebuild.
- Library semantic search for Bangladesh HS8 raw CSV/XLSX, DGCIS monthly export/import extract and DGCIS mapping file did not surface a verified original BGD HS8 payload. Search hits were conversation JSON references and unrelated files; no binary trade payload was claimed as present.
- Fixed 63-country matrix/cohort is read-only for this task. BGD remains SOURCE_FOUND / national dual-leg NOT_CAPTURED / vintage UNKNOWN / FULL_PASS NO / aggregate NOT_AUTHORIZED.

## 2. Official source-route findings
### A. Department of Commerce TIA Data Extraction
- Official dashboard: https://trade-analytics.commerce.gov.in/public/de?pg=de
- The page exposes Calendar Year and Financial Year selectors; months; country list including BANGLADESH PR; trade type Both / Import / Export; HS2/HS4/HS6/HS8; HS selection; Value / Volume; and currency selection.
- Current dashboard page reports DGCIS coverage January 2016–September 2026, 236 partner countries and 11,504 HS8 commodities. It states current data is classified under latest DGCIS mapping 2026-27.
- Official FAQ says the Data Extraction dashboard supports DGCIS data at HS2/HS4/HS6/HS8 and PC/QE levels; mandatory filters include year type, country, trade direction, classification and value/volume. Users submit parameters, enter CAPTCHA and download Excel/CSV.
- FAQ confirms month-specific extraction is supported and that the all-countries × all-commodities HS8 bulk query is restricted because it exceeds 10,000 rows. BGD-only filtering is therefore the appropriate bounded route; if a request still exceeds 10,000 rows, split by month or narrower HS8 batches.
- Official TIA country/commodity dashboard notes re-imports/re-exports are included and unspecified/invalid country transactions are grouped separately. These caveats must be retained.

### B. Official TRADESTAT / MEIDB monthly report
- Exact report route: https://tradestat.commerce.gov.in/meidb/country_wise_principal_commoditywiseall_hscode_export
- Page title: System on India's Monthly Trade (Harmonised Classification of Commodities); selected report is Country-wise Principal commodity wise all HSCode.
- Page currently states data Jan-2018 to Sep-2026, Revised Final through Mar-2026, Final through Sep-2026, last updated 18-Nov-2026.
- Filters visible: Month, Year, Country, Principal commodity and Values in; separate EXPORTS and IMPORTS route buttons.
- The static web retrieval surface displays the selectors but cannot submit the interactive form or download the post-submit table.

## 3. Classification / mapping vintage risk
- TIA dashboard states current data uses latest DGCIS mapping 2026-27 and exposes historical DGCIS mapping files 2021-22 through 2025-26.
- The latest visible mapping link (2025-26) resolves to https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx; this environment returned a JavaScript loading shell, not XLSX bytes. Mapping workbook bytes/hash and row-level content NOT_CAPTURED.
- No 2026-27 mapping workbook link was visible in the mapping list. Current 2026-27 classification label is visible, but its downloadable mapping file was NOT_LOCATED in the inspected public dashboard.
- MEIDB/TRADESTAT warns that ITC HS codes may be dropped, reallocated or unit-changed from April 2026. Therefore April-2026 onward cannot be blindly joined to prior-year HS8 rows. A code bridge, mapping version and unit validation are mandatory before longitudinal aggregation.
- HS8 is India's granular national classification; HS2/4/6 are international levels. Preserve exact HS8 code, description, classification vintage and unit per row. Do not infer split/merge relationships from matching descriptions.

## 4. Exact bounded extraction specification — not yet executed
Two year windows; each export and import direction kept separately. For each direction, capture Value first and Volume separately if available:
1. FY2025-26: Financial Year = 2025-26; Country = BANGLADESH PR; Months = April through March; Trade Type = Export (then repeat Import); Classification = HS; HS level = HS8; metric = Value; currency = USD million. Repeat metric = Volume as a separate payload; retain commodity-specific unit.
2. FY2026-27: Financial Year = 2026-27; Country = BANGLADESH PR; Months = April through September; same separate Export/Import and Value/Volume selections.
3. If 10,000-row or other portal limit is hit, split each year window into individual months (or narrower HS8 selections) without silently omitting rows.
4. Save each untouched original CSV/XLSX exactly as delivered. Record source URL, visible page title, all selected filters, submission date/time (IST), portal update date, CAPTCHA completion/download event, file name, byte count, SHA-256, row count and schema. Keep raw file read-only.
5. Capture the 2025-26 DGCIS mapping workbook and identify the active 2026-27 mapping or official change notice. Until the 2026-27 mapping is obtained, treat cross-April-2026 code continuity and unit continuity as NOT_ESTABLISHED.
6. QA: parse headers; preserve leading zeros in HS8; check duplicate country-period-direction-HS8 keys; nulls; negative/zero values; numeric formatting; units; month coverage; total/subtotal rows; export/import direction; and reconciliation to published country totals only when same period, currency and vintage are proven. No forced aggregate reconciliation.

## 5. Access result and acceptance boundary
- Official TIA route FOUND and filter fields OBSERVED.
- Official TradeStat route FOUND; report type and selectors OBSERVED.
- Public FAQ confirms monthly extraction, HS8 support, CSV/XLSX output, CAPTCHA and 10,000-row bulk restriction.
- Exact BGD HS8 raw payloads: NOT_CAPTURED.
- Interactive submission / CAPTCHA / download: NOT_EXECUTED in this session; this retrieval environment cannot operate the interactive portal controls or complete CAPTCHA. No endpoint guessing, scraping, reverse engineering or CAPTCHA bypass attempted.
- 2025-26 mapping workbook bytes/hash: NOT_CAPTURED.
- 2026-27 active mapping file: NOT_LOCATED.
- HS8 code/unit bridge across April 2026: NOT_ESTABLISHED.
- DGCIS trade-data admission to GCR: NOT_ADMITTED pending raw bytes, filters, mapping, row QA and timestamp/vintage.
- C329's bilateral baseline and commodity summary remain separate secondary/selected-source evidence; this task does not silently promote them to raw DGCIS capture.

## 6. Next exact action
- Obtain the original official TIA CSV/XLSX extracts through normal public dashboard interaction and CAPTCHA using the exact filter specification above, then provide the untouched downloaded files for byte-level QA; or use the normal TradeStat UI export where it provides the same period/HS8 dimensions.
- Obtain the 2025-26 mapping workbook and official 2026-27 mapping/change notice; preserve bytes and hashes. If no 2026-27 mapping is publicly exposed, retain code-bridge BLOCKED and do not merge periods across April 2026.
- After payload QA, join HS8 lines to company filings and dated NSE sector/stock observations. Trade totals alone do not produce a stock signal.
- BGD Q2-2026 BOP remains as C239: separate portfolio assets/liabilities NOT_CAPTURED; vintage UNKNOWN; FULL_PASS NO; aggregate NOT_AUTHORIZED. Do not reopen absent a distinct official dual-leg source.

## 7. Sources
1. Department of Commerce TIA Data Extraction: https://trade-analytics.commerce.gov.in/public/de?pg=de
2. Department of Commerce TIA FAQ: https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf
3. Department of Commerce TIA India Trade dashboard / data notes: https://trade-analytics.commerce.gov.in/public/indiaTrade
4. Official TRADESTAT MEIDB report: https://tradestat.commerce.gov.in/meidb/country_wise_principal_commoditywiseall_hscode_export
5. DGCIS 2025-26 QE/PC/HS mapping workbook locator: https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx
6. C329 Bangladesh trade-to-equity report and C239 Bangladesh Bank net-only BOP source-boundary report.

## 8. Invariants
₹0 spend; free official sources only; no paid API, no external contact, no synthetic data, no inferred mapping, no fabricated timestamps, no scraping/reverse engineering/CAPTCHA bypass. UNKNOWN is neither PASS nor FAIL. Fixed 63-country cohort/denominator unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No matrix edit, workflow dispatch, production integration, factor admission or trade trigger.
