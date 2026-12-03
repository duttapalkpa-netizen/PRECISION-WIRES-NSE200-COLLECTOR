# GCR Continuation 430 — Research Verification 78 Part 3: Peru TIA official-vintage and Library delta
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 country × HS8 product × Indian listed-issuer comparison. Peru remains active queue task. ₹0; public official sources only.
Decision: C430 closes a bounded official-portal-vintage verification and repeated Library delta scan. No new user-side Peru source receipt or missing raw monthly payload has been located. Parent PER task remains BLOCKED / NOT_ACCEPTED; GCR NOT_COMPLETE / NOT_CERTIFIED.

## 1. Mandatory preflight and reuse
- Re-fetched Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and C429 report.
- Current queue still explicitly identifies PER as the active highest-priority task; no higher-ranked independent task is authorized. Queue stop rule prohibits switching country without a new queue authorization.
- Reused C426-C429 and C353/C355/C363-C371 Peru audits. No annual/half-year Value-Quantity pair QA, duplicate checks, mapping join or already accepted PASS task was rerun.
- Library /Peru inventory and targeted searches were repeated for official TIA receipts, FY25-26 March Export, complete FY25-26 monthly Import Value/Quantity and FY26-27 effective mapping. Results resolve to the same pre-existing FY25-26 annual data/mapping and FY26-27 Apr-Sep files; duplicate search hits are not new bytes.

## 2. Official web-source verification
- Department of Commerce TIA public portal (https://trade-analytics.commerce.gov.in/public) currently states DGCIS trade data availability updated through September 2026; portal reports 217+ trading partners and 11,700+ HS8 commodities.
- TIA Data Extraction page (https://trade-analytics.commerce.gov.in/public/de) states that current data are classified using the latest DGCIS 2026-27 mapping. The page lists DGCIS mapping files through FY2025-26; the public page's current-mapping statement is not itself a downloadable 2026-27 mapping file or an effective-date certificate.
- TIA FAQ (https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf) states customized data extraction is available at HS8 and QE/PC levels and exportable to Excel/CSV. It describes a public extraction workflow, not a receipt for this Peru-specific query.
- Hindalco Copper Supply Chain Due Diligence Report 2025 (https://www.hindalco.com/Upload/PDF/supply-due-diligence-report-hindalco-copper-operations-2025.pdf) identifies Peru among sourcing countries for the reporting period 1-Aug-2024 to 30-Sep-2025. This confirms a country-origin channel only; it does not disclose Peru-specific tonnage/value, supplier, HS8 line, customs importer allocation or earnings materiality.

## 3. New evidence vs existing evidence
New in C430:
- Official portal's current data availability through Sep-2026 and current DGCIS mapping classification statement were re-verified from live official web pages.
- This confirms the correct next source request is an official Peru-specific extraction with explicit country, direction, FY/month, HS8, Value/Volume, currency/unit and timestamp, paired with the applicable mapping revision/effective date.
Not new / reused:
- FY25-26 Peru annual Import/Export Value+Quantity and 2025-26 mapping.
- FY26-27 Apr-Sep four raw files.
- Existing V3 mapped workbook, pair QA and market-impact matrix.
- Hindalco country-origin disclosure and prior issuer bridge.
No new raw bytes, source receipts or official Peru-specific HS8 output were found in Library.

## 4. Remaining acceptance gates
1. Official TIA/TRADESTAT Peru query/export receipt (Import and Export; exact FY/month; HS8; Value and Volume; currency/unit; filter parameters; extraction date/time/timezone; original bytes and hashes).
2. FY25-26 March Export monthly HS8 Value and Quantity, and complete April-2025 to March-2026 monthly Import Value and Quantity, if the existing annual files are to be reconciled to monthly evidence.
3. Official FY26-27 QE/PC mapping file and effective-vintage evidence; the public portal's statement that current classification uses FY26-27 mapping is not enough to retroactively re-map FY25-26.
4. Company-level shipment/counterparty/procurement data to allocate Peru product exposure to named listed issuers and quantify financial materiality.
5. Only after issuer materiality: synchronized NSE/sector/FX/commodity/VIX/FPI-DII market panel and matured H+1/H+3/H+5 outcomes.

## 5. Queue and completion decision
- C430 bounded TIA vintage + Library delta audit: COMPLETED.
- Peru parent trade-to-issuer gate: BLOCKED / NOT_ACCEPTED.
- Fixed-63 comparable Top-HS8 matrix, normalized 40/25/20/10/5 composite, country ranking, issuer materiality composite and synchronized market response: NOT_COMPUTED / NOT_CERTIFIED.
- GCR: NOT_COMPLETE. No country rank, predictive edge or stock signal.
- Do not switch from PER unless a newly fetched Priority Queue explicitly ranks an independent unfinished task above it.

## 6. Invariants
₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, inferred mapping, synthetic rows, HS padding, fuzzy mapping, unsupported issuer attribution, or mixed-unit quantity aggregation. Fixed 63-country cohort unchanged. UNKNOWN is neither PASS nor FAIL. CORE-672 (56×12), Engines A-E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. No workflow dispatch, production integration, factor admission or trading-rule changes.
