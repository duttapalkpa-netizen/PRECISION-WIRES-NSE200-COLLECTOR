# GCR Continuation 465 — Research Verification 84 Part 1: Peru March 2026 and monthly import source recovery route
Date: 2026-12-06 (Asia/Kolkata)
Scope: Official-source route verification for missing March FY2025-26 exports and monthly import Value–Quantity pairs. This is source-route discovery only; no data extract is claimed. ₹0.

## 1. Official TradeStat finding
- Government of India Department of Commerce TRADESTAT MEIDB states monthly harmonised trade data availability from Jan-2018 to Sep-2026.
- Current page status: Revised Final (R) available through Mar-2026; Final (F) through Sep-2026; data last updated 18-Nov-2026.
- Official pages:
  - Country-wise Export: https://tradestat.commerce.gov.in/meidb/country_wise_export
  - Country-wise Import: https://tradestat.commerce.gov.in/meidb/country_wise_import
  - Country-wise all commodities Export: https://tradestat.commerce.gov.in/meidb/country_wise_all_commodities_export
  - Country-wise all commodities Import: https://tradestat.commerce.gov.in/meidb/country_wise_all_commodities_import
- TradeStat commodity pages warn that ITC-HS codes may be dropped/reallocated and commodity units may change from Apr-2026. Keep FY2025-26 and FY2026-27 mapping/unit vintages separate.
- The coverage statement proves the official system advertises the period; it does not prove that the Peru March row or a complete Peru monthly HS8 file has been downloaded.

## 2. TIA Data Extraction route and limits
- Official TIA Data Extraction: https://trade-analytics.commerce.gov.in/public/de?pg=de
- TIA public manual and FAQ document a user-selected workflow: financial/calendar year, month(s), country, export/import/both, HS level including HS8, value/volume, currency; submit; enter CAPTCHA; then download CSV or Excel.
- TIA FAQ explicitly requires CAPTCHA for final data extraction. No CAPTCHA bypass, hidden endpoint probing, reverse engineering or automated scraping is authorized.
- TIA metadata says monthly merchandise data are obtained from DGCIS through APIs; DGCIS performs validation and compilation. TIA is not the primary data collector.
- Current TIA page notes its current data use latest DGCIS mapping 2026-27. Do not mix this live mapping with FY2025-26 files. Select the historical FY2025-26 mapping/workflow and preserve its own source/vintage.
- TIA disclaimer and source-use limitations from C460 remain binding; a visual dashboard or mapping hyperlink is not a substitute for raw extraction evidence or user-side receipt.

## 3. Exact user-side extraction specification
Run the public UI separately for each direction and each metric; retain original downloads:
1. Financial Year: FY2025-26.
2. Country: Peru.
3. Direction: Export, then Import (do not combine).
4. Commodity classification: HS8 for HS8 datasets; QE/PC only as separate supplementary extracts if required.
5. Metric: Value, then Volume/Quantity.
6. Month: March 2026 for the missing export month; then all 12 months for monthly import and export pair completeness as needed.
7. Currency: retain USD and INR only where the portal offers them; do not derive one from the other without the source conversion rule.
8. Save the selected filter summary, CAPTCHA-completed export receipt or confirmation, extraction date/time/timezone, file name, source page URL, mapping vintage, row count, schema, units and SHA-256.
9. Preserve each original CSV/XLSX. Do not retype, merge, fill, estimate or synthesize missing months.

## 4. Acceptance checks after raw files are available
- March export: exact FY2025-26 Peru partner rows and source-defined monthly values/quantities.
- Monthly import: all 12 months paired on exact HS8 / description / country / month / unit; value and quantity rows must reconcile with source counts and preserve unit labels.
- Validate duplicate keys, missing rows, code width, mapping vintage, description, unit, currency, row count and source URL.
- No month is complete merely because a portal page says the data period is covered.
- Compare annual monthly sums with the already retained annual V3 totals only after scope, classification, currency, unit and revision vintage match. Any difference remains an exception, not a forced reconciliation.

## 5. Current result
- March-2026 official source route: DISCOVERED.
- Monthly import value/quantity extraction: ROUTE DISCOVERED; RAW DATA NOT YET CAPTURED.
- TIA receipt/timestamp/mapping vintage: NOT YET VERIFIED.
- Peru parent: BLOCKED / NOT_ACCEPTED.
- No March value, monthly pair, row count, receipt or SHA-256 has been fabricated.

## 6. Official references
- TRADESTAT country-wise export: https://tradestat.commerce.gov.in/meidb/country_wise_export
- TRADESTAT country-wise import: https://tradestat.commerce.gov.in/meidb/country_wise_import
- TRADESTAT country-wise all commodities export: https://tradestat.commerce.gov.in/meidb/country_wise_all_commodities_export
- TRADESTAT country-wise all commodities import: https://tradestat.commerce.gov.in/meidb/country_wise_all_commodities_import
- TIA Data Extraction: https://trade-analytics.commerce.gov.in/public/de?pg=de
- TIA public FAQ: https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf
- TIA user manual: https://trade-analytics.commerce.gov.in/public/de/quickfiles/User_manual_Public_Dashboard.pdf
- TIA metadata: https://trade-analytics.commerce.gov.in/public/de/quickfiles/Metadata_Final_TIA.pdf

## 7. Invariants
₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, reverse engineering, synthetic rows, fabricated timestamps, inferred March values or unit conversion. Fixed 63 unchanged. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. No PR merge or production integration.
