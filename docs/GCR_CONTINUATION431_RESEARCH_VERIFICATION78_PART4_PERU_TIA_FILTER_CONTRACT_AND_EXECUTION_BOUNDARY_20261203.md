# GCR Continuation 431 — Research Verification 78 Part 4: Peru TIA filter contract and execution boundary
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 country × HS8 product × Indian listed-issuer comparison. ₹0; public official sources only.

## Decision
C431 completes a bounded inspection of the live official DGCIS Trade Intelligence and Analytics (TIA) extraction interface and records the exact Peru query contract. It does **not** claim a Peru-specific query was submitted or any new CSV/XLSX bytes were downloaded. PER remains BLOCKED / NOT_ACCEPTED; GCR remains NOT_COMPLETE / NOT_CERTIFIED.

## 1. Mandatory preflight and reuse
- Re-fetched the Master Continuity Ledger (pre-task blob SHA `856c7d2ef9d94a0a183b3e39cb310a662fe1d9b6`), GCR Priority Queue (`c0ad3ce065493cd7f874f158caebd86a35b615bc`), Historical Task Registry (`a5396e583ad79a87547edb6aca5a949f34de7150`) and C430 report.
- Reused C426–C430 and C353/C355/C363/C365/C366/C367/C368/C369/C370/C371 Peru evidence. Reused the FY25-26 annual Import/Export Value+Quantity, FY25-26 mapping, V3 pair QA and Market Impact Matrix, plus the FY26-27 Apr–Sep four-file set.
- No accepted pair QA, mapping join, annual total, or prior issuer-source check was rerun. No duplicate workbook search hit was treated as new raw bytes.

## 2. Official TIA UI contract observed
The live Department of Commerce TIA Data Extraction page exposes the following controls:
- Year type: Calendar Year or Financial Year; visible FY choices include 2026-27 and 2025-26.
- Month selector and country selector; PERU is present in the country list.
- Direction: Both / Import / Export.
- Product classification: HS or PC/QE; HS levels HS2, HS4, HS6 and HS8.
- Measure: Value or Volume.
- Currency/scale selector: USD or INR; USD Million or INR Crore.
- Filter summary fields include year type, direction, HS type, year, months, countries, HS codes, QE, PC and states.
- Official user manual describes export of the resulting table to CSV or Excel.

Official page: https://trade-analytics.commerce.gov.in/public/de
Official user manual: https://trade-analytics.commerce.gov.in/public/de/quickfiles/User_manual_Public_Dashboard.pdf
The page states current data are classified using the latest DGCIS 2026-27 mapping, while the visible downloadable mapping list runs through FY2025-26. It also warns that imports/exports include re-imports/re-exports and that unspecified-country records include transactions with invalid/unspecified country codes and qualifying re-import/re-export transactions.

## 3. Exact pending Peru extraction contract
For FY2025-26 monthly reconciliation, the required separate exports are:
1. PERU + Import + HS8 + Value + all months Apr-2025 through Mar-2026.
2. PERU + Import + HS8 + Volume + all months Apr-2025 through Mar-2026.
3. PERU + Export + HS8 + Value + all months Apr-2025 through Mar-2026.
4. PERU + Export + HS8 + Volume + all months Apr-2025 through Mar-2026.

Each export must retain the unmodified downloaded file and a receipt/screenshot or filter-parameter record proving FY, months, country, direction, HS8, measure, currency/scale, extraction date/time/timezone and the portal's displayed data-availability/vintage. Do not substitute the existing annual files or the FY2026-27 Apr–Sep set for these missing FY2025-26 monthly exports.

For FY2026-27, retain the existing Apr–Sep four-file set but do not certify mapping vintage until the applicable official 2026-27 QE/PC/HS mapping bytes and effective-date evidence are captured. The portal's current-mapping statement alone is not that file or certificate.

## 4. Execution boundary and acceptance
- This environment's web inspection exposed the official form controls and manual, but did not submit the form or return the filtered Peru table/download. Therefore query execution, extraction receipt, original bytes and SHA-256 are NOT_CAPTURED.
- Library delta remains as C430: no qualifying new raw monthly bytes, Peru-specific receipt or FY2026-27 mapping effective-vintage proof was found.
- Existing FY25-26 annual/V3 QA and C429 market-impact matrix remain reused; no PASS work repeated.
- Company-level shipment/counterparty/procurement allocation and issuer financial materiality remain UNKNOWN. Hindalco country-origin disclosure remains country-level only.
- Parent PER: BLOCKED / NOT_ACCEPTED. Fixed-63 comparable Top-HS8 matrix and normalized 40/25/20/10/5 composite: NOT_COMPUTED / NOT_CERTIFIED. Country ranking, issuer materiality composite and synchronized market response: NOT_COMPUTED / UNKNOWN. GCR: NOT_COMPLETE. No country rank or stock signal.

## 5. Queue and invariants
- PER remains the active highest-priority task under the fetched queue and C430 stop rule. No higher-ranked independent task is authorized; no country switch.
- ₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic rows, inferred mapping, HS padding, fuzzy mapping, unsupported issuer attribution or mixed-unit quantity aggregation.
- Fixed 63-country cohort unchanged. UNKNOWN is neither PASS nor FAIL.
- CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. No workflow dispatch, production integration, factor admission or trading-rule changes.
