# GCR Continuation 410 — Romania (ROU) four-file FY2025-26 HS8 trade and issuer/source-scope gate
Date: 2026-12-03 (Asia/Kolkata)
Period: FY2025-26 (12 monthly USD columns, April 2025–March 2026)
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight and duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest after C409 Paraguay.
- C404–C409 accepted work reused; no repeat.
- Romania (ROU) was next NOT_INVENTORIED. Four country-specific files found in /Romania.

## 2. Library files and raw-byte integrity
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import Value | ROMANIA_IMPORT_HS8_VALUE_INR_USD.xlsx | 851 | 125,521 | e4a78a3fc1607e9d9d2c0b3e5d21bfff32017402936c657ab22fcf55ba8d426b |
| Import Quantity | ROMANIA_IMPORT_HS8_QUANTITY.xlsx | 851 | 81,212 | 8f9621ef8b0754de2ffed08bbc6a33f643102ff91f58c74bd19b2f063ba02c9a |
| Export Value | ROMANIA_EXPORT_HS8_VALUE_INR_USD.xlsx | 2,110 | 306,294 | 2570eb5b9dc2087b0aa7bf6f1052ff9a84a355439c8082cae310dfb63f22ae6e |
| Export Quantity | ROMANIA_EXPORT_HS8_QUANTITY.xlsx | 2,110 | 193,752 | af4a01bb53c6e4fe39da5bb16fc1388c35be9794a601172782dc14839331f7e2 |

## 3. Exact pairing and strict-HS8 QA
- Import Value/Quantity exact ordered HS-string, description and country sequences: 851/851. Export: 2,110/2,110. Zero unmatched, duplicates, blank descriptions or country-label mismatches.
- Strict numeric HS8: Import 848/851 PARTIAL; three non8 strings retained unchanged, value USD179,318. Export 2,055/2,110 PARTIAL; 55 non8 strings retained unchanged, value USD13,599,062.
- Quantity Unit Name blank: Import 2; Export 2. Remaining units heterogeneous; no cross-unit aggregation.
- Twelve monthly USD columns are present for both directions.

## 4. FY2025-26 workbook totals and official-source conflict
| Direction | Workbook USD | Strict-HS8 subtotal | Non8 subtotal |
|---|---:|---:|---:|
| India imports from Romania | 250,698,913 | 250,519,595 | 179,318 |
| India exports to Romania | 808,353,067 | 794,754,005 | 13,599,062 |
| Combined workbook | 1,059,051,980 | — | — |

- Embassy of India Bucharest's official 25-May-2026 bilateral brief, citing Department of Commerce statistics, reports FY2025-26 exports USD974.77m, imports USD250.70m, total USD1,225.47m. Import reconciles; workbook exports are lower by USD166.416933m. Source: https://www.eoibucharest.gov.in/docs/1779708048India-Romania%20Bilateral%20Relations%20-%2025%20May%202026%20Website.pdf.
- A more recent TradeStat-derived market summary dated 29-Oct-2026 reports exports around USD808m and imports USD251m, aligning with these workbook totals. Source: https://www.importsandexports.in/markets/romania.
- A separate FY25-26 summary reproduced by India Briefing lists an arms-and-ammunition category at USD167.42m among the leading export groups, close in scale to the export reconciliation gap. The workbook has only one Chapter 93 row (HS93069000) at USD1.001925m. This suggests a potential scope/coverage difference but does not prove which exact records are missing. Source: https://www.india-briefing.com/news/india-romania-bilateral-and-trade-relations-an-overview-35903.html.
- Do not promote export coverage to PASS or select one source silently. The official Embassy figure and later TradeStat-derived total conflict; source filter receipts, extraction timestamp and query scope are not attached.

## 5. Largest strict-HS8 imports from Romania
| HS8 | Product | USD |
|---|---|---:|
| 29011000 | Saturated acyclic hydrocarbons | 22,861,656 |
| 84823000 | Spherical roller bearings | 19,083,393 |
| 90271000 | Gas or smoke analysis apparatus | 11,467,325 |
| 85299090 | Other parts for specified electronic equipment | 10,081,479 |
| 84021990 | Other boilers | 8,463,297 |
| 84622900 | Other metal-forming machine tools | 7,753,973 |
| 84822090 | Other tapered roller bearings | 5,545,794 |
| 90318000 | Other measuring/checking instruments | 5,249,617 |
| 76061200 | Aluminium alloy plates/sheets | 5,027,574 |
| 85049090 | Parts of electric power machinery | 4,884,429 |
| 85389000 | Other parts of heading 8538 | 4,873,529 |
| 84559000 | Other parts of metal rolling mills | 4,857,221 |
| 39140090 | Other ion exchangers based on polymers | 4,544,568 |
| 87084000 | Gear boxes | 4,381,465 |

Additional metal-recycling-relevant import lines include aluminium scrap HS76020010 USD3.747m, brass scrap HS74040022 USD1.326m, other waste/scrap HS72044900 USD0.833m and copper scrap HS74040012 USD0.493m.

## 6. Largest strict-HS8 exports to Romania
| HS8 | Product | USD |
|---|---|---:|
| 27101944 | Automotive diesel fuel | 91,514,720 |
| 29214290 | Other amino-sulphonic aniline compounds | 68,971,378 |
| 69072100 | Ceramic tiles, water absorption ≤0.5% | 41,645,410 |
| 72109090 | Other flat-rolled iron/non-alloy steel, coated | 22,330,434 |
| 72107000 | Steel products painted/varnished/coated with plastics | 22,262,524 |
| 36020090 | Other prepared explosives | 18,229,153 |
| 87089900 | Other motor-vehicle parts/accessories | 17,717,458 |
| 85441190 | Other copper winding wire | 17,431,261 |
| 84149090 | Other parts of air/vacuum pumps and compressors | 13,085,182 |
| 40117000 | Tyres for agricultural/forestry vehicles and machines | 12,064,451 |
| 84829900 | Other ball/roller bearing parts | 11,790,960 |
| 76051100 | Non-alloy aluminium wire | 11,762,533 |
| 52052790 | Other cotton yarn | 10,778,529 |
| 84819090 | Other valve parts | 8,962,249 |

The workbook includes one Chapter 93 code HS93069000 (“OTHER (BOMBS, GRENADES ETC)”) USD1.001925m; no additional Chapter 93 lines appear in the workbook. No detailed weapon/item inference is made.

## 7. Listed Indian issuer / product relevance
- Embassy of India Bucharest's May-2026 brief identifies Indian-company presence in Romania, including Wipro, Infosys, ArcelorMittal, Sun Pharma, Dr. Reddy's Labs, Genpact and HCL. This is country-level corporate presence, not proof of shipment-level trade attribution. Source: https://www.eoibucharest.gov.in/docs/1779708048India-Romania%20Bilateral%20Relations%20-%2025%20May%202026%20Website.pdf.
- **Gravita India Ltd. (NSE GRAVITA; BSE 533282)** is a listed Indian recycler with international operating units including Romania; its business spans lead, aluminium and plastic recycling. Source: https://www.gravitaindia.com/Upload/PDF/Gravita-Annual-Report-with-notice.pdf and listing confirmation https://www.gravitaindia.com/investors/investors-faqs.
- Romania-to-India workbook includes aluminium scrap HS76020010 USD3.747m, brass scrap USD1.326m and copper scrap USD0.493m. This creates a country/product research lead for Gravita, but the workbook does not identify Gravita as importer or counterparty; exact issuer attribution = NOT_ESTABLISHED.
- Petroleum, organic chemicals, ceramics, steel, auto parts and pharma are major export categories. Although listed Indian companies operate in Romania, no exporter/invoice/consignee fields establish that these HS8 lines belong to a specific named listed issuer. No company revenue/order-book/stock signal is inferred.

## 8. Provenance / acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four Library files found | PASS | Country-specific files in /Romania |
| Import Value/Quantity pairing | PASS | 851/851 exact sequence |
| Export Value/Quantity pairing | PASS | 2,110/2,110 exact sequence |
| Import strict HS8 | PARTIAL | 848/851; 3 non8 |
| Export strict HS8 | PARTIAL | 2,055/2,110; 55 non8 |
| Blank descriptions / country labels | PASS | Zero |
| Blank quantity units | PARTIAL | 2 each |
| Import aggregate cross-check | PASS | Workbook USD250.699m vs Embassy USD250.70m |
| Export aggregate cross-check | OPEN / CONFLICT | Workbook USD808.353m vs Embassy USD974.77m; later TradeStat-derived USD808m |
| Source receipt/filter/query parameters | UNKNOWN | Not supplied |
| Extraction timestamp | UNKNOWN | Not supplied |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| Gravita Romania/product relationship | RESEARCH LEAD | Listed recycler and Romania operations; metal-scrap lines present but no transaction allocation |
| Exact listed issuer HS8 shipment link | NOT_ESTABLISHED | No importer/exporter/invoice identifiers |
| Country FULL_PASS / GCR rank / stock signal | NOT_AUTHORIZED | Export total conflict, strict-HS8 exceptions, blank units and provenance remain open |

## 9. Next action
- Keep ROU at FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN; do not promote FULL_PASS.
- Obtain the precise DGCIS/TradeStat filter receipt, export scope and vintage that reconcile USD808.35m vs Embassy USD974.77m; specifically verify whether restricted/special-category exports are included or excluded.
- Obtain importer/counterparty evidence before assigning Romania-origin scrap to Gravita or other Indian listed issuers.
- Continue next fixed-63 NOT_INVENTORIED member, Rwanda (RWA), after fresh preflight.

## 10. Constraints
₹0 spend; free official sources only; no external contact; no production integration or workflow dispatch. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
