# GCR Continuation 415 — Tanzania (TZA) four-file FY2025-26 HS8 trade and listed issuer/product-channel gate
Date: 2026-12-03 (Asia/Kolkata)
Period: FY2025-26; files also contain FY2026-27 columns
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight / duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest after C414 Tajikistan / El Salvador correction.
- C411 Rwanda, C412 Solomon Islands, C413–C414 El Salvador and C414 Tajikistan accepted work reused; no repeat.
- Tanzania (TZA) was next NOT_INVENTORIED. Four root-level generic-named files were accepted only after all country rows were checked as TANZANIA REP.

## 2. Four files and raw-byte integrity
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import Value | TANZANIA_REP_IMPORT_VALUE_INR_USD.xlsx | 310 | 64,218 | 3e74a68bbe3b452c997291246c1a568263bc25cc3b2d484aee7c5001124d1448 |
| Import Quantity | TANZANIA_REP_IMPORT_QUANTITY.xlsx | 310 | 41,271 | 2239df28a98cbe2aafb5679e8690eb66c45155a73760bcdca03e12ae255c41e8 |
| Export Value | TANZANIA_REP_EXPORT_VALUE_INR_USD.xlsx | 5,909 | 1,226,707 | 62fa824ec44fea7120d506110a7407c97b1343d5e6dbc60f6e6d5e9f5b18bc4e |
| Export Quantity | TANZANIA_REP_EXPORT_QUANTITY.xlsx | 5,909 | 687,083 | 1f4a7204f10806968bd3386388f249c6e420a97b98337dbe5da548c3b9a4fcb2 |

## 3. Exact pairing and strict-HS8 QA
- Import Value/Quantity ordered numeric HS-code, description and country sequence: 310/310 exact. Export: 5,909/5,909 exact. Zero unmatched or duplicate codes.
- Source Excel HS Code cells are numeric integers, not text strings. Original numeric values were retained; no zero-padding or code repair. Strict numeric HS8: Import 270/310; Export 5,700/5,909.
- Import has 40 non8 code rows, USD744,745,966; export has 209 non8 rows, USD15,900,173. All non8 values remain unchanged and are excluded from strict-HS8 rankings.
- Blank descriptions: Import 0; Export 29. Blank Unit Name: Import 2; Export 3. Remaining units are heterogeneous; no cross-unit aggregation.
- Both workbooks contain 12 FY2025-26 monthly USD columns and additional FY2026-27 columns. Only FY2025-26 columns were included in totals.

## 4. FY2025-26 totals and official reconciliation
| Direction | Workbook USD | Official High Commission FY25-26 USD |
|---|---:|---:|
| India imports from Tanzania | 3,602,607,468 | 3,600,000,000 |
| India exports to Tanzania | 5,420,104,517 | 5,420,000,000 |
| Combined | 9,022,711,985 | 9,020,000,000 |

The High Commission of India Dar es Salaam FY2025-26 factsheet reports exports USD5.42bn and imports USD3.60bn; the bilateral relations page reports total trade USD9.02bn. Workbook sums reconcile at rounded level. Sources: https://hcindiatz.gov.in/pdf/2.%20Tanzania%20Factsheet%20as%20on%2007%20May%202026-vc.pdf and https://hcindiatz.gov.in/india-tanzania-bilateral-relation.php.

## 5. Largest strict-HS8 imports from Tanzania
| HS8 | Product | USD |
|---|---|---:|
| 74020010 | Blister copper for electrolytic refining | 1,018,461,723 |
| 74020090 | Other unrefined copper / copper anodes | 670,271,718 |
| 26030000 | Copper ores and concentrates | 417,733,103 |
| 74031100 | Copper cathodes and sections of cathodes | 259,104,664 |
| 71081290 | Other unwrought gold | 128,102,757 |
| 71101119 | Other unwrought platinum / powder | 89,506,039 |
| 52010024 | Foreign cotton, staple length ≥30 mm | 52,093,557 |
| 27011920 | Steam coal | 44,900,479 |
| 44089090 | Other wood veneer sheets | 37,408,927 |
| 78019920 | Unrefined lead | 27,395,080 |
| 80011090 | Tin primary forms | 26,389,198 |
| 44072300 | Teak | 11,352,232 |
| 25041090 | Other natural graphite | 9,341,417 |
| 74040012 | Copper scrap | 6,874,618 |
| 71031069 | Other precious stones | 6,835,335 |

Important non8 import rows, excluded from strict-HS8 ranking: HS8013100 cashew nuts USD390.583m; HS7136000 pigeon peas USD203.731m; HS7132020 Bengal gram USD98.333m; HS8044000 avocados USD34.559m. No padding.

## 6. Largest strict-HS8 exports to Tanzania
| HS8 | Product | USD |
|---|---|---:|
| 27101944 | Automotive diesel fuel | 1,782,749,831 |
| 27101241 | Motor gasoline | 1,119,282,750 |
| 30049099 | Other retail medicines | 116,708,305 |
| 87112029 | Motorcycles, engine capacity >75cc and ≤250cc | 89,790,454 |
| 89012000 | Tankers | 86,959,165 |
| 17011490 | Other cane sugar | 84,331,287 |
| 76051100 | Non-alloy aluminium wire | 47,423,898 |
| 17019990 | Other refined sugar | 45,699,324 |
| 27101949 | High-flash high-speed diesel | 41,199,202 |
| 10063099 | Other semi/wholly milled rice | 40,822,906 |
| 28151110 | Sodium hydroxide flakes | 30,636,908 |
| 87032120 | Three-wheeled vehicles, spark ignition ≤1,000cc | 28,698,919 |
| 84295200 | Excavators with 360-degree revolving superstructure | 28,286,972 |
| 27101939 | Aviation turbine fuel | 27,661,265 |
| 38089199 | Other insecticides | 21,477,374 |
| 87019300 | Tractors, engine power >37kW to ≤75kW | 20,301,905 |

Four leading petroleum-fuel codes (27101944, 27101241, 27101949, 27101939) total USD2.971bn; the top two alone total USD2.902bn, 53.54% of export value. Workbook does not identify the petroleum exporter; do not allocate this value to IOC, BPCL, HPCL, Reliance or another company without transaction evidence.

## 7. Listed Indian issuer / product-country channels
### TVS Motor Company Limited (NSE TVSMOTOR; BSE 532343)
- Official TVS Tanzania site identifies Car & General Trading Ltd as TVS Tanzania distributor and lists motorcycles in the 99.7cc–177.4cc range and three-wheelers around 199–225.8cc. Sources: https://www.tvsmotor.com/en/tz/dealer-locator and https://www.tvsmotor.com/en/tz.
- Workbook HS87112029 motorcycle exports = USD89.790m; HS87032120 three-wheeler exports = USD28.699m. These categories match TVS product/channel presence, but no exporter/invoice/consignee IDs allocate the values to TVS.

### Bajaj Auto Limited (NSE BAJAJ-AUTO; BSE 532977)
- Official Bajaj Tanzania contact page lists MeTL Industries Ltd as distributor. Source: https://www.bajajauto.com/en-tz/contact-us.
- High Commission factsheet states Bajaj three-wheelers are widely used in Tanzania. The workbook three-wheeler and motorcycle categories are a country/product channel lead, not a shipment allocation.

### Mahindra & Mahindra Limited (NSE M&M) and Escorts tractor channel
- High Commission factsheet identifies Mahindra tractors and Escorts tractors/farm equipment in Tanzania. Mahindra's official Tanzania contact page lists GF Automobile Ltd. as local contact. Sources: https://www.mahindra.co.tz/contact-us and https://hcindiatz.gov.in/pdf/2.%20Tanzania%20Factsheet%20as%20on%2007%20May%202026-vc.pdf.
- Workbook HS8701 tractor lines total USD27.328m. This is a product-category/country channel match only; no shipment exporter allocation.

### Copper and petroleum import/export exposure
- Tanzania-to-India copper (blister copper, unrefined copper, ore, cathodes) dominates the import basket. The workbook has no importer identity; do not allocate to Hindalco, Vedanta, Hindustan Copper or other listed firms.
- Petroleum products dominate exports, but exporter identity is absent. Do not allocate to IOC, BPCL, HPCL, Reliance or another listed issuer without shipment evidence.

## 8. Provenance / acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four files found | PASS | Four generic-named files verified Country Name TANZANIA REP |
| Import pair | PASS | 310/310 exact numeric-key sequence |
| Export pair | PASS | 5,909/5,909 exact numeric-key sequence |
| Import strict HS8 | PARTIAL | 270/310; 40 non8 |
| Export strict HS8 | PARTIAL | 5,700/5,909; 209 non8 |
| Blank descriptions | PARTIAL | Export 29 |
| Blank quantity units | PARTIAL | Import 2; Export 3 |
| FY25-26 coverage | PASS | 12 monthly USD columns for both directions |
| Aggregate total cross-check | PASS | High Commission USD3.60bn import / USD5.42bn export |
| Source receipt/filter/query parameters | UNKNOWN | Not supplied |
| Extraction timestamp | UNKNOWN | Not independently verified |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| TVS/Bajaj/M&M product-country channels | VERIFIED | Official distributor / High Commission evidence |
| Exact issuer shipment allocation | NOT_ESTABLISHED | No exporter/importer/invoice/consignee IDs |
| Country FULL_PASS / GCR rank / stock signal | NOT_AUTHORIZED | Non8 rows, blank descriptions/units, source provenance and issuer allocation remain open |

## 9. Next action
- Keep TZA at FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN; do not promote FULL_PASS.
- Obtain source filter receipt, extraction timestamp and effective HS mapping vintage; resolve non8 codes only from official source corrections.
- Seek exporter/consignee/invoice evidence before assigning petroleum, motorcycle, three-wheeler, tractor or copper values to a named listed company.
- Continue next fixed-63 NOT_INVENTORIED member, Ukraine (UKR), after fresh preflight. Two value-only Ukraine files have now been uploaded; quantity companions are not yet verified.

## 10. Constraints
₹0 spend; free official sources only; no external contact; no production integration or workflow dispatch. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
