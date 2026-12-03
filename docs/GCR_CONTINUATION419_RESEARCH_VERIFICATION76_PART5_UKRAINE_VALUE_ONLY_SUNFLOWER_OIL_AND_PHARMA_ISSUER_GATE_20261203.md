# GCR Continuation 419 — Ukraine (UKR) value-only HS8 trade and listed-issuer product gate
Date: 2026-12-03 (Asia/Kolkata)
Fixed cohort: 63 countries; denominator unchanged.
Period: FY2025-26 (12 monthly USD columns; any FY2026-27 columns kept separate).

## 1. Preflight and duplicate control
- Reopened current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 manifest. C415 Tanzania four-file audit was reused; no quantity-only C417 note retained.
- UKR was the next NOT_INVENTORIED country. Two country-labelled value workbooks were found. Exact-title/semantic searches did not surface Ukraine import or export quantity workbooks. Therefore this is a value-only partial audit, not a four-file paired audit.

## 2. Library value files and raw integrity
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | UKRAINE_IMPORT_VALUE.xlsx | 364 | 68,812 | a7a77e20cf187a82881a11aa42d32df6374c474a4125b28e60b281db4eb3e4eb |
| Export value | UKRAINE_EXPORT_VALUE.xlsx | 1,474 | 261,880 | a15e0bcec944203ab57de2ffd66967c20fcf57d32cefebc49095e72640e9339a |

All rows in both files have Country Name = UKRAINE. Each file has 12 FY2025-26 monthly USD columns. No value/quantity pair is possible because matching quantity workbooks were not found.

## 3. Value-only row quality
| Check | Import value | Export value |
|---|---:|---:|
| Rows | 364 | 1,474 |
| Unique HS source values | 364 | 1,474 |
| Duplicate codes | 0 | 0 |
| Strict numeric 8-digit codes | 354/364 | 1,393/1,474 |
| Non-eight-digit codes retained unchanged | 10 | 81 |
| Blank descriptions | 2 | 10 |
| Country-label mismatches | 0 | 0 |

No source code was padded or fuzzy matched. Non-eight-digit strings remain exceptions. No quantities or units were inferred.

## 4. FY2025-26 values and official aggregate cross-check
- Import value workbook sum: USD850,674,273.
- Export value workbook sum: USD220,136,109.
- Combined workbook sum: USD1,070,810,382.
- Embassy of India Kyiv / Department of Commerce reports FY2025-26 imports from Ukraine USD851.03m, exports USD220.14m and total trade USD1,071.17m. Export workbook is within USD3,891 of the rounded official figure; import workbook is USD0.356m lower. This is a close aggregate cross-check, not source-vintage proof.
- Source filter/query receipt, extraction timestamp and effective HS mapping vintage are not present in the two workbooks/context; all remain UNKNOWN.

## 5. Leading product values
### India imports from Ukraine
| HS8 | Description | USD |
|---|---|---:|
| 15121110 | Crude sunflower-seed oil | 780,093,729 |
| 84553000 | Rolls for rolling mills | 7,701,830 |
| 15071000 | Crude soya-bean oil | 6,732,422 |
| 10019910 | Wheat | 5,631,383 |
| 10049000 | Other oats | 5,247,643 |
| 84559000 | Other parts of metal rolling mills | 3,696,204 |
| 29232010 | Lecithins | 3,361,956 |
| 84622900 | Other metal-forming machinery | 3,111,849 |
| 89080000 | Vessels and floating structures for breaking up | 2,842,333 |
| 86071910 | Axles/wheels etc. for railway wagons and carriages | 2,592,818 |

HS15121110 alone is about 91.7% of the import value workbook. This is the dominant country-product exposure signal.

### India exports to Ukraine
| HS8 | Description | USD |
|---|---|---:|
| 30049099 | Other retail medicines | 20,321,566 |
| 72071920 | Mild-steel billets | 13,025,490 |
| 21069099 | Other food preparations | 11,141,468 |
| 21011120 | Instant coffee, not flavoured | 8,045,178 |
| 30042099 | Other retail medicaments containing antibiotics | 7,577,185 |
| 10063099 | Other semi/wholly milled rice | 7,157,681 |
| 40117000 | Tyres for agricultural/forestry vehicles and machines | 6,618,718 |
| 3061720 | Vannamei shrimp | 6,414,615 |
| 69072100 | Ceramic tiles, water absorption coefficient ≤0.5% | 4,531,748 |
| 30049082 | Other antiepileptic drugs | 4,516,635 |
| 39232990 | Other plastic sacks and bags | 4,353,128 |
| 25081090 | Other bentonite | 4,018,703 |

HS3061720 is seven digits and remains a non-HS8 exception; no padding. Ten export descriptions are blank; no product inference for those records.

## 6. Listed Indian issuer / country / product linkage
- **AWL Agri Business Limited (NSE: AWL)**: its FY2024-25 annual report names Ukraine and Russia as source countries for crude sunflower oil. NSE records confirm AWL is listed under symbol AWL. This is a verified listed-company / country / product-channel relationship that is materially relevant to the dominant import HS15121110 line. It does not prove that the full USD780.094m import line was bought by AWL or that AWL has any specific share; importer-level customs allocation is absent.
- **Dr. Reddy's Laboratories Limited (NSE: DRREDDY)**: Embassy of India Kyiv identifies a representative office in Ukraine and says pharmaceuticals account for the majority of Indian exports to Ukraine. NSE filings confirm DRREDDY is listed. This is a verified country/sector channel, directionally relevant to export HS30049099 retail medicines and HS30042099 antibiotic medicaments, but not proof of exact shipments or exporter allocation.
- Other named pharma companies in the Embassy page are not mapped to these HS8 values without transaction evidence. No issuer revenue, order book, margin, shipment share or stock signal is inferred.

## 7. Acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Import value file | PASS | 364 UKRAINE rows; raw hash captured |
| Export value file | PASS | 1,474 UKRAINE rows; raw hash captured |
| Import value/quantity pair | NOT_TESTED | Quantity file not found |
| Export value/quantity pair | NOT_TESTED | Quantity file not found |
| Strict HS8 value coverage | PARTIAL | Import 354/364; export 1,393/1,474 |
| FY25-26 value coverage | PASS for visible monthly columns | 12 months each; separate from any FY26-27 columns |
| Official aggregate cross-check | PASS at rounded aggregate level | Close to Embassy/DoC USD851.03m import / USD220.14m export |
| Source filter/query receipt | UNKNOWN | Not supplied |
| Extraction timestamp | UNKNOWN | Not supplied |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| AWL country-product channel | VERIFIED | Annual report names Ukraine as crude sunflower oil source; exact shipment NOT_ESTABLISHED |
| DRREDDY country-pharma channel | VERIFIED | Embassy lists representative office; exact HS8 shipment NOT_ESTABLISHED |
| Country FULL_PASS / GCR rank | NOT_AUTHORIZED | Quantity and provenance gates open |

## 8. Next actions
1. Locate the matching Ukraine import and export quantity workbooks from the same FY2025-26 extraction.
2. Obtain official source filter/query receipt, extraction timestamp and HS mapping vintage.
3. Reopen AWL only if importer-level bill-of-entry, contract or supplier evidence allocates the Ukraine sunflower-oil shipments to AWL; do not allocate the entire HS15121110 line to AWL.
4. Reopen DRREDDY only if exporter/contract/consignee evidence attributes HS30049099 or other medicine lines to the company.
5. Continue fixed-63 queue with Uzbekistan (UZB) after fresh preflight; quantity-only export file is known, value pair remains to be located.

## 9. Integrity and constraints
- Raw SHA-256 values computed from exact Library workbook bytes. No source rows edited.
- FY2026-27 values were not mixed into FY2025-26 sums.
- ₹0 spend; no paid APIs; no external contact; no workflow dispatch or production integration.
- Fixed 63-country denominator unchanged. UNKNOWN is neither PASS nor FAIL.
