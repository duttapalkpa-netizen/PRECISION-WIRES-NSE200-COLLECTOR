# GCR Continuation 370 — Research Verification 74 Part-1: Peru FY2026-27 DGCIS mapping and TIA receipt gate
Date: 2026-12-03
Scope: Reopen C369 Peru dependency, collect current official evidence for FY2026-27 QE/PC mapping and TIA extraction receipt, and define the exact 11-code cross-vintage exception set. Research-only; no production changes.

## 1. Continuity / no-repeat controls
- Re-read C369 report and current Master Continuity Ledger / GCR Priority Queue before action.
- Reused C353/C367 accepted FY2026-27 four-file alignment and hash/value bridge; no duplicate pair QA.
- Reused C369 cross-vintage diagnostic. The 11 unmatched codes are not newly inferred or reclassified.
- ₹0, official/free sources only; no CAPTCHA bypass, external contact, synthetic mapping, HS8 padding, fuzzy match, proxy substitution, workflow dispatch or production integration.

## 2. FY2026-27 official mapping evidence collected
- Official Department of Commerce TIA Data Extraction page: https://www.trade-analytics.commerce.gov.in/public/de
- Its current Data Notes & Mappings explicitly state: current data are classified as per the latest DGCIS mapping of 2026-27.
- The visible DGCIS Mapping Files links on that page are only 2021-22, 2022-23, 2023-24, 2024-25 and 2025-26. No FY2026-27 QE/PC workbook link or downloadable bytes were exposed in the official page reviewed.
- Official DGCIS home page: https://www.dgciskol.gov.in/Home.aspx lists HS8 classification and QE/PC composition/mapping resources through 2025-26; it reports finalised trade data and PC data through Aug-2026. This is not an FY2026-27 mapping file or an explicit effective-date notification.
- Official portal's 2026-27 classification statement establishes that the live portal applies a 2026-27 DGCIS mapping; it does NOT provide the mapping bytes, SHA-256, revision identifier, or a dated effective-from instrument.
- Conclusion: official live-classification statement = FOUND; actual FY2026-27 QE/PC mapping file = NOT_CAPTURED; effective date/revision proof = NOT_CAPTURED; mapping approval for local HS8 crosswalk = UNKNOWN / NOT_ACCEPTED. Do not promote to PASS.

## 3. TIA actual filter/export receipt
- Official TIA manual: https://trade-analytics.commerce.gov.in/public/de/quickfiles/User_manual_Public_Dashboard.pdf (Data Extraction flow and export controls).
- Official FAQ: https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf (Data Extraction Q13-Q14).
- The official procedure requires selection of Financial Year, month(s), country, Import/Export/Both, HS/PC-QE classification and level (HS8 where selected), Value/Volume, currency; inspect Filter Parameter; Submit; manually complete CAPTCHA; then export CSV/Excel.
- TIA FAQ confirms monthly extraction is supported and the all-country/all-commodity HS8 download over 10,000 rows is restricted.
- No user-originated TIA filter receipt, submitted-parameter snapshot, export receipt, download timestamp, or original TIA-generated receipt file was present in the Library search. Existing four FY2026-27 Apr-Sep workbooks are not a substitute for the actual filter/export receipt.
- Conclusion: TIA actual receipt = NOT_CAPTURED / UNKNOWN. No automated CAPTCHA or user-session impersonation attempted.

## 4. Exact 11 unmatched strict-HS8 codes retained from C369
| Direction | Count | Codes |
|---|---:|---|
| IMPORT | 2 | 13021939; 84219990 |
| EXPORT | 9 | 13021921; 13021925; 13021939; 29242999; 29333999; 39232999; 84159090; 84219910; 84219990 |
- Cross-vintage presence against FY2025-26 mapping remains Import 124/126 and Export 2,216/2,225. These are code-presence diagnostics only.
- Do not fill these 11 codes using FY2025-26, HS6 parents, fuzzy descriptions, padding, or external non-official proxy. Reconcile only after the FY2026-27 mapping bytes/revision/effective date are accepted.

## 5. FY2026-27 Peru raw-file continuity
All four Library workbooks remain present and were rediscovered:
- PERU_IMPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx
- PERU_IMPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx
- PERU_EXPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx
- PERU_EXPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx
They cover Apr-Sep only (6/12 months). Existing row counts and pairing: Import 136 rows; Export 2,240 rows; C353/C367 pair QA remains reusable. No re-run of unchanged pair checks.

## 6. Part-1 disposition
- Official live TIA classification note for 2026-27: FOUND.
- Original FY2026-27 QE/PC mapping bytes and hash: NOT_CAPTURED.
- Explicit mapping effective-date/revision proof: NOT_CAPTURED.
- TIA original filter/export receipt: NOT_CAPTURED.
- 11 unmatched HS8 codes: explicitly enumerated; remain UNRESOLVED pending accepted mapping.
- Full FY2026-27 HS8 mapping revalidation using an approved 2026-27 mapping: BLOCKED / NOT_AUTHORIZED because the approved mapping artifact is absent.
- Dataset remains PARTIAL / NOT_RANKED; Apr-Sep only. No country rank, issuer composite, or stock signal.
- Next evidence dependency: obtain original official FY2026-27 QE/PC mapping file (or DGCIS dated notice identifying its effective date and version) and actual TIA filter/export receipt with original download files. Preserve original bytes, source URL, filter settings, timestamp and SHA-256. Then map all rows and resolve the 11 exceptions without heuristics.

## 7. Invariants
Fixed 63-country cohort unchanged. UNKNOWN is neither PASS nor FAIL. No production changes: Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A-E and IPO-PLX V2.0 unchanged.
