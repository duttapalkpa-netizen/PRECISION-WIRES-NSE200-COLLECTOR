# Research Verification 76 — Part 5 / GCR Continuation 420: Uzbekistan four-file HS8 trade and listed-issuer product gate
Date: 2026-12-03 (Asia/Kolkata)
Country: Uzbekistan (UZB)
Period: FY2025-26 (FY2026-27 columns excluded)

## 1. Preflight and duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest. UZB was the next NOT_INVENTORIED member after UKR C419.
- No prior UZB trade-overlay four-file QA was present in the current master files.
- Existing Uzbekistan national/BOP work, if any, was not repeated; this audit is limited to the four Library trade workbooks and product/issuer bridge.

## 2. Four Library files and raw integrity
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | UZBEKISTAN_IMPORT_Value_INR_USD.xlsx | 105 | 24,689 | a914630d8f242ac7db41be9cc0f25f2b4e5d2797b598344fb68ffaac46417a86 |
| Import quantity | UZBEKISTAN_IMPORT_Quantity_QTY.xlsx | 105 | 18,204 | 453ea40afddfa2bdc9941e916995436a2e9c2e1f7c8a0a99ceade41478b5b324 |
| Export value | UZBEKISTAN_EXPORT_Value_INR_USD.xlsx | 2,154 | 380,435 | 1155ee95766f7d8a5869e470e82b9a40d706373c083b9123202d27f15dba6a48 |
| Export quantity | UZBEKISTAN_EXPORT_Quantity_QTY.xlsx | 2,154 | 231,054 | c471b3ffdde998b5b4e52327729e4f85415762d95aa1edf293ddd158f6662f04 |

## 3. Exact pairing / strict-HS8 QA
- Import value/quantity exact HS-string join: 105/105; zero unmatched, duplicate codes, description mismatches or country-label mismatches.
- Export value/quantity exact HS-string join: 2,154/2,154; zero unmatched, duplicate codes, description mismatches or country-label mismatches.
- Strict numeric HS8: Import 94/105 (11 non8); Export 2,095/2,154 (59 non8). All non8 source strings retained unchanged; no zero-padding, fuzzy matching, parent-code substitution or unit conversion.
- Blank descriptions: Import 1; Export 12. Blank/whitespace quantity units: Import 1; Export 2.
- Both value workbooks contain 12 FY2025-26 USD monthly columns plus six FY2026-27 columns. Only the 12 FY2025-26 months were summed.

## 4. FY2025-26 totals and external cross-check
- India imports from Uzbekistan: USD14.637118m.
- India exports to Uzbekistan: USD657.914099m.
- Combined workbook total: USD672.551217m.
- The FY2025-26 TradeStat-derived secondary cross-check reports exports USD657.91m and imports USD14.64m, matching the workbook sums to rounding. The cross-check identifies Department of Commerce TradeStat as its source; treat it as a corroborating transcription, not a replacement for the Library files.
- Uzbekistan's own 2025 calendar-year figures reported by the Government of India/PIB are different-reporter, different-period statistics: Uzbekistan reported bilateral turnover USD1.3bn, exports to India USD164.6m and imports from India USD1.15bn. Do not combine these with India's FY2025-26 reporter data.
- Source filter/query receipt, extraction timestamp and effective HS mapping vintage remain UNKNOWN.

## 5. Product patterns — FY2025-26 workbook values
### India imports from Uzbekistan — top strict HS8
| HS8 | Description | USD |
|---|---|---:|
| 13019013 | Asafoetida | 4,543,885 |
| 31043000 | Potassium sulphate | 2,009,803 |
| 74111000 | Refined copper tubes and pipes | 1,658,110 |
| 50020010 | Mulberry raw silk | 1,246,741 |
| 31021090 | Other urea | 1,163,836 |
| 47061000 | Cotton linters pulp | 564,812 |
| 79011200 | Unalloyed zinc, zinc content <99.99% | 431,920 |
| 25030010 | Sulphur recovered as by-product in crude-oil refining | 380,007 |
| 41041100 | Full-grain bovine hides in wet state | 314,014 |
| 13021990 | Other vegetable-derived extracts | 132,943 |

- Strict-HS8 import subtotal USD13.453377m; non8 import USD1.183741m. Largest non8 import rows: HS7133300 kidney beans USD470,796; HS7133990 other dried leguminous vegetables USD241,717; HS5119140 Artemia cyst USD174,751; HS8042090 other figs USD167,049.

### India exports to Uzbekistan — top strict HS8
| HS8 | Description | USD |
|---|---|---:|
| 30049099 | Other retail medicines | 35,454,677 |
| 30049069 | Other NSAID/analgesic/antipyretic medicines | 7,746,075 |
| 30024119 | Other biological/vaccine products | 7,395,042 |
| 87089900 | Other motor-vehicle parts/accessories | 6,489,575 |
| 32041680 | Reactive black dyes | 6,068,981 |
| 30042019 | Other cephalosporins and derivatives | 5,484,945 |
| 30049022 | Metronidazole formulations | 4,662,508 |
| 30049066 | Other NSAID/analgesic medicines | 4,571,172 |
| 84212190 | Other water-filtration/purification machinery | 4,003,978 |
| 30041090 | Other retail penicillin/streptomycin medicines | 3,817,654 |

- Strict-HS8 export subtotal USD256.346790m; non8 export USD401.567309m. The non8 portion is 61.0% of the full export workbook total, so the HS8-only ranking does not represent the whole export basket.
- Largest non8 export lines include HS2023000 frozen boneless bovine meat USD301.133442m and HS8039010 fresh bananas USD83.882167m. These source strings remain unchanged; no padding or assignment to HS8.

## 6. Listed Indian issuer / product bridge
- **Dr. Reddy's Laboratories (NSE: DRREDDY)** is a listed pharmaceutical issuer with a publicly reported Uzbekistan pharma-sector presence: Uzbekistan's pharmaceutical-industry agency met Dr. Reddy's representatives in July 2025 to discuss potential cooperation and localisation. This is a country/product channel lead, not evidence of an executed shipment or allocation of the workbook's HS30049099 USD35.455m.
- Government of India's IndBiz profile lists Spark Minda as supplying auto parts in Uzbekistan. This supports an auto-component channel lead; the exact listed corporate entity and any allocation to HS87089900 USD6.490m are not established by the workbook.
- MEA's 2025 bilateral brief reports Indian investment across pharma, healthcare, education and residential development and names no exporter for the HS8 rows. The June 2026 PMO/PIB statement identifies pharma, engineering, electrical goods, automobiles and auto components as bilateral priority sectors.
- Exact listed issuer-to-HS8 shipment attribution remains NOT_ESTABLISHED. No company revenue, market share, order book, margin or stock signal is inferred.

## 7. Acceptance matrix
| Gate | Result |
|---|---|
| Four Library files found | PASS |
| Import exact pairing | PASS 105/105 |
| Export exact pairing | PASS 2,154/2,154 |
| Import strict HS8 | PARTIAL 94/105 |
| Export strict HS8 | PARTIAL 2,095/2,154 |
| Blank descriptions | 1 import / 12 export |
| Blank quantity units | 1 import / 2 export |
| FY2025-26 monthly coverage | PASS; 12 months used, FY26-27 excluded |
| External aggregate cross-check | MATCHES TradeStat-derived rounded figures |
| Source filter/query receipt, extraction timestamp, HS mapping vintage | UNKNOWN |
| Country/product issuer channels | Dr. Reddy's pharma and Spark Minda auto-parts presence identified |
| Exact issuer-to-HS8 shipment | NOT_ESTABLISHED |
| Country FULL_PASS / GCR rank / composite / stock signal | NOT_AUTHORIZED |

## 8. Next actions
1. Obtain source filter/query receipt, exact extraction timestamp and effective HS mapping vintage for all four files.
2. Resolve 11 import and 59 export non8 strings, 1/12 blank descriptions and 1/2 blank units only with source-backed corrections.
3. Seek named exporter/consignee/contract evidence before assigning pharmaceutical or auto-component HS8 rows to Dr. Reddy's, Spark Minda or another listed issuer.
4. Continue with the final fixed-63 NOT_INVENTORIED member, Samoa (WSM), after fresh preflight.

## 9. Integrity
- Raw SHA-256 captured from exact Library bytes. No source rows edited.
- FY2026-27 columns excluded from FY2025-26 calculations.
- ₹0 spend, no paid APIs, no external contact, no workflow dispatch or production changes.
- CORE-672, Engines A–E, production selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
