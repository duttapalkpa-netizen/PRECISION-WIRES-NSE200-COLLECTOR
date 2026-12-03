# GCR Continuation 415 — Tanzania (TZA) four-file HS8 trade and listed issuer product-channel gate
Date: 2026-12-03 (Asia/Kolkata)
Target period: FY2025-26 (April 2025–March 2026); FY2026-27 columns separated.
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight and duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 HS8 inventory before selection.
- TZA Tanzania was next NOT_INVENTORIED in the merchandise HS8 overlay. Earlier TZA C266 is a separate Bank of Tanzania Q2-2026 portfolio-BOP net-only task; it remains PARTIAL / NOT PASS, and no BOP/IMF route was repeated.
- Four exact country-labelled Library files were found. All data rows carry Country Name = TANZANIA REP. This is the partner-country alias used in these workbooks; it is retained as source data.
- No CORE-672, Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0, weights, gates or workflows changed.

## 2. Library files and raw-byte integrity
| Direction / layer | File | Product rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | TANZANIA_REP_IMPORT_VALUE_INR_USD.xlsx | 310 | 64,218 | 3e74a68bbe3b452c997291246c1a568263bc25cc3b2d484aee7c5001124d1448 |
| Import quantity | TANZANIA_REP_IMPORT_QUANTITY.xlsx | 310 | 41,271 | 2239ec28a98cbe2aafb5679e8690eb66c45155a73760bcdca03e12ae255c41e8 |
| Export value | TANZANIA_REP_EXPORT_VALUE_INR_USD.xlsx | 5,909 | 1,226,707 | 62fa824ec44fea7120d506110a7407c97b1343d5e6dbc60f6e6d5e9f5b18bc4e |
| Export quantity | TANZANIA_REP_EXPORT_QUANTITY.xlsx | 5,909 | 687,083 | 1f4a7204f10806968bd3386388f249c6e420a97b98337dbe5da548c3b9a4fcb2 |

## 3. Exact pairing, HS8 and row-quality QA
- Import value/quantity exact ordered HS-string join: 310/310; zero unmatched either direction; zero duplicate HS codes; zero shared-code description mismatches; zero country-label mismatches. Strict numeric HS8 270/310; 40 non8 strings retained unchanged. No blank descriptions. Quantity unit exceptions: one whitespace-only blank and one null/blank; source unit variants include KGS, NOS, CTM, CBM, MTR, LTR, TON and lowercase kg.
- Export value/quantity exact ordered HS-string join: 5,909/5,909; zero unmatched either direction; zero duplicate HS codes; zero shared-code description mismatches; zero country-label mismatches. Strict numeric HS8 5,700/5,909; 209 non8 strings retained unchanged. 29 blank HS descriptions in both paired files. Quantity unit exceptions: two whitespace-only blanks and one null/blank; source units include KGS, NOS, SQM, PRS, LTR, MTR, TON, CBM, KG, THD, MTS, CTM and lowercase kg.
- No HS padding, fuzzy matching, parent-code substitution, description inference, unit conversion or aggregation across unlike units.

## 4. Period coverage and aggregate values
- Both value workbooks contain all 12 FY2025-26 monthly USD/INR columns (April 2025–March 2026) and six FY2026-27 monthly columns. FY2026-27 values are excluded from FY2025-26 sums.
- FY2025-26 India imports from Tanzania workbook sum: USD3,602,607,468 (USD3.602607bn). Strict-HS8 subtotal USD2,857,861,502; non8 subtotal USD744,745,966 (40 rows).
- FY2025-26 India exports to Tanzania workbook sum: USD5,420,104,517 (USD5.420105bn). Strict-HS8 subtotal USD5,404,204,344; non8 subtotal USD15,900,173 (209 rows).
- Combined workbook sum: USD9,022,711,985. High Commission of India, Dar es Salaam reports bilateral trade of USD9.02bn for FY2025-26. The workbook combined total is USD2.712m (0.03%) above the rounded official figure; aggregate reconciliation PASS at rounded bilateral-total level only. This does not independently validate every HS8 row, source filter, or vintage. Source: https://hcindiatz.gov.in/india-tanzania-bilateral-relation.php.
- A TradeStat-derived secondary breakdown reports Indian exports USD5.42bn and imports USD3.60bn for FY2025-26, closely matching the workbook directional sums; it is a secondary corroboration, not a replacement for the official source receipt. Source: https://www.importsandexports.in/markets/tanzania.
- Source filter/query receipt, extraction timestamp and effective HS mapping vintage are not included in the workbooks; provenance/vintage remain UNKNOWN.

## 5. Major strict-HS8 import products — India imports from Tanzania
| HS8 | Product | USD |
|---|---|---:|
| 74020010 | Blister copper for electrolytic refining | 1,018,461,723 |
| 74020090 | Other unrefined copper / copper anodes | 670,271,718 |
| 26030000 | Copper ores and concentrates | 417,733,103 |
| 74031100 | Refined copper cathodes and sections | 259,104,664 |
| 71081290 | Other unwrought gold | 128,102,757 |
| 71101119 | Other unwrought platinum / powder | 89,506,039 |
| 52010024 | Foreign cotton staple length 30mm and above | 52,093,557 |
| 27011920 | Steam coal | 44,900,479 |
| 44089090 | Other wood sheets | 37,408,927 |
| 78019920 | Unrefined lead | 27,395,080 |
| 80011090 | Tin primary forms | 26,389,198 |
| 44072300 | Teak | 11,352,232 |
| 25041090 | Other natural graphite | 9,341,417 |
| 74040012 | Copper scrap | 6,874,618 |
| 71031069 | Other precious stones | 6,835,335 |

The top four copper chain lines (blister copper, unrefined copper/anodes, copper ore and refined cathodes) total USD2.365571bn, about 65.66% of total workbook imports. This is a major supply-chain concentration signal, but does not identify the Indian importer or downstream listed issuer.

### Material non8 import exceptions (excluded from strict-HS8 ranking)
| Source HS string | Description | USD |
|---|---|---:|
| 8013100 | Cashew nuts, fresh/dried in shell | 390,582,849 |
| 7136000 | Pigeon peas | 203,731,384 |
| 7132020 | Bengal gram / desi chana | 98,333,268 |
| 8044000 | Avocados, fresh or dried | 34,559,085 |

These four source strings are seven digits and remain unchanged. Their value is included only in the non8 exception total, not strict-HS8 ranking.

## 6. Major strict-HS8 export products — India exports to Tanzania
| HS8 | Product | USD |
|---|---|---:|
| 27101944 | Automotive diesel fuel, non-biodiesel | 1,782,749,831 |
| 27101241 | Motor gasoline | 1,119,282,750 |
| 30049099 | Other retail medicines | 116,708,305 |
| 87112029 | Motorcycles, engine capacity >75cc and ≤250cc | 89,790,454 |
| 89012000 | Tankers | 86,959,165 |
| 17011490 | Other cane sugar | 84,331,287 |
| 76051100 | Unalloyed aluminium wire, max cross-section >7mm | 47,423,898 |
| 17019990 | Other refined sugar | 45,699,324 |
| 27101949 | High-flash/high-speed diesel fuel | 41,199,202 |
| 10063099 | Other semi/wholly milled rice | 40,822,906 |
| 28151110 | Sodium hydroxide flakes | 30,636,908 |
| 87032120 | Three-wheeled vehicles, spark-ignition, ≤1,000cc | 28,698,919 |
| 84295200 | Excavators with 360-degree revolving superstructure | 28,286,972 |
| 27101939 | Aviation turbine fuel, kerosene type | 27,661,265 |
| 38089199 | Other insecticides | 21,477,374 |
| 87019300 | Tractors, engine power >37kW and ≤75kW | 20,301,905 |

- Diesel/gasoline/aviation fuel lines in the workbook's relevant HS27 set total USD3.019948bn, about 55.72% of exports. This matches the High Commission's qualitative statement that petroleum products are India's leading export category.
- Motorcycle HS87112029 plus three-wheeler HS87032120 total USD118.489m. Tractor HS87019300 is USD20.302m.
- The largest non8 export line is HS string 3032300 frozen tilapia USD7.526m. All 209 non8 source strings remain unmodified; no padding.

## 7. Listed Indian issuer / product-country relationship gate
The High Commission's official bilateral page identifies the following Indian business/product channels in Tanzania:
- **TVS Motor and Bajaj Auto:** motorcycles and three-wheelers are widely used in Tanzania. The workbook contains HS87112029 motorcycles USD89.790m and HS87032120 three-wheelers USD28.699m. This verifies a listed-company/product-country channel, but the trade files have no exporter/brand/importer/consignee identifiers; exact HS8 shipment allocation between TVS, Bajaj and other exporters is NOT_ESTABLISHED.
- **Mahindra & Mahindra and Escorts:** the High Commission identifies Mahindra tractors and says Escorts and Sonalika tractors/farm equipment are present. Workbook HS87019300 tractors total USD20.302m. This is country/product relevance, not proof that the full HS87019300 value was supplied by M&M or Escorts.
- **Hester Biosciences:** the High Commission names Hester as an Indian animal-vaccine company in Tanzania. This is a product-country sector lead; no HS8 transaction allocation to Hester is present.
- **Tata, Ashok Leyland and Eicher:** the High Commission notes their commercial vehicles in Tanzania; workbook has several vehicle/bus/truck HS8 lines, but no manufacturer or exporter identifiers.
- Petroleum products account for the largest export concentration, but no named listed refiner/exporter is attributed by the reviewed source or workbook.
- For imports, copper, ores, gold, cashew, pulses and cotton are major input channels. No named listed Indian importer is identified by these four workbooks; do not assign the copper/gold values to Hindalco, Hindustan Copper, Vedanta or any other issuer without importer/shipment evidence.
- Overall: country/product-channel relevance is VERIFIED for named listed companies where the official High Commission names them, but exact issuer-to-HS8 shipment attribution remains NOT_ESTABLISHED. No company revenue, order book, margin, stock signal or GCR rank is inferred.

Official company/product context source: https://hcindiatz.gov.in/india-tanzania-bilateral-relation.php.

## 8. Acceptance matrix
| Gate | Result | Basis |
|---|---|---|
| Four Library files found | PASS | All four country-labelled TANZANIA REP |
| Import value/quantity pairing | PASS | 310/310 exact HS strings |
| Export value/quantity pairing | PASS | 5,909/5,909 exact HS strings |
| Import strict numeric HS8 | PARTIAL | 270/310; 40 non8 |
| Export strict numeric HS8 | PARTIAL | 5,700/5,909; 209 non8 |
| Blank descriptions | PARTIAL | Export 29 rows blank in both paired files |
| Blank quantity units | PARTIAL | Import 2; Export 3 (including whitespace-only/null) |
| FY2025-26 monthly coverage | PASS | 12 months present; FY26-27 columns separated |
| Aggregate bilateral reconciliation | PASS at rounded total | USD9.022712bn workbook vs official USD9.02bn |
| Source filter/query receipt | UNKNOWN | Not in workbooks/context |
| Extraction timestamp | UNKNOWN | Not in workbooks/context |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| Listed company country/product channels | VERIFIED | HCI names TVS, Bajaj, M&M, Escorts, Hester and vehicle makers |
| Exact issuer-to-HS8 shipment allocation | NOT_ESTABLISHED | No exporter/importer/consignee identifiers |
| Country FULL_PASS / GCR composite | NOT_AUTHORIZED | HS8 exceptions, blanks, provenance and shipment attribution remain open |

## 9. Next actions
1. Obtain official DGCIS/TIA source receipt, country filter/query parameters, extraction timestamp and effective HS mapping vintage.
2. Resolve 40 import and 209 export non8 strings only against official corrections; preserve original strings until then.
3. Resolve 29 blank export descriptions and 2 import / 3 export blank quantity units from source evidence.
4. Seek named importer/exporter, consignee, invoice or company disclosure to test copper importer exposure and petroleum/motorcycle/tractor/animal-vaccine shipment allocation to listed issuers.
5. Continue with the next fixed-63 NOT_INVENTORIED country after fresh preflight; do not repeat TZA C266 BOP net-only route.

## 10. Integrity and constraints
- Raw SHA-256 values computed from exact Library workbook bytes. No data rows modified.
- FY2026-27 monthly columns excluded from FY2025-26 totals.
- No HS padding, fuzzy joins, parent-code substitution, unit conversion or heterogeneous-unit aggregation.
- ₹0 spend; free official sources only; no external contact; no workflow dispatch or production integration.
- Fixed 63-country denominator unchanged. UNKNOWN is neither PASS nor FAIL. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
