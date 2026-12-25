# Research Verification 76 — Part 5 / GCR Continuation 401: Tajikistan four-file mixed-vintage HS8 and issuer gate
Date: 2026-12-03 (Asia/Kolkata)
Country: Tajikistan (TJK)

## 1. Preflight / duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 inventory before selecting TJK.
- Current manifest identified TJK as the next NOT_INVENTORIED country after C399–C400. No previous C401/TJK trade-overlay audit was found in the current master files.
- Existing Tajikistan country projects/BOP work were not repeated; this audit covers only the four trade workbooks and product/issuer gate.

## 2. Four Library files and raw integrity
| Direction | File | Data rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | TAJIKISTAN_IMPORT_HS8_Value_INR_USD.xlsx | 5 | 7,528 | 708d713f61cbf3fea7bb696f67ea9229358deaee9e8525083d47804f55e7f601 |
| Import quantity | TAJIKISTAN_IMPORT_HS8_Quantity.xlsx | 5 | 7,327 | 2d01920b7d829d5cd630ee39af89e9854975596fd5103ed4cd9c6bd397d9c813 |
| Export value | TAJIKISTAN_EXPORT_HS8_Value_INR_USD.xlsx | 641 | 113,628 | c130fbf51cb54df1ef4353e13578ac37182104ec91d79c1edd64ab14478407f7 |
| Export quantity | TAJIKISTAN_EXPORT_HS8_Quantity.xlsx | 641 | 73,230 | cf239f680c3359790044ba51a7a3f5ac98e4c7ee02899532d173db1c11abe325 |

## 3. Exact pairing / strict HS8
- Import value/quantity: 5/5 exact HS-string matches, 0 unmatched, 0 duplicates, 0 description mismatches, 0 country-label mismatches, 0 blank units. Strict numeric HS8 5/5.
- Export value/quantity: 641/641 exact HS-string matches, 0 unmatched, 0 duplicates, 0 description mismatches, 0 country-label mismatches. Two blank Unit Name rows: HS99930010 SAMPLES and HS99930090 SPECIAL TRANSACTIONS N.E.S.
- Strict numeric HS8 export 609/641; 32 source strings are not eight digits. They remain unchanged; no padding, fuzzy matching, parent-code substitution or unit conversion. One material non8 code is 2023000 (frozen boneless bovine meat).
- Pairing gate PASS both directions. Strict-HS8 gate Import PASS / Export PARTIAL.

## 4. Mixed vintage and period coverage — critical
- Import value and quantity workbooks contain only four FY2025-26 month columns: December, January, February and March. They also contain five columns for FY2026-27 (May, June, July, August and September). The four FY2025-26 import months sum to USD 791,819; the five FY2026-27 columns must not be mixed into FY2025-26.
- Export value and quantity workbooks contain all 12 FY2025-26 months plus six FY2026-27 months. FY2025-26-only export sum is USD 58,120,273. The FY2026-27 columns were excluded from this total.
- Official Embassy of India Dushanbe / Department of Commerce reports FY2025-26 Indian exports to Tajikistan USD58.12m and imports USD0.79m. The export workbook's 12-month total reconciles to the official rounded figure; the import workbook's four-month subtotal also numerically matches the rounded annual import figure, but this does NOT prove that the other eight FY2025-26 monthly columns were zero or that the import workbook is complete.
- Therefore export annual aggregate cross-check = PASS at rounded level; import period coverage = PARTIAL / NOT PROVEN despite rounded subtotal agreement. Source receipt/filter/query, extraction timestamp and HS mapping vintage remain UNKNOWN.

## 5. FY2025-26 product patterns
### India imports from Tajikistan
Only five HS8 rows are present. HS13019013 Asafoetida accounts for USD791,819 across the four displayed FY2025-26 months; other rows (coal, oxygen, pressure containers, transformer parts) have zero or blank values in those four FY2025-26 month columns. Do not interpret the 4-month coverage as a complete annual basket.

### India exports to Tajikistan — top strict HS8 rows (12 months)
| HS8 | Description | USD |
|---|---|---:|
| 30049099 | Other retail medicines | 18,084,188 |
| 17011490 | Other cane sugar | 3,041,579 |
| 30042019 | Other cephalosporins and derivatives | 2,103,654 |
| 69072100 | Ceramic tiles, water absorption <=0.5% | 1,429,565 |
| 30024129 | Other biological/vaccine products | 1,353,854 |
| 30049069 | Other NSAID/analgesic/antipyretic medicines | 1,214,678 |
| 30049022 | Metronidazole formulations | 1,128,308 |
| 21069099 | Other food preparations | 1,005,932 |
| 30049029 | Other anthelmintic/antiamoebic/antiprotozoal/antifungal drugs | 964,334 |
| 30024123 | Measles, mumps and rubella vaccine | 923,678 |
| 30049011 | Ayurvedic medicaments | 845,976 |
| 30049039 | Other gastrointestinal medicines | 691,135 |
| 30041020 | Ampicillin medicines | 677,559 |
| 30041030 | Amoxycillin medicines | 677,260 |
| 84798970 | Chemical/pharmaceutical manufacturing machinery | 646,496 |

- The non8 export rows total USD7,974,696; the largest is HS string 2023000 (frozen boneless bovine meat) USD7,175,414. Do not pad it to eight digits.
- Official PIB/Commerce June 2026 describes FY2025-26 exports as led by drug formulations and biologicals, followed by pulses, dairy-related industrial machinery, medical/scientific instruments, tea, AYUSH/herbal products and refrigeration machinery. This broad category direction is consistent with the workbook's pharmaceutical concentration, but PIB's category summary does not certify individual HS8 rows or exporter identities.

## 6. Listed Indian issuer / product link gate
- MEA's 2022 bilateral brief identifies a 1995 India credit line for a Tajikistan pharmaceutical plant and names Ajanta Pharma in parentheses. This is historical country/product project context only; it does not establish that Ajanta Pharma exported any of the current FY2025-26 HS3004/HS3002 rows or operates the plant today.
- Ajanta Pharma's official company materials describe its specialty formulations and multi-country business, but the reviewed official company sources do not confirm Tajikistan-specific FY2025-26 shipments. Thus Ajanta is a historical pharma-country research lead, not a verified HS8 exporter.
- Embassy records country-level projects for KEC/RPG, BHEL, Kalpataru and Tata Power; those infrastructure projects are not attribution evidence for the present product rows.
- Exact listed issuer-to-HS8 shipment/consignee attribution = NOT_ESTABLISHED. Do not assign the USD18.084m HS30049099 line to Ajanta or any other listed company.

## 7. Acceptance matrix
| Gate | Result |
|---|---|
| Four Library files found | PASS |
| Import exact pairing | PASS 5/5 |
| Export exact pairing | PASS 641/641 |
| Import strict HS8 | PASS 5/5 |
| Export strict HS8 | PARTIAL 609/641 |
| Export blank units | OPEN 2 rows |
| Import FY2025-26 month coverage | PARTIAL; only Dec–Mar columns shown |
| Export FY2025-26 month coverage | PASS; all 12 months present |
| Official annual total cross-check | Export PASS rounded; import numerical subtotal agreement only, coverage unproven |
| Source filter receipt / extraction timestamp / HS mapping vintage | UNKNOWN |
| Exact listed issuer-to-HS8 shipment | NOT_ESTABLISHED |
| Country FULL_PASS / GCR rank / composite / stock signal | NOT_AUTHORIZED |

## 8. Next actions
1. Obtain the import extract version with all 12 FY2025-26 month columns or a DGCIS source receipt proving why only Dec–Mar are present; do not infer missing months are zero.
2. Obtain official filter/query receipt, extraction timestamp and HS mapping vintage for all four workbooks.
3. Resolve the 32 non8 export strings and two blank quantity units only with source-backed corrections.
4. Seek public shipment/customer/contract evidence before assigning pharma export HS8 rows to Ajanta or another listed issuer.
5. Continue with next fixed-63 NOT_INVENTORIED country, Timor-Leste (TLS), after fresh preflight.

## 9. Integrity
- Raw SHA-256 captured from exact Library bytes. No data rows edited.
- FY2026-27 columns were excluded from FY2025-26 calculations.
- ₹0 spend, no paid APIs, no external contact, no workflow dispatch, no production changes.
- CORE-672, Engines A–E, production selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
