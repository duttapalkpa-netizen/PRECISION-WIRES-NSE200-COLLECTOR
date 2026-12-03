# Research Verification 76 — Part 5 / GCR Continuation 415: Tanzania (TZA) four-file HS8 trade and listed issuer channel gate
Date: 2026-12-03 (Asia/Kolkata)
Fixed cohort: 63 countries; denominator unchanged.
Period selected: FY2025-26 only. The workbooks also carry some FY2026-27 columns; these were excluded from all FY25-26 sums.

## 1. Mandatory preflight and duplicate prevention
- Reopened the current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 trade inventory.
- TZA was the next NOT_INVENTORIED member in the current trade inventory. Four Tanzania-labelled Library workbooks were located and audited.
- Prior TZA BOP work C266 / earlier national portfolio net-only boundary was reused only to prevent duplicate BOP work. That separate BOP gate remains PARTIAL / NOT PASS; no repeat of the Bank of Tanzania Q2 portfolio net-only extraction, no IMF re-query or cohort rebuild.
- No production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0, workflow or scoring logic changed.

## 2. Four Library files and raw-byte integrity
All data rows in all four files have Country Name = TANZANIA REP.
| Direction / layer | Library file | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | TANZANIA_REP_IMPORT_VALUE_INR_USD.xlsx | 310 | 64,218 | 3e74a68bbe3b452c997291246c1a568263bc25cc3b2d484aee7c5001124d1448 |
| Import quantity | TANZANIA_REP_IMPORT_QUANTITY.xlsx | 310 | 41,271 | 2239ec28a98cbe2aafb5679e8690eb66c45155a73760bcdca03e12ae255c41e8 |
| Export value | TANZANIA_REP_EXPORT_VALUE_INR_USD.xlsx | 5,909 | 1,226,707 | 62fa824ec44fea7120d506110a7407c97b1343d5e6dbc60f6e6d5e9f5b18bc4e |
| Export quantity | TANZANIA_REP_EXPORT_QUANTITY.xlsx | 5,909 | 687,083 | 1f4a7204f10806968bd3386388f249c6e420a97b98337dbe5da548c3b9a4fcb2 |

## 3. Exact pairing, HS8 and row-quality QA
- Import Value/Quantity: exact ordered HS-string, description and country sequence 310/310; zero unmatched, duplicate HS codes, description mismatches or country-label mismatches. Strict numeric HS8 = 270/310; 40 source strings are seven-digit non8 exceptions and remain unchanged. Import descriptions have no blanks. Quantity units have two blanks: HS99930010 SAMPLES and HS99930020 RETURNED GOODS.
- Export Value/Quantity: exact ordered HS-string, description and country sequence 5,909/5,909; zero unmatched, duplicate HS codes, description mismatches or country-label mismatches. Strict numeric HS8 = 5,700/5,909; 209 source strings are non8 exceptions and remain unchanged. Export descriptions have 29 blank rows in both value and quantity files. Quantity units have three blanks: HS68021000 (ceramic tile pieces), HS99930010 SAMPLES and HS99930090 SPECIAL TRANSACTIONS N.E.S.
- Import quantity units: KGS 229, NOS 62, CTM 8, CBM 5, MTR 1, LTR 1, lowercase kg 1, TON 1, plus two blank.
- Export quantity units: KGS 3,814, NOS 1,726, SQM 201, PRS 53, LTR 37, MTR 26, TON 24, CBM 14, KG 4, THD 3, MTS 2, CTM 1, lowercase kg 1, plus three blank. Do not combine heterogeneous units or normalize case.
- Pairing gate PASS in both directions. Strict-HS8 gate PARTIAL in both directions. No code padding, fuzzy join, parent-code substitution, unit conversion or imputation.

## 4. FY2025-26 values and official reconciliation
The value files contain 12 FY2025-26 monthly USD columns (April 2025 through March 2026) and some FY2026-27 columns. Only the 12 FY2025-26 columns were summed.
| Direction | FY25-26 workbook USD | Official HCI / DoC rounded USD | Difference vs rounded |
|---|---:|---:|---:|
| India imports from Tanzania | 3,602,607,468 | 3,600,000,000 | +2,607,468 |
| India exports to Tanzania | 5,420,104,517 | 5,420,000,000 | +104,517 |
| Combined | 9,022,711,985 | 9,020,000,000 | +2,711,985 |

The aggregate totals reconcile closely to the High Commission of India, Dar es Salaam / Department of Commerce FY2025-26 figures: India exports USD5.42bn, imports USD3.60bn, bilateral trade USD9.02bn. This is a strong aggregate cross-check, not a substitute for the absent query/filter receipt, extraction timestamp or HS mapping vintage. Official source: https://hcindiatz.gov.in/india-tanzania-bilateral-relation.php and the High Commission factsheet https://hcindiatz.gov.in/pdf/2.%20Tanzania%20Factsheet%20as%20on%2007%20May%202026-vc.pdf.

## 5. Largest strict-HS8 and non8 imports from Tanzania
Total import workbook value = USD3,602.607m; strict-HS8 rows = USD2,857.862m; non8 rows = USD744.746m.
| HS source string | Product | USD million | HS8 gate |
|---|---|---:|---|
| 74020010 | Blister copper for electrolytic refining | 1,018.462 | PASS |
| 74020090 | Other unrefined copper / copper anodes | 670.272 | PASS |
| 26030000 | Copper ores and concentrates | 417.733 | PASS |
| 8013100 | Cashew nuts in shell | 390.583 | NON8 |
| 74031100 | Copper cathodes | 259.105 | PASS |
| 7136000 | Pigeon peas | 203.731 | NON8 |
| 71081290 | Other unwrought gold | 128.103 | PASS |
| 7132020 | Bengal gram / desi chana | 98.333 | NON8 |
| 71101119 | Unwrought platinum | 89.506 | PASS |
| 52010024 | Foreign cotton, staple length 30mm and above | 52.094 | PASS |

Four copper-related HS8 rows (74020010, 74020090, 26030000 and 74031100) total USD2,365.571m, about 65.66% of the import workbook. This indicates strong copper-feedstock/refined-copper and smelting value-chain relevance. It does not identify the Indian importer, smelter, bill of entry or listed-company customer.
The largest non8 import rows are 8013100 cashew USD390.583m, 7136000 pigeon peas USD203.731m and 7132020 Bengal gram USD98.333m. Their exact source strings are retained unchanged; no padded HS8 mapping.

## 6. Largest exports to Tanzania
Total export workbook value = USD5,420.105m; strict-HS8 rows = USD5,404.204m; non8 rows = USD15.900m.
| HS8 | Product | USD million |
|---|---|---:|
| 27101944 | Automotive diesel fuel conforming to IS 1460 | 1,782.750 |
| 27101241 | Motor gasoline conforming to IS 2796 | 1,119.283 |
| 30049099 | Other retail medicines | 116.708 |
| 87112029 | Motorcycles, engine capacity >75cc and ≤250cc | 89.790 |
| 89012000 | Tankers | 86.959 |
| 17011490 | Other cane sugar | 84.331 |
| 76051100 | Non-alloy aluminium wire, max cross-section >7mm | 47.424 |
| 17019990 | Other refined sugar | 45.699 |
| 27101949 | High-flash high-speed diesel | 41.199 |
| 10063099 | Other semi/wholly milled rice | 40.823 |

The two largest fuel lines (27101944 + 27101241) total USD2,902.033m, about 53.54% of all exports. Five fuel lines (27101944, 27101241, 27101949, 27101939 and 27101920) total USD2,986.609m, about 55.10%. This is a major India-to-Tanzania petroleum-product flow; the four workbooks do not name the exporter or identify an OMC/refiner.
The three largest non8 export codes by value include 3032300 frozen tilapia USD7.526m, 2062900 frozen bovine offal USD1.165m and 2023000 frozen boneless bovine meat USD0.928m. No padding or product-code substitution.

## 7. Listed Indian issuer / product-country channel gate
The High Commission of India identifies major Indian companies in Tanzania and reports tractors, commercial vehicles, motorcycles and three-wheelers in use. Company websites provide stronger product-country evidence:
- **TVS Motor Company Ltd (NSE: TVSMOTOR):** official Tanzania page lists 99.7–177.4cc motorcycles and 199–225.8cc three-wheelers, and names Car and General Trading Ltd as local distributor. This product band is consistent with HS87112029 (motorcycles >75cc and ≤250cc) and the three-wheeler product category. Sources: https://www.tvsmotor.com/en/tz and https://www.tvsmotor.com/en/tz/contact-us.
- **Bajaj Auto Ltd (NSE: BAJAJ-AUTO):** official Tanzania pages list Boxer 99–145cc motorcycles and RE 4S 199cc three-wheelers, and name MeTL as distributor. This product band is also consistent with HS87112029 and the three-wheeler category. Sources: https://www.bajajauto.com/en-tz/bikes, https://www.bajajauto.com/en-tz/three-wheelers and https://www.bajajauto.com/en-tz/contact-us.
- **Mahindra & Mahindra Ltd (NSE: M&M)** and **Escorts Kubota Ltd (NSE: ESCORTS):** HCI names Mahindra and Escorts tractors/farm equipment as present in Tanzania. This is country/product presence context for the tractor export family, not an allocation to HS87019300 or a named shipment.
- **Tata, Ashok Leyland and Eicher commercial vehicles:** HCI describes these as present in Tanzania. These are country-level vehicle channels; the workbook lines cannot be allocated among exporters.
- HCI also names Hester Biosciences and other Indian businesses. No exact exporter/consignee evidence links them to HS30049099 or any other line.
- **No listed Indian company is assigned the USD1.783bn diesel, USD1.119bn gasoline, USD1.018bn blister copper, USD670m other unrefined copper or USD418m copper ore lines.** The trade files contain no exporter, importer, consignee, bill-of-entry, invoice or shipment ID. TVS/Bajaj product-country channels do not prove that either company supplied the whole national motorcycle/three-wheeler HS8 line.
- No issuer revenue, order book, margin, investment decision or stock signal is inferred.

## 8. Provenance and acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four Library files found | PASS | All four country-labelled TANZANIA REP |
| Import value/quantity pair | PASS | 310/310 exact ordered keys |
| Export value/quantity pair | PASS | 5,909/5,909 exact ordered keys |
| Import strict HS8 | PARTIAL | 270/310; 40 non8 |
| Export strict HS8 | PARTIAL | 5,700/5,909; 209 non8 |
| Blank descriptions | PARTIAL | 29 export rows |
| Blank quantity units | PARTIAL | 2 import; 3 export |
| FY25-26 aggregate reconciliation | PASS | Workbook USD9.022712bn vs HCI rounded USD9.02bn |
| Source filter/query receipt | UNKNOWN | Not present in Library files |
| Extraction timestamp | UNKNOWN | Not independently verified |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| Listed issuer/product-country channel | VERIFIED for TVS/Bajaj; country presence for tractor/commercial-vehicle issuers | Official company/HCI evidence, no shipment allocation |
| Exact exporter/importer HS8 attribution | NOT_ESTABLISHED | No transaction-level counterparty fields |
| Country FULL_PASS / GCR rank / stock signal | NOT_AUTHORIZED | HS8 exceptions, blanks, provenance and shipment attribution open |

## 9. Next actions
1. Preserve all non8 strings and blank descriptions/units as explicit exceptions; obtain official DGCIS/TIA source filter receipt, extract timestamp and HS mapping vintage.
2. Seek transaction-level importer/exporter or executed contract evidence before assigning copper, petroleum, motorcycle, tractor or vehicle lines to any listed issuer.
3. Keep the prior TZA BOP net-only gate separate; do not infer missing portfolio asset/liability legs from trade data.
4. Continue with the next NOT_INVENTORIED fixed-63 member after fresh GitHub and Library preflight.

## 10. Integrity and constraints
- SHA-256 values above are for exact raw Library workbook bytes. No rows were edited.
- FY26-27 monthly columns were excluded from FY25-26 totals. No heterogeneous quantity aggregation, code padding, fuzzy matching or value imputation.
- ₹0 spend; no paid API; no external contact; no production integration or workflow dispatch.
- Fixed 63-country denominator retained. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 and Engines A–E unchanged.
