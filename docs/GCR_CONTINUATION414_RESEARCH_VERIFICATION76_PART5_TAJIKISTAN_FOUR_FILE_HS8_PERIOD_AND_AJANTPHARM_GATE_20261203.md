# GCR Continuation 414 — Tajikistan (TJK) four-file HS8 trade and listed-issuer gate
Date: 2026-12-03 (Asia/Kolkata)
Fixed cohort: 63 countries; denominator unchanged.
Period under review: FY2025-26, with FY2026-27 monthly columns interleaved in source workbooks.

## 1. Mandatory preflight and duplicate control
- Reopened the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 HS8 inventory before selection.
- Earlier Tajikistan C240 relates to the separate national BOP/IIP route (NBT XLSX retrieval limitation). That work remains SOURCE_FOUND / PARTIAL / NOT PASS; it is not the bilateral merchandise-trade overlay. No C240 route, IMF query or BOP panel was repeated.
- The fixed-63 manifest still had TJK as NOT_INVENTORIED. Four country-labelled Tajikistan workbooks were found in Library search and selected for C414.
- No CORE-672, Engines A–E, production selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0, weights, gates or workflows were changed.

## 2. Library file inventory and raw integrity
| Direction / layer | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import quantity | TAJIKISTAN_IMPORT_HS8_Quantity.xlsx | 5 | 7,327 | 2d01920b7d829d5cd630ee39af89e9854975596fd5103ed4cd9c6bd397d9c813 |
| Import value | TAJIKISTAN_IMPORT_HS8_Value_INR_USD.xlsx | 5 | 7,528 | 708d713f61cbf3fea7bb696f67ea9229358deaee9e8525083d47804f55e7f601 |
| Export quantity | TAJIKISTAN_EXPORT_HS8_Quantity.xlsx | 641 | 73,230 | cf239f680c3359790044ba51a7a3f5ac98e4c7ee02899532d173db1c11abe325 |
| Export value | TAJIKISTAN_EXPORT_HS8_Value_INR_USD.xlsx | 641 | 113,628 | c130fbf51cb54df1ef4353e13578ac37182104ec91d79c1edd64ab14478407f7 |

## 3. Exact pair and strict-HS8 QA
- Import value/quantity: exact source HS-code cell matching 5/5; zero unmatched either side, zero duplicates, zero description/country mismatches. All five codes are eight numeric digits; all quantity units KGS; no blank descriptions or units.
- Export value/quantity: exact source HS-code cell matching 641/641; zero unmatched either side, zero duplicates and zero country-label mismatches. Three rows have blank descriptions in both value and quantity workbooks (HS 29242999, 29333999, 84159090); remaining shared descriptions match. Export quantity units: KGS 449, NOS 177, SQM 6, MTR 4, PRS 2, KG 1, plus two whitespace-only unit cells. Do not infer the two units or aggregate unlike units.
- Strict numeric eight-digit HS: Import 5/5 PASS; Export 609/641 PARTIAL. Thirty-two export source code values are not eight digits, retained unchanged. HS codes are numeric Excel cells; QA matched exact source cell values and represented digits without padding. No zero-padding, fuzzy matching, parent-code substitution or classification correction.
- Pairing gate PASS in both directions; strict-HS8 gate PARTIAL on exports.

## 4. Period coverage and totals
- Import value/quantity workbooks contain only four FY2025-26 monthly columns (December, January, February, March) plus five FY2026-27 monthly columns. FY2025-26 visible import subtotal = USD791,819. This is not a verified 12-month import series; do not treat the FY2026-27 columns as FY2025-26.
- Export value/quantity workbooks contain all twelve FY2025-26 monthly columns and six FY2026-27 columns. Excluding FY2026-27 columns, FY2025-26 export sum = USD58,120,273.
- Embassy of India Dushanbe / Department of Commerce reports FY2025-26 Indian exports to Tajikistan USD58.12m and imports USD0.79m. PIB's 12th Joint Commission release independently repeats exports USD58.12m, +27.23% YoY and identifies drug formulations/biologicals as the leading export group. Export workbook sum reconciles to the rounded official figure (USD273 difference); import four-month subtotal is close to the official annual total but missing eight month columns remain an OPEN coverage exception, not proof of complete import coverage.
- Source filter/query receipt, extraction timestamp and effective HS mapping vintage are not supplied in the workbooks/context; provenance and vintage remain UNKNOWN.

## 5. HS8 product signals
### India imports from Tajikistan — four visible FY2025-26 months only
| HS8 | Description | USD visible subtotal |
|---|---|---:|
| 13019013 | Asafoetida | 791,819 |
| 27011290 | Bituminous coal, other | 0 |
| 28044090 | Other oxygen | 0 |
| 73110090 | Other pressure containers for compressed gases | 0 |
| 85049010 | Transformer parts | 0 |

Do not rank the above as a complete annual import basket; the source import extract has only four FY2025-26 month columns.

### India exports to Tajikistan — full twelve FY2025-26 month columns
| HS code as stored | Description | USD |
|---|---|---:|
| 30049099 | Other retail medicines | 18,084,188 |
| 2023000 | Frozen boneless bovine meat | 7,175,414 |
| 17011490 | Other cane sugar | 3,041,579 |
| 30042019 | Other cephalosporins and derivatives | 2,103,654 |
| 69072100 | Ceramic tiles, water absorption coefficient ≤0.5% | 1,429,565 |
| 30024129 | Other biological preparations | 1,353,854 |
| 30049069 | Other NSAID/analgesic/antipyretic medicines | 1,214,678 |
| 30049022 | Metronidazole formulations | 1,128,308 |
| 21069099 | Other food preparations | 1,005,932 |
| 30049029 | Other anthelmintic/antiamoebic/antiprotozoal/antifungal medicines | 964,334 |
| 30024123 | Measles, mumps and rubella vaccine | 923,678 |
| 30049011 | Ayurvedic medicaments | 845,976 |

HS code 2023000 is seven digits and remains a non-HS8 exception; no padding. Three export rows have blank descriptions; no product is inferred for those rows. The leading HS30049099 product and other drug/biological lines are directionally consistent with PIB's official statement that drug formulations and biologicals led FY2025-26 Indian exports to Tajikistan.

## 6. Listed issuer / country / product gate
- MEA bilateral brief (June 2026) records an Indian government credit line in 1995 to establish a pharmaceutical plant in Tajikistan, naming Ajanta Pharma. NSE filing confirms Ajanta Pharma Limited is listed under symbol AJANTPHARM and its reported business segment is Pharmaceutical.
- This is a historical country-level pharma-sector relationship and a relevant listed-issuer research lead only. It does NOT establish that Ajanta Pharma supplied HS30049099, HS30042019 or HS30024129 in FY2025-26, nor any current export, revenue, order book or shipment share.
- The workbooks contain no exporter, manufacturer, consignee, invoice, bill-of-entry or transaction identifier. Exact listed issuer-to-HS8 shipment allocation remains NOT_ESTABLISHED. No issuer is assigned to the asafoetida import line or the seven-digit frozen-meat line.
- No stock signal, country ranking or composite GCR score is produced.

## 7. Acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four Library files found | PASS | Two import and two export files, all country-labelled TAJIKISTAN |
| Import pair | PASS | 5/5 exact source code cell matches |
| Export pair | PASS | 641/641 exact source code cell matches |
| Import strict HS8 | PASS | 5/5 |
| Export strict HS8 | PARTIAL | 609/641; 32 non-eight-digit codes retained |
| Export descriptions | PARTIAL | Three blank descriptions in both paired files |
| Export quantity units | PARTIAL | Two whitespace-only units; heterogeneous units otherwise preserved |
| Import period coverage | PARTIAL | Only four FY2025-26 months; FY2026-27 columns interleaved |
| Export period coverage | PASS for visible FY25-26 months | Twelve FY2025-26 monthly columns present |
| Aggregate cross-check | PASS export / PARTIAL import | Export matches official rounded figure; import subtotal near official FY total but month coverage incomplete |
| Source receipt/filter/query | UNKNOWN | Not supplied |
| Extraction timestamp | UNKNOWN | Not supplied |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| Listed issuer exact-HS8 shipment | NOT_ESTABLISHED | Ajanta is historical country-sector lead only |
| Country FULL_PASS / GCR rank | NOT_AUTHORIZED | Coverage, source vintage and issuer allocation gates remain open |

## 8. Next actions
1. Obtain a complete twelve-month FY2025-26 import extract or official confirmation of the missing eight months; keep FY2026-27 values separate.
2. Obtain official source filter/query receipt, extraction timestamp and HS mapping vintage for all four files.
3. Resolve the 32 non-eight-digit export strings and three blank descriptions only with source-backed corrections; never pad or infer.
4. Search official listed-company filings/stock-exchange disclosures for Tajikistan-specific FY2025-26 shipment/contract evidence. Reopen Ajanta only on explicit current product/shipment attribution.
5. Continue fixed-63 queue with Timor-Leste (TLS) after fresh preflight; no repeat of Tajikistan C240 BOP route.

## 9. Integrity and constraints
- Raw SHA-256 values above were computed from exact Library workbook bytes.
- FY2026-27 columns were excluded from FY2025-26 sums. No source rows were modified.
- ₹0 spend; no paid APIs; no external contact; no workflow dispatch; no production integration.
- Fixed 63-country denominator unchanged. UNKNOWN is neither PASS nor FAIL.
