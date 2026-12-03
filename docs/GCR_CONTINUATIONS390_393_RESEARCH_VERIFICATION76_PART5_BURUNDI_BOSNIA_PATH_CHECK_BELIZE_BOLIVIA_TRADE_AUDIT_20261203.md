# Research Verification 76 — Part 5 / GCR Continuations 390–393: Burundi/Bosnia path checks, Belize and Bolivia trade audits
Date: 2026-12-03 (Asia/Kolkata)
Fixed cohort: 63 countries.

## 1. Preflight and selection
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest after C388–C389. C387 Mongolia and C389 Albania unchanged pair QA was not repeated.
- Manifest selection order after C389: BDI Burundi, BIH Bosnia and Herzegovina, BLZ Belize, BOL Bolivia. Library searches and recursive inspection of /DGCIS Trade Data, /Trade Data, /Trade_Data and /TradeData were used to locate these countries' trade files.
- BDI and BIH: no country folder or four direction-specific files surfaced in the inspected trade roots or semantic search; recorded PATH_CHECKED only.
- BLZ: two workbooks found under /Trade_Data/BELIZE, each with VALUE and QUANTITY tabs; these tabs provide the four direction/layer datasets.
- BOL: four separate FY2025-26 workbooks found under /Trade_Data/BOLIVIA.
- No change to the fixed 63-country denominator, CORE-672, Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0, production workflows or trading gates.

## 2. C390–C391 — Burundi and Bosnia and Herzegovina bounded path checks
- BDI Burundi: exact-name/semantic search plus recursive inspection of the four known trade roots found no country folder/files. Status PATH_CHECKED, not zero trade and not proof of absence from the entire Library.
- BIH Bosnia and Herzegovina: same bounded checks found no country folder/files. Status PATH_CHECKED, not zero trade and not proof of absence from the entire Library.
- Reopen only when new country folders/files, an official source receipt, or a distinct Library location becomes available. No proxy dataset or synthetic HS8 rows used.

## 3. C392 — Belize (BLZ): two workbooks / four tabs
Files in /Trade_Data/BELIZE:
| File | Tabs / rows | Bytes | SHA-256 |
|---|---|---:|---|
| BELIZE_IMPORT_HS8.xlsx | VALUE 13; QUANTITY 13 | 6,969 | 368eb98914eb178982044f4f4131a317baea438b8ffbf783cadba76ff0a269a0 |
| BELIZE_EXPORT_HS8.xlsx | VALUE 484; QUANTITY 484 | 58,310 | 576050c0899894a2ee51c832db7c6ebc63dd2e0e26c8cef928d597c9fa885964 |

### Pair and HS8 QA
- Import VALUE/QUANTITY: exact HS-string join 13/13; zero unmatched, duplicates, description mismatches or country-label mismatches; strict numeric HS8 13/13; blank Unit Name 0.
- Export VALUE/QUANTITY: exact HS-string join 484/484; zero unmatched, duplicates, description mismatches or country-label mismatches; strict numeric HS8 478/484; six seven-digit codes retained unchanged; one blank Unit Name. No padding, fuzzy matching, parent substitution or unit conversion.
- Pairing PASS both directions. Strict-HS8 Import PASS, Export PARTIAL. Source receipts, extraction timestamp and mapping vintage UNKNOWN.

### Belize trade signals (USD)
- Import workbook sum USD1,220,316 across 13 HS8 rows. Leaders: 90314900 optical instruments USD792,555; 23080000 vegetable materials/waste for animal feed USD334,187; 84099949 diesel-engine parts USD48,028.
- Export workbook sum USD16,079,834 across 484 rows. Leaders: 24022090 cigarettes containing tobacco USD4,377,375; 84389010 sugar-manufacturing machinery parts USD1,609,056; 61051090 cotton shirts USD731,761; 85371090 electrical control boards USD465,030; 30049099 retail medicines USD414,133; 62044390 synthetic-fibre dresses USD363,938.
- Non8 export codes: 6 rows, USD17,643. Quantity units: Export KGS 315, NOS 158, SQM 5, MTR 2, MTS 1, THD 1, PRS 1 and blank 1; do not aggregate across units.
- Official Embassy of India page reports calendar-2025 trade exports USD16.607m and imports USD0.253m; its 2025 main exports include tobacco, pharmaceuticals, automotive, chemicals, apparel, iron/steel and electrical machinery; imports include animal feed and aluminium scrap. This is a calendar-year benchmark, not an exact FY2025-26 reconciliation. The workbook's FY-labelled sums differ (USD16.080m exports, USD1.220m imports), so period/source scope must remain OPEN until the official extract receipt and observation vintage are recovered. Source: https://www.indiainmexico.gov.in/index.php/eoimx_pages/MTUz.
- MEA's Jan-2025 Belize brief lists 2023 exports from India including cigarettes/tobacco, engineering goods, medicines and textiles; it is historical context, not FY25-26 validation. Source: https://www.mea.gov.in/Portal/ForeignRelation/India-Belize-Jan-2025.pdf.

## 4. C393 — Bolivia (BOL): four separate FY2025-26 workbooks
| Direction / layer | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | BOLIVIA_IMPORT_HS8_VALUE_2025-26.xlsx | 46 | 9,580 | 26d7aca8d0364d7c313881749a350eaf3ba379dac568498c2a1982d8823d519e |
| Import quantity | BOLIVIA_IMPORT_HS8_QUANTITY_2025-26.xlsx | 46 | 9,396 | 4d891d97a12c07439e2b04b2369a154827b994a145a2b5c4badc591be5364749 |
| Export value | BOLIVIA_EXPORT_HS8_VALUE_2025-26.xlsx | 812 | 50,566 | d41ddb09fba2f1ceb3f38a3c9a270ddd28fa1ec6472de3b9e442432d1df99013 |
| Export quantity | BOLIVIA_EXPORT_HS8_QUANTITY_2025-26.xlsx | 812 | 46,870 | 35a7aeb93f5df3a0cc4a6a956bdd0bc336dc927e2c95c12780223e379dda3d2a |

### Pair and HS8 QA
- Import exact HS-string join 46/46; Export 812/812; zero unmatched, duplicates, shared-code description mismatches or country-label mismatches.
- Strict numeric HS8: Import 46/46 PASS; Export 798/812 PARTIAL, 14 seven-digit source strings retained unchanged. Quantity Unit Name blanks: Import 0, Export 2. No unit inference or aggregation across different units.
- Pairing PASS both directions; strict-HS8 Import PASS / Export PARTIAL. Source filter/receipt, extraction timestamp and effective mapping vintage UNKNOWN.

### Bolivia trade signals (USD)
- Import sum USD1,257,809,523; Export sum USD55,990,253; combined USD1,313,799,776. Diplo's MEA-linked country brief reports FY2025-26 imports USD1,257.81m and total trade USD1,313.80m (implied exports USD55.99m), matching the workbook sums to rounding. This is a strong aggregate check, not source-vintage proof. Source: https://www.diplo.in/guides/bolivia/trade-and-investment.
- Import is exceptionally concentrated in gold: HS71081290 unwrought gold other forms USD1,205,730,972; HS71081210 gold >=99.5% purity USD47,813,066; combined USD1,253,544,038, about 99.66% of the workbook import total. Next: HS26171000 antimony ores USD3,151,918; HS25280010 natural sodium borates USD505,316; HS44092990 wood USD207,633.
- Export leaders: HS30049099 retail medicines USD8,199,189; HS73082011 transmission-line towers USD7,949,047; HS87112029 motorcycles 75–250cc USD2,903,950; HS30024129 other vaccines/biologicals USD2,568,977; HS87032291 passenger cars 1,000–1,500cc USD1,805,517; HS40117000 agricultural/forestry tyres USD1,796,343; HS13019099 oleoresins USD1,475,913; HS29302010 selected fungicides USD1,214,462; HS30049057 antitubercular medicines USD1,149,296; HS30024123 MMR vaccine USD1,129,630.
- Non8 export rows: 14; combined USD39,232. No non8 import rows. Quantity units: Import KGS 35, NOS 8, MTR 2, CBM 1; Export KGS 565, NOS 225, SQM 6, MTR 6, PRS 4, KG 2, TON 2, blank 2. Never sum these heterogeneous units.
- WITS/UN Comtrade calendar-2025 data records India importing HS6 7108 gold from Bolivia USD858.320m / 7,772 kg. This supports the broader country-product signal but is a calendar-year HS6 record, not the FY25-26 HS8 line reconciliation. Source: https://wits.worldbank.org/trade/comtrade/en/country/All/year/2025/tradeflow/Imports/partner/BOL/product/7108.
- KEC International is a listed transmission-line/tower capability lead; its official materials document broad T&D capabilities and a global footprint, but reviewed materials do not identify a Bolivia-specific HS73082011 shipment/contract. Therefore no issuer-to-HS8 attribution. Source: https://www.kecrpg.com/company and https://www.kecrpg.com/public/media/annualReportMedia/KEC_Annual_Report_2024-25.pdf.

## 5. Listed Indian issuer attribution — all three countries
- Belize: no named exporter/importer/consignee data in workbooks; no listed issuer-to-HS8 shipment attribution.
- Bolivia: gold importer identities are not in workbooks; no listed gold importer/refiner attribution. KEC tower capability is not evidence of Bolivia supply; no exact issuer shipment/contract evidence.
- Burundi and Bosnia: no files; no issuer mapping.
- Sector relevance is not issuer attribution. No company revenue, order book, margin, country rank, GCR composite score or stock signal is inferred.

## 6. Acceptance matrix
| Gate | Burundi | Bosnia & Herzegovina | Belize | Bolivia |
|---|---|---|---|---|
| Library path/file discovery | PATH_CHECKED | PATH_CHECKED | PASS; two workbooks/four tabs | PASS; four workbooks |
| Import pairing | NOT_TESTED | NOT_TESTED | PASS 13/13 | PASS 46/46 |
| Export pairing | NOT_TESTED | NOT_TESTED | PASS 484/484 | PASS 812/812 |
| Strict HS8 | UNKNOWN | UNKNOWN | Import PASS; export 478/484 PARTIAL | Import PASS; export 798/812 PARTIAL |
| Unit quality | UNKNOWN | UNKNOWN | PARTIAL; one blank export unit | PARTIAL; two blank export units |
| Aggregate official cross-check | NOT_TESTED | NOT_TESTED | OPEN; CY2025 and FY25-26 differ | PASS to rounded FY25-26 aggregate |
| Source receipt/filter | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Extraction timestamp | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Effective HS mapping vintage | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Exact listed issuer-HS8 link | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| FULL_PASS / GCR ranking | NOT_AUTHORIZED | NOT_AUTHORIZED | NOT_AUTHORIZED | NOT_AUTHORIZED |

## 7. Next actions
1. BDI/BIH: reopen only if new Library country folders/files or official extract receipts surface.
2. Belize: obtain source filter receipt and exact FY observation vintage; reconcile FY file sums against official FY rather than calendar-year trade; resolve the single blank export unit and six seven-digit export strings only from official source evidence.
3. Bolivia: obtain source filter receipt, extraction timestamp and mapping vintage; resolve two blank export units and 14 seven-digit export strings only from source evidence; keep the 99.66% gold concentration separate from issuer attribution.
4. Continue the next fixed-63 NOT_INVENTORIED country after fresh preflight.

## 8. Integrity and constraints
- All raw workbook hashes above were computed from exact Library bytes. No data rows modified. No HS padding/fuzzy joins/parent substitutions/unit conversions.
- ₹0 spend; no paid APIs; no external contact; no production integration or workflow dispatch.
- Fixed-63 cohort and all production invariants unchanged. UNKNOWN is neither PASS nor FAIL.
