# GCR Continuation 408 — Panama Republic (PAN) four-file FY2025-26 HS8 trade and issuer gate
Date: 2026-12-03 (Asia/Kolkata)
Period: FY2025-26
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight / duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest after C407 Pakistan IR.
- C404–C407 accepted work was reused; no repeat.
- Panama (PAN) was next NOT_INVENTORIED. The four files were stored under generic root filenames rather than a Panama folder; each workbook's Country Name column was inspected and all rows read PANAMA REPUBLIC before accepting the files.

## 2. Four files and raw-byte integrity
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import Value | IMPORT_VALUE_2025-26.xlsx | 154 | 15,551 | cd58788ce17c98ceccfb6a97af9390e2da22e6a1b1f0c4a4ff26192137f2869c |
| Import Quantity | IMPORT_QUANTITY_2025-26.xlsx | 154 | 14,892 | b6f7fc094a433e8d2cc903d2f0dbb4df8cd448875635d858a0ac5221baaa47ed |
| Export Value | EXPORT_VALUE_2025-26.xlsx | 1,900 | 107,014 | c967c7337aff909c70e70dcb1bf505f4b91400b86023e9395f902fd85e433bc9 |
| Export Quantity | EXPORT_QUANTITY_2025-26.xlsx | 1,900 | 98,747 | b5539d94c6917b5b3a8eb48ba06517b8e835db6033f22ff91d0f30ce78e33ea5 |

## 3. Exact pairing and HS8 QA
- Import Value/Quantity ordered HS-code, description and country sequences match 154/154; zero unmatched, duplicate codes, blank descriptions or country mismatches.
- Export Value/Quantity ordered sequences match 1,900/1,900; zero unmatched, duplicates, blank descriptions or country mismatches.
- Strict numeric HS8: Import 154/154 PASS; Export 1,825/1,900 PARTIAL. Seventy-five non8 source strings remain unchanged and are excluded from strict HS8 ranking; their value totals USD2,161,708.
- Quantity units: Import 1 blank; Export 2 blank. Remaining units are heterogeneous; no cross-unit aggregation.

## 4. FY2025-26 annual trade values
| Direction | Total USD | Strict-HS8 subtotal | Non8 subtotal |
|---|---:|---:|---:|
| India imports from Panama | 242,400,410 | 242,400,410 | 0 |
| India exports to Panama | 310,893,729 | 308,732,021 | 2,161,708 |
| Combined | 553,294,139 | — | — |

The workbook totals reconcile at rounded level to a Department of Commerce FY2025-26 trade summary reproduced by India Briefing: exports USD310.89m, imports USD242.40m. Source: https://www.india-briefing.com/news/india-mercosur-electronic-certificates-of-origin-pta-expansion-46967.html/.

## 5. Largest strict-HS8 products — India imports from Panama
| HS8 | Product | USD |
|---|---|---:|
| 26030000 | Copper ores and concentrates | 90,567,810 |
| 27090010 | Crude petroleum | 69,211,237 |
| 44034200 | Teak | 32,031,487 |
| 72044900 | Other waste and scrap | 21,857,173 |
| 76020010 | Aluminium scrap | 12,411,553 |
| 78020010 | Lead scrap | 4,971,301 |
| 85491100 | Waste/spent lead-acid accumulators | 3,950,687 |
| 74040012 | Copper scrap | 937,452 |

The top five import lines total USD226.079m, 93.27% of import value. Copper ores, crude oil, teak and scrap metals are the principal supply-chain categories. Panama's Colon Free Zone is an important re-export hub, so country-of-consignment and final origin/end-use should not be conflated. MEA brief source: https://www.mea.gov.in/Portal/ForeignRelation/Website_Panama_Bilateral_Brief_Oct2023.pdf.

## 6. Largest strict-HS8 products — India exports to Panama
| HS8 | Product | USD |
|---|---|---:|
| 87032291 | Passenger cars, 1,000–1,500cc spark ignition | 61,421,442 |
| 61091000 | Cotton T-shirts | 17,123,953 |
| 30049099 | Other retail medicines | 10,046,056 |
| 87032191 | Passenger cars, ≤1,000cc spark ignition | 8,833,343 |
| 87032391 | Passenger cars, 1,500–3,000cc spark ignition | 6,567,592 |
| 63049250 | Cotton terry towels | 6,141,826 |
| 55151130 | Polyester/viscose dyed fabric | 5,771,405 |
| 19053100 | Sweet biscuits | 4,998,553 |
| 61044200 | Cotton dresses | 4,952,458 |
| 61099090 | T-shirts of other fibres | 4,908,318 |
| 24022090 | Other cigarettes containing tobacco | 4,552,578 |
| 87112029 | Motorcycles 75–250cc | 4,358,512 |

The top five export lines account for 33.45% of export value; the export basket is more diversified than imports.

## 7. Listed Indian issuer / product linkage
- The reviewed four workbooks do not identify exporters, importers, invoices or shipment counterparties. Therefore no exact HS8 line can be assigned to a named listed issuer.
- Mahindra & Mahindra's official global-presence page lists Panama under Farm Equipment / Technology Services with Sales presence. This is country-level channel evidence only. The Panama workbook records three tractor HS8 lines totalling approximately USD498,135, not a demonstrated Mahindra shipment. Source: https://www.mahindra.com/our-businesses/global-presence.
- Passenger cars are the largest export category, but no reviewed official source allocates HS87032291/87032191/87032391 workbook values to Maruti Suzuki, Tata Motors or another listed Indian automaker. No issuer attribution is made.
- Copper ore and crude oil imports could be relevant to Indian metals/energy value chains, but no listed Indian importer is named in the workbook. No Hindalco, Vedanta, Hindustan Copper, IOC, BPCL or other issuer assignment is made.

## 8. Provenance / acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four files found | PASS | All four generic-named files contain Country Name PANAMA REPUBLIC |
| Import pair | PASS | 154/154 exact sequence |
| Export pair | PASS | 1,900/1,900 exact sequence |
| Import strict HS8 | PASS | 154/154 |
| Export strict HS8 | PARTIAL | 1,825/1,900; 75 non8 |
| Blank descriptions / country labels | PASS | Zero |
| Blank quantity units | PARTIAL | 1 import / 2 export |
| Aggregate total check | PASS | Rounded DoC FY25-26 figures align |
| Source receipt/filter/query parameters | UNKNOWN | Not supplied |
| Extraction timestamp | UNKNOWN | Not present in files |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| Country-of-origin / re-export reconciliation | UNKNOWN | Colon Free Zone may re-export goods; shipment origin not identified |
| Listed issuer exact HS8 shipment link | NOT_ESTABLISHED | No exporter/consignee/invoice identifiers |
| Country FULL_PASS / GCR ranking / stock signal | NOT_AUTHORIZED | Strict-HS8 exceptions, unit blanks, provenance and origin/issuer gates remain open |

## 9. Next action
- Keep PAN at FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN; do not promote FULL_PASS.
- Obtain official source filter receipt, extraction timestamp, HS mapping vintage and shipment-level origin/consignee evidence.
- Continue next fixed-63 NOT_INVENTORIED member, Paraguay (PRY), after fresh preflight.

## 10. Constraints
₹0 spend; free official sources only; no external contact; no production integration or workflow dispatch. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
