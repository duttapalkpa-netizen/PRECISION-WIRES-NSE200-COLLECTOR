# GCR Continuation 420 — Uzbekistan (UZB) four-file HS8 trade and non8 concentration / issuer gate
Date: 2026-12-03 (Asia/Kolkata)
Target period: FY2025-26 (April 2025–March 2026); FY2026-27 columns separated.
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight and duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 HS8 inventory after UKR C419.
- Uzbekistan (UZB) was the next NOT_INVENTORIED country. Library folder /UZBEKISTAN contains IMPORT_HS8 and EXPORT_HS8, each with value and quantity workbooks.
- No prior UZB merchandise HS8 four-file audit was present. Any country-level macro/BOP work remains separate.
- No CORE-672, Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0, weights, gates or workflows changed.

## 2. Four Library files and raw-byte integrity
| Direction / layer | File | Product rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | UZBEKISTAN_IMPORT_Value_INR_USD.xlsx | 105 | 24,689 | a914630d8f242ac7db41be9cc0f25f2b4e5d2797b598344fb68ffaac46417a86 |
| Import quantity | UZBEKISTAN_IMPORT_Quantity_QTY.xlsx | 105 | 18,204 | 453ea40afddfa2bdc9941e916995436a2e9c2e1f7c8a0a99ceade41478b5b324 |
| Export value | UZBEKISTAN_EXPORT_Value_INR_USD.xlsx | 2,154 | 380,435 | 1155ee95766f7d8a5869e470e82b9a40d706373c083b9123202d27f15dba6a48 |
| Export quantity | UZBEKISTAN_EXPORT_Quantity_QTY.xlsx | 2,154 | 231,054 | c471b3ffdde998b5b4e52327729e4f85415762d95aa1edf293ddd158f6662f04 |

All rows in the four workbooks identify Country Name = UZBEKISTAN.

## 3. Exact pair, strict-HS8 and row-quality QA
- Import value/quantity exact ordered HS-string join: 105/105; zero unmatched either direction; zero duplicate HS codes; zero shared-code description mismatches; zero country-label mismatches. Strict numeric HS8 94/105; 11 non8 source strings retained unchanged. One blank description in both paired files; one whitespace-only blank Unit Name.
- Export value/quantity exact ordered HS-string join: 2,154/2,154; zero unmatched either direction; zero duplicate HS codes; zero shared-code description mismatches; zero country-label mismatches. Strict numeric HS8 2,095/2,154; 59 non8 source strings retained unchanged. Twelve blank descriptions in both paired files; two whitespace-only blank Unit Name rows.
- Import quantity units: KGS 75, NOS 24, SQM 2, MTR 2, CTM 1, plus one whitespace-only blank. Export quantity units: KGS 1,502, NOS 579, SQM 29, MTR 14, PRS 8, CTM 6, KG 4, TON 4, THD 3, LTR 2, CRT 1, plus two whitespace-only blanks.
- No code padding, fuzzy joins, parent-code substitution, product inference for blank descriptions, unit conversion or aggregation across unlike units.

## 4. Period coverage and aggregate values
- Both value workbooks contain all 12 FY2025-26 monthly columns (April 2025–March 2026) plus six FY2026-27 monthly columns. FY2026-27 columns are excluded from FY2025-26 sums.
- FY2025-26 India imports from Uzbekistan workbook sum: USD14,637,118. Strict-HS8 subtotal USD13,453,377; non8 subtotal USD1,183,741.
- FY2025-26 India exports to Uzbekistan workbook sum: USD657,914,099. Strict-HS8 subtotal USD256,346,790; non8 subtotal USD401,567,309.
- Combined workbook value: USD672,551,217. The FY2025-26 export workbook sum aligns closely with a TradeStat-derived secondary figure of about USD658m. Source: https://www.importsandexports.in/markets/uzbekistan.
- Official PIB (19 June 2026) reports Uzbekistan's own calendar-2025 statistics: trade turnover USD1.3bn, Uzbekistan exports to India USD164.6m and imports from India USD1.15bn. This is a different reporter and calendar-year basis, not a direct FY2025-26 Indian TradeStat comparison. The very large directional difference versus the Library import-value subtotal USD14.637m remains an OPEN source/reporting-basis exception; do not force reconciliation across reporter/period. Source: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2275405&lang=2&reg=48.
- Source filter/query receipt, extraction timestamp and effective HS mapping vintage are not supplied; provenance/vintage remain UNKNOWN.

## 5. Major strict-HS8 import products — India imports from Uzbekistan
| HS8 | Product | USD |
|---|---|---:|
| 13019013 | Asafoetida | 4,543,885 |
| 31043000 | Potassium sulphate | 2,009,803 |
| 74111000 | Tubes and pipes of refined copper | 1,658,110 |
| 50020010 | Raw mulberry silk | 1,246,741 |
| 31021090 | Urea | 1,163,836 |
| 47061000 | Cotton linters pulp | 564,812 |
| 79011200 | Unalloyed zinc, <99.99% zinc | 431,920 |
| 25030010 | Sulphur recovered as crude-oil refining by-product | 380,007 |
| 41041100 | Bovine leather, wet-blue/full grain | 314,014 |
| 13021990 | Other vegetable-derived extracts | 132,943 |
| 71102100 | Unwrought/powder palladium | 83,071 |
| 90318000 | Other measuring/checking instruments | 78,375 |
| 18069090 | Other cocoa food preparations | 70,405 |
| 29212100 | Ethylenediamine and its salts | 69,492 |
| 26203090 | Other ash/residues containing mainly copper | 68,229 |

The 11 non8 import rows total USD1.184m; leading non8 lines include kidney beans HS string 7133300 USD470,796, other dried legumes 7133990 USD241,717 and Artemia cysts 5119140 USD174,751. These remain outside strict-HS8 ranking.

## 6. Major strict-HS8 export products — India exports to Uzbekistan
| HS8 | Product | USD |
|---|---|---:|
| 30049099 | Other retail medicines | 35,454,677 |
| 30049069 | Other NSAID / analgesic / antipyretic medicines | 7,746,075 |
| 30024119 | Other vaccines / biological preparations | 7,395,042 |
| 87089900 | Other motor-vehicle parts/accessories | 6,489,575 |
| 32041680 | Reactive black dyes | 6,068,981 |
| 30042019 | Other cephalosporins and derivatives | 5,484,945 |
| 30049022 | Metronidazole formulations | 4,662,508 |
| 30049066 | Mefenamic acid / diclofenac / piroxicam / tenoxicam / meloxicam formulations | 4,571,172 |
| 84212190 | Other water filtering/purifying machinery | 4,003,978 |
| 30041090 | Other penicillin/streptomycin medicaments | 3,817,654 |
| 24022040 | Cigarettes, specified filter/length class | 3,379,451 |
| 24039990 | Other manufactured tobacco extracts/essences | 3,376,595 |
| 30049029 | Other anthelmintic / antiprotozoal / antifungal medicines | 3,265,374 |
| 30024123 | MMR vaccine | 2,873,289 |
| 30049079 | Other antihypertensive medicines | 2,728,053 |

### Large non8 export concentration — not strict-HS8 evidence
| Source HS string | Description | USD |
|---|---|---:|
| 2023000 | Frozen boneless bovine meat | 301,133,442 |
| 8039010 | Fresh bananas | 83,882,167 |
| 2062900 | Other frozen bovine edible offal | 5,734,491 |
| 9093129 | Other cumin seeds | 4,459,162 |
| 7132010 | Kabuli chana | 2,162,825 |

- Non8 exports total USD401.567m, about 61.0% of all export workbook value. The two largest non8 rows (frozen boneless bovine meat and bananas) total USD385.016m (~58.5% of the export workbook total). Both source strings are seven digits; they are excluded from strict-HS8 ranking and are not padded.
- Strict-HS8 export subtotal is USD256.347m. The apparent national export total cannot be treated as a strict-HS8 product total while these large non8 records remain unresolved.

## 7. Listed Indian issuer / product-country gate
- MEA's August-2025 India-Uzbekistan brief describes Indian exports as pharmaceuticals, mechanical equipment, vehicle parts, frozen buffalo meat, optical instruments/equipment and mobile phones; Indian imports include fruit/vegetable products, fertilizers, juice products/extracts and lubricants. This supports product-country context only. Source: https://www.mea.gov.in/Portal/CountryNews/20372_India-Uzbekistan-Aug-2025.pdf.
- PIB's June-2026 India-Uzbekistan IGC release identifies pharmaceuticals, medical devices, agricultural products, processed foods, agricultural machinery, engineering goods, electrical machinery, automobiles, auto components and tractor accessories as sectors for expansion. It also reports the 2025 calendar-year bilateral trade figures cited above.
- No reviewed official source in this audit ties a named listed Indian issuer to the exact HS8 Uzbekistan shipment lines. Pharmaceutical exports (HS30), vehicle parts (HS87089900), fertilizer imports (HS31043000/31021090), copper tubes, silk and extracts are sector research leads only. Do not assign these totals to Dr Reddy's, Sun Pharma, Cipla, Mahindra, Bajaj, Tata Motors, Coromandel, Chambal or any other issuer without shipment/contract/importer evidence.
- The huge non8 frozen-meat and banana values are not issuer-attributed and cannot be used to rank listed companies.
- Exact listed issuer-to-HS8 shipment attribution remains NOT_ESTABLISHED. No issuer revenue, order book, margin, stock signal, GCR rank or composite score is inferred.

## 8. Acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four Library files found | PASS | All four exact files in /UZBEKISTAN/IMPORT_HS8 and EXPORT_HS8 |
| Import value/quantity pairing | PASS | 105/105 exact HS strings |
| Export value/quantity pairing | PASS | 2,154/2,154 exact HS strings |
| Import strict numeric HS8 | PARTIAL | 94/105; 11 non8 |
| Export strict numeric HS8 | PARTIAL | 2,095/2,154; 59 non8 |
| Blank descriptions / units | PARTIAL | Import 1 blank desc/1 blank unit; export 12 blank desc/2 blank units |
| FY2025-26 monthly coverage | PASS | 12 months present; FY26-27 separated |
| Export aggregate cross-check | PARTIAL / source-basis open | Workbook USD657.914m close to secondary TradeStat-derived USD658m; official Uzbek calendar-2025 reporter figures differ materially |
| Import aggregate cross-check | UNKNOWN / OPEN | FY25-26 Indian source benchmark not found; Uzbek calendar-2025 source differs by reporter/period |
| Source filter/query receipt | UNKNOWN | Not supplied |
| Extraction timestamp | UNKNOWN | Not supplied |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| Listed issuer exact-HS8 shipment | NOT_ESTABLISHED | No named exporter/importer/consignee evidence |
| Country FULL_PASS / GCR composite | NOT_AUTHORIZED | 61% export value in non8 rows; provenance and source-basis gates open |

## 9. Next actions
1. Obtain official DGCIS/TIA source filter/query receipt, country selection, extraction timestamp and effective HS mapping vintage.
2. Resolve the 11 import and 59 export non8 strings only with official source corrections; never pad or fuzzy-match.
3. Resolve one import and twelve export blank descriptions and one import / two export blank quantity units from source evidence.
4. Reconcile the USD14.637m FY2025-26 Indian import-value workbook with the official reporter/period basis; do not substitute calendar-2025 Uzbek figures.
5. Obtain named exporter/importer, bill-of-entry, consignee or company disclosure before attributing pharmaceutical, meat, banana, vehicle-part or fertilizer HS8 values to listed issuers.
6. Continue with the final NOT_INVENTORIED fixed-63 member after fresh preflight.

## 10. Integrity and constraints
- Raw SHA-256 values computed from exact Library workbook bytes. No rows modified.
- FY2026-27 monthly columns excluded from FY2025-26 sums.
- No HS padding, fuzzy joins, parent-code substitution, product inference, unit conversion or heterogeneous-unit aggregation.
- ₹0 spend; free official sources only; no external contact; no workflow dispatch or production integration.
- Fixed 63-country denominator unchanged. UNKNOWN is neither PASS nor FAIL. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
