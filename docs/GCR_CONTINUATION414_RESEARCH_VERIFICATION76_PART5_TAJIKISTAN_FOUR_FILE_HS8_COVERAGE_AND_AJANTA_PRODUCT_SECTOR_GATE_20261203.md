# GCR Continuation 414 — Tajikistan (TJK) four-file HS8 trade, period coverage and listed issuer product-sector gate
Date: 2026-12-03 (Asia/Kolkata)
Period: FY2025-26; export workbook also contains FY2026-27 columns
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight / duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest after C413 El Salvador.
- C411 Rwanda and C412 Solomon Islands bounded path checks were reused; no repeat. C413 El Salvador was reused; no repeat.
- Tajikistan (TJK) was next NOT_INVENTORIED. Four files were found under /Tajikistan/IMPORT_HS8 and /Tajikistan/EXPORT_HS8.

## 2. Four files and raw-byte integrity
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import Value | TAJIKISTAN_IMPORT_HS8_Value_INR_USD.xlsx | 5 | 7,528 | 708d713f61cbf3fea7bb696f67ea9229358deaee9e8525083d47804f55e7f601 |
| Import Quantity | TAJIKISTAN_IMPORT_HS8_Quantity.xlsx | 5 | 7,327 | 2d01920b7d829d5cd630ee39af89e9854975596fd5103ed4cd9c6bd397d9c813 |
| Export Value | TAJIKISTAN_EXPORT_HS8_Value_INR_USD.xlsx | 641 | 113,628 | c130fbf51cb54df1ef4353e13578ac37182104ec91d79c1edd64ab14478407f7 |
| Export Quantity | TAJIKISTAN_EXPORT_HS8_Quantity.xlsx | 641 | 73,230 | cf239f680c3359790044ba51a7a3f5ac98e4c7ee02899532d173db1c11abe325 |

## 3. Exact pairing, code representation and HS8 QA
- Import Value/Quantity exact ordered numeric HS-code, description and country sequence: 5/5. Export: 641/641. Zero unmatched and duplicate codes.
- Source Excel HS Code cells are numeric integers, not text strings. All five import codes and 609 export codes are eight-digit integers; no leading-zero code was observed. The original numeric cell values were retained; no string padding or code repair performed.
- Strict HS8: Import 5/5 PASS; Export 609/641 PARTIAL. Thirty-two export non8 source codes total USD7,974,696. Largest non8 is seven-digit HS 2023000 (frozen boneless bovine meat) USD7,175,414; retained unchanged and excluded from strict-HS8 ranking.
- Export has three blank HS descriptions (codes 29242999, 29333999, 84159090) and two blank quantity units. Import has no blank descriptions or units.
- Import Value file contains only four FY2025-26 monthly USD columns (December, January, February, March) and five HS rows. It also includes FY2026-27 columns. Thus import USD791,819 is a four-month observed subtotal, not a proven full-year total.
- Export Value file contains all twelve FY2025-26 monthly USD columns and additional FY2026-27 columns. Only FY2025-26 columns were summed.

## 4. FY2025-26 value totals and official reconciliation
| Direction | Workbook USD | Official Embassy FY25-26 USD | Coverage interpretation |
|---|---:|---:|---|
| India imports from Tajikistan | 791,819 | 790,000 | Numeric subtotal matches rounded benchmark, but workbook has only 4/12 FY months |
| India exports to Tajikistan | 58,120,273 | 58,120,000 | Full 12-month export columns; rounded total reconciles |
| Combined observed workbook | 58,912,092 | 58,910,000 | Import coverage remains partial |

Embassy of India Dushanbe's official bilateral trade page gives FY2025-26 exports USD58.12m and imports USD0.79m, sourced to Department of Commerce, Government of India. Source: https://www.eoidushanbe.gov.in/eoi.php?id=bilateral-relations-and-visits.
A Government of India PIB release confirms exports USD58.12m (+27.23% YoY) and identifies drug formulations and biologicals as the leading export category, followed by pulses, industrial machinery, medical/scientific instruments, tea, AYUSH/herbal products and refrigeration machinery. Source: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2271366&lang=1&reg=3.

## 5. Largest strict-HS8 imports from Tajikistan
| HS8 | Product | FY25-26 observed USD |
|---|---|---:|
| 13019013 | Asafoetida | 791,819 |
| 27011290 | Bituminous coal: other | 0 |
| 28044090 | Other oxygen | 0 |
| 73110090 | Other pressure containers for compressed gases | 0 |
| 85049010 | Parts of transformers | 0 |

Only four monthly columns are present; do not treat this as a full import basket.

## 6. Largest strict-HS8 exports to Tajikistan
| HS8 | Product | USD |
|---|---|---:|
| 30049099 | Other retail medicines | 18,084,188 |
| 17011490 | Other cane sugar | 3,041,579 |
| 30042019 | Other cephalosporins and derivatives | 2,103,654 |
| 69072100 | Ceramic tiles, water absorption ≤0.5% | 1,429,565 |
| 30024129 | Other vaccines / biologicals | 1,353,854 |
| 30049069 | Other non-steroidal anti-inflammatory / analgesic / antipyretic medicines | 1,214,678 |
| 30049022 | Metronidazole formulations | 1,128,308 |
| 21069099 | Other food preparations | 1,005,932 |
| 30049029 | Other anthelmintic / antiamoebic / antiprotozoal / antifungal medicines | 964,334 |
| 30024123 | Measles, mumps and rubella vaccine | 923,678 |
| 30049011 | Ayurvedic medicaments | 845,976 |

The largest non8 export row is HS 2023000 frozen boneless bovine meat USD7.175m; it is excluded from strict HS8 rankings and was not padded.

## 7. Listed Indian issuer / product-sector relevance
### Ajanta Pharma Limited (NSE AJANTPHARM; BSE 532331)
- Embassy of India Dushanbe's bilateral page records an India-supported pharmaceutical plant in Tajikistan under a USD5m Government of India credit line, identifying Ajanta Pharma in connection with the project. This is historical country/product-sector evidence, not proof of current plant operation or present-day shipment attribution. Source: https://www.eoidushanbe.gov.in/eoi.php?id=bilateral-relations-and-visits.
- NSE filing confirms Ajanta Pharma is listed with symbol AJANTPHARM and scrip code 532331. Source: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_207120_30102026151430_iXBRL_WEB.html.
- Current Government of India trade release identifies drug formulations and biologicals as Tajikistan's leading import category from India. The workbook's retail medicines, cephalosporins and vaccine HS8 lines are consistent with that sector. However, no exporter/invoice/consignee fields allocate these HS8 values to Ajanta Pharma or another named listed issuer.
- Exact listed issuer-to-HS8 shipment link = NOT_ESTABLISHED.

### Other Indian project exposure (not shipment attribution)
- Embassy page also records historical KEC/RPG power transmission line, BHEL generator supply, Kalpataru transmission project and Tata Power management services to the Tajikistan distribution company (Jan-2022 to Jan-2027). These are country-level project/service links, not proof of any current HS8 shipment. Do not assign workbook generator/transformer parts to BHEL, KEC, Kalpataru or Tata Power without shipment evidence.

## 8. Provenance / acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four Library files found | PASS | Country-specific files in Tajikistan import/export folders |
| Import pair | PASS | 5/5 exact numeric key sequence |
| Export pair | PASS | 641/641 exact numeric key sequence |
| Import strict HS8 | PASS | 5/5 |
| Export strict HS8 | PARTIAL | 609/641; 32 non8 |
| Blank descriptions | PARTIAL | Export 3 |
| Blank quantity units | PARTIAL | Export 2 |
| Import period coverage | PARTIAL | Only 4/12 FY25-26 monthly columns |
| Export period coverage | PASS | 12/12 FY25-26 monthly columns present |
| Aggregate FY25-26 export check | PASS | Workbook USD58.120m vs Embassy USD58.12m |
| Aggregate FY25-26 import check | PARTIAL | USD0.792m subtotal matches USD0.79m but only 4 months |
| Source receipt/filter/query parameters | UNKNOWN | Not supplied |
| Extraction timestamp | UNKNOWN | Not supplied |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| Ajanta Pharma product-country link | VERIFIED_HISTORICAL_SECTOR | Historical pharma plant association and listed identity |
| Exact issuer shipment attribution | NOT_ESTABLISHED | No exporter/invoice/consignee identifiers |
| Country FULL_PASS / GCR rank / stock signal | NOT_AUTHORIZED | Import coverage partial, non8 exceptions, blank descriptions/units and provenance open |

## 9. Next action
- Keep TJK at FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN; do not promote FULL_PASS.
- Obtain a complete 12-month FY2025-26 import value/quantity extract; do not infer missing eight months as zero.
- Obtain source filter receipt, extraction timestamp and effective HS mapping vintage; resolve non8 codes only from official source corrections.
- Seek transaction-level exporter/consignee evidence before allocating pharmaceutical exports to Ajanta Pharma or any other listed company.
- Continue next fixed-63 NOT_INVENTORIED member, Timor-Leste (TLS), after fresh preflight.

## 10. Constraints
₹0 spend; free official sources only; no external contact; no production integration or workflow dispatch. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
