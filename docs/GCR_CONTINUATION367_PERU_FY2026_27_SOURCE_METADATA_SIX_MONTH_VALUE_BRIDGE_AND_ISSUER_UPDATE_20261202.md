# GCR Continuation 367 — Peru FY2026-27 source metadata, six-month Value bridge and issuer update
Date: 2026-12-02
Scope: research-only; fixed 63-country cohort; ₹0; free official sources; no production integration.

## 1. Preflight and duplicate prevention
- Re-fetched Master Continuity Ledger, GCR Master Priority Queue and Historical Task Registry. Active highest-priority country remains PER (Peru).
- Reused C353 four-file FY2026-27 Apr-Sep Value/Quantity row-sequence QA PASS. The four current Library files have identical SHA-256 hashes and byte sizes to C353; no pair alignment was rerun.
- Reused C355 FY2025-26 mapping hash/code-presence audit, C365 CY HS6 copper-origin comparison and C366 public mapping-vintage review. No unchanged PASS work repeated.

## 2. Library file integrity and source metadata
All four raw workbooks were re-opened from Library and SHA-256 re-computed:
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| IMPORT | PERU_IMPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx | 136 | 19,871 | cf8f3d87131eaf8cd1f2b233d7701d936c34483278fc04ceeecf1202bfcfd0c8 |
| IMPORT | PERU_IMPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx | 136 | 16,393 | b10306f9d1fa0d2d0ce4007e963d55fefa147d8dcd54c0e217144520f4a1df37 |
| EXPORT | PERU_EXPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx | 2,240 | 222,156 | 7a982757d7ee7e9ac1d3f5a2f32290c97850e12b8aab0350ada527dcf0efa0cb |
| EXPORT | PERU_EXPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx | 2,240 | 158,913 | 3e49031a278eee116d8dbc4a7c3fd12b0a39c99984e91888d2b05fefafb963f2 |

- All records in all four files are Country Name=PERU. C353 established exact Value/Quantity sequence alignment, zero duplicate HS codes, and matching Sr.No/HSCode/description/country keys.
- Current raw workbook properties: creator and lastModifiedBy = Unknown; file creation/modification metadata dates on 1-Dec-2026 (UTC) only. No portal URL, selected filters, data-availability receipt, extraction timestamp, DGCIS mapping file/hash or export-job receipt embedded. File system modified times are Library ingestion times, not source extraction proof.
- Six monthly columns exist in each workbook (Apr, May, Jun, Jul, Aug, Sep 2026). This is a six-month 6/12 snapshot, not a full FY.
- HS8 status remains PARTIAL: Import 126/136 strict eight-digit, 10 non8; Export 2,225/2,240 strict eight-digit, 15 non8. Import has 5 blank descriptions and one whitespace unit; Export has 9 blank descriptions and 2 whitespace units. Quantity units are heterogeneous and must not be aggregated across units.
- No FY2026-27 DGCIS QE/PC mapping bytes were found in /Peru/HS8_MAPPING or the DGCIS HS8 Library folder. Only QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx is present (FY25-26).

## 3. Six-month Value bridge (raw Value-file arithmetic; not a new pair QA)
| Month | Imports from Peru USD | Exports to Peru USD |
|---|---:|---:|
| Apr-2026 | 1,261,656,484 | 122,632,631 |
| May-2026 | 781,519,137 | 139,543,686 |
| Jun-2026 | 483,943,620 | 117,367,525 |
| Jul-2026 | 775,132,801 | 124,355,094 |
| Aug-2026 | 304,969,567 | 125,748,458 |
| Sep-2026 | 525,768,942 | 109,749,276 |
| **Apr-Sep total** | **4,132,990,551** | **739,396,670** |

- Raw Value-file INR totals: Import ₹392,282,129,242; Export ₹70,357,337,862. Derived bilateral merchandise deficit from India’s reporter view: USD3,393,593,881.
- These totals reproduce C353's six-month figures; they are not independently source-receipt-certified and do not validate the FY26-27 mapping. No quantity aggregate is produced because units vary.
- C353 import leaders remain gold HS71081290 USD3,416.070m and copper ore HS26030000 USD604.273m; this is a raw snapshot descriptive ranking only, not an issuer or trade recommendation.

## 4. Official source-vintage refresh
- Department of Commerce TIA page currently says its data is classified using latest DGCIS mapping 2026-27, while the visible DGCIS Mapping Files list displays 2021-22 through 2025-26 only. No 2026-27 mapping download exposed in this review. Source: https://www.trade-analytics.commerce.gov.in/public/de
- DGCI&S homepage says finalized Export/Import data and Principal Commodity-level data are uploaded through August 2026. This is data-availability information, not the missing QE/PC mapping bytes. Source: https://www.dgciskol.gov.in/Home.aspx
- TRADESTAT MEIDB country-wise monthly page reports Jan-2018 to Sep-2026, revised final through Mar-2026 and final through Sep-2026; last updated 18-Nov-2026. The monthly FTSPCC page reports coverage Jan-2010 to Oct-2026, last updated 30-Nov-2026. These portals may support an independent monthly aggregate cross-check, but do not by themselves prove this Library's Peru HS8 filters, Value/Quantity row universe or source receipt.
- TIA manual describes normal user-side data extraction filters (financial/calendar year, month, country, Import/Export, HS/QE/PC, HS level and Value/Volume) and CSV/XLSX export. No CAPTCHA or access-control bypass attempted.
- Status: FY26-27 mapping NOT_ACCEPTED / UNKNOWN; source extraction receipt NOT_CAPTURED; HS8 PARTIAL; six-month raw Value snapshot available.

## 5. New issuer evidence update — Adani / Kutch Copper
- Reuters report dated 24-Nov-2026 says Adani/Kutch Copper signed a three-year agreement with Indian recycler Attero for 2,000 metric tonnes of copper anode monthly, worth about USD1bn at then-current prices; the feedstock is recovered from e-waste and batteries, and Reuters describes it as reducing imported feedstock reliance by about 5%. This is a domestic recycled copper-anode supply arrangement, not Peru-origin concentrate evidence. Source: https://www.reuters.com/world/india/indias-adani-signs-3-year-copper-supply-deal-with-attero-sources-say-2026-11-24/
- Reuters report dated 2-Apr-2025 says Chile's Codelco would supply copper concentrate to Kutch Copper; this is Chile-origin, not Peru-origin. Source: https://www.reuters.com/markets/commodities/chiles-codelco-supply-copper-concentrate-to-indias-adani-group-owned-smelter-2025-04-02/
- Adani official 7-Jul-2026 release confirms Kutch Copper LME Grade-A brand registration and 0.5 MTPA facility capacity; it does not identify Peru as a supplier. Source: https://www.adani.com/newsroom/media-releases/adani-enterprises-kutch-copper-limited-achieves-london-metal-exchange-brand-registration
- Hindalco's official Copper Supply Chain Due Diligence Report (Aug-2024–Sep-2025) continues to support Peru as a copper sourcing country in its disclosed sourcing-country list, but not Peru-specific supplier, tonnage, value, share or earnings materiality. Source: https://www.hindalco.com/Upload/PDF/supply-due-diligence-report-hindalco-copper-operations-2025.pdf
- Updated issuer status: Hindalco COUNTRY_ORIGIN_VERIFIED / PERU_SPECIFIC_MATERIALITY_UNKNOWN. Adani/Kutch: reported 2024 Peru sourcing plan / 2025 exploration reports remain plans; current 2026 domestic Attero feed agreement is VERIFIED_REPORTED / NOT_PERU_ORIGIN; Chile Codelco sourcing separate. No executed Peru shipment/contract/volume verified. Hindustan Copper remains no Peru-origin issuer link established.

## 6. Decision and next actions
1. Do not map FY26-27 using FY25-26 mapping. Wait for official 2026-27 QE/PC mapping bytes or verifiable official effective-vintage export.
2. Obtain the normal user-side TIA extraction receipt/filter details for the four Apr-Sep files, or a new official export that contains those details. Keep current C353 pair PASS by reuse.
3. Obtain FY25-26 missing March Export and complete 12-month monthly Import Value+Quantity, with source/filter receipts; do not substitute calendar-year or third-party data.
4. Continue issuer bridge only on official executed contract/shipment/disclosure with Peru origin and measurable value/volume. No issuer materiality currently established.
5. Only after mapping and issuer gates, build synchronized issuer/sector/FX/commodity/VIX/final FPI-DII panel.
6. Fixed-63 four-file country manifest and comparable Top-HS8 matrix remain NOT_COMPUTED / NOT_CERTIFIED. No normalized ranking or composite score.

No country FULL_PASS; no stock signal; 1–5 session edge UNKNOWN. No cohort/BOP/production/selector/ranking/CORE-672/Engine A-E/IPO-PLX/workflow/automation changes. ₹0; official/free only; UNKNOWN neither PASS nor FAIL.
