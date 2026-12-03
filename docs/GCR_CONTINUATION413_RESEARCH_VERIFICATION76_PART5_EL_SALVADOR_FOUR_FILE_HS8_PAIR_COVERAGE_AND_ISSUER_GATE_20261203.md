# GCR Continuation 413 — El Salvador (SLV) four-file HS8 trade, pair-coverage and listed issuer product-channel gate
Date: 2026-12-03 (Asia/Kolkata)
Period: FY2025-26
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight / duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest after C412 Solomon Islands.
- C411 Rwanda and C412 Solomon Islands path checks were reused; no repeat. Their status remains PATH_CHECKED only.
- El Salvador (SLV) was next NOT_INVENTORIED. Four generic-root workbooks were accepted only after all data rows in each file were verified as Country Name = EL SALVADOR.

## 2. Four files and raw-byte integrity
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import Value | EL_SALVADOR_IMPORT_HS8_VALUE.xlsx | 31 | 11,466 | 07880ef9294ac412462573bd07372d57f22f86ee4f9a58540c27365ca70b1df7 |
| Import Quantity | EL_SALVADOR_IMPORT_HS8_QUANTITY.xlsx | 31 | 10,011 | e48d267b8878c5eef8810c96367916d3aa0dd5a2ec7da9d4d86d176dffca3b99 |
| Export Value | EL_SALVADOR_EXPORT_HS8_VALUE.xlsx | 927 | 154,603 | b2c139f335da30abba58c462856674ad247f69c1e4b40505e32e12af944742a1 |
| Export Quantity | EL_SALVADOR_EXPORT_HS8_QUANTITY.xlsx | 996 | 101,286 | 4e96de572e3ec32de56516290fb2fd008edefb18b9335025a700e1f8a426396d |

## 3. Pairing, coverage and strict-HS8 QA
- Import Value/Quantity ordered HS-string, description and country sequence: 31/31 exact; 0 unmatched, duplicates or blank descriptions. Strict numeric HS8 31/31. Quantity units KGS 19, NOS 11, CBM 1; no blank units.
- Export Value has 927 rows; Export Quantity has 996. The first 927 rows match exactly in ordered HS string, description and country. There are 69 additional quantity-only records with no corresponding value row; no value is imputed and no assumption of zero value is made.
- Export Value strict numeric HS8: 918/927; nine non8 strings sum USD459,722 and are excluded from strict ranking. Export Quantity strict HS8: 986/996; ten non8 strings. Quantity units: KGS 667, NOS 284, CTM 7, MTR 3, KG 2, PRS 2, SQM 27, TON 1, CRT 1, plus 2 blank.
- No duplicates or blank descriptions in either direction. Exact four-file pair status remains PARTIAL because of 69 quantity-only rows.

## 4. FY2025-26 values and official reconciliation
| Direction | Workbook USD | Official Embassy FY25-26 USD | Difference |
|---|---:|---:|---:|
| India imports from El Salvador | 3,899,354 | 3,600,000 | +299,354 |
| India exports to El Salvador | 155,431,810 | 164,590,000 | -9,158,190 |
| Combined | 159,331,164 | 168,190,000 | -8,858,836 |

Embassy of India Guatemala's official commerce page lists FY2025-26 El Salvador exports USD164.59m, imports USD3.60m and total trade USD168.19m, sourced to DGCIS/DGFT. Workbook totals differ; keep aggregate coverage reconciliation OPEN. Source: https://audit.indemguatemala.gov.in/eoi_pages/MTU3.

## 5. Largest strict-HS8 imports from El Salvador
| HS8 | Product | USD |
|---|---|---:|
| 76020010 | Aluminium scrap | 1,072,318 |
| 47071000 | Waste/scrap of unbleached kraft paper or corrugated paperboard | 909,517 |
| 47079000 | Other, including unsorted paper waste and scrap | 441,599 |
| 74040012 | Copper scrap | 372,796 |
| 44034200 | Teak | 154,093 |
| 85319000 | Parts of signaling/traffic-control equipment | 144,012 |
| 47072000 | Waste/scrap of other paper/paperboard made from bleached chemical pulp | 122,320 |
| 33012990 | Other essential oils | 109,138 |
| 33013099 | Other resinoids | 103,328 |
| 90183100 | Syringes, with or without needles | 97,529 |

## 6. Largest strict-HS8 exports to El Salvador
| HS8 | Product | USD |
|---|---|---:|
| 87112029 | Motorcycles, engine capacity >75cc and ≤250cc | 28,981,994 |
| 30049099 | Other retail medicines | 13,907,094 |
| 69072100 | Ceramic tiles, water absorption ≤0.5% | 8,944,000 |
| 87032199 | Other spark-ignition passenger cars ≤1,000cc | 7,274,066 |
| 72106100 | Flat-rolled iron/non-alloy steel coated with aluminium-zinc alloys | 6,024,853 |
| 87032291 | Spark-ignition passenger cars 1,000–1,500cc | 5,295,083 |
| 84295900 | Other mechanical shovels, excavators and shovel loaders | 4,897,392 |
| 87112019 | Scooters, engine capacity >75cc and ≤250cc | 3,900,116 |
| 30049079 | Other antihypertensive medicines | 3,175,705 |
| 87032191 | Spark-ignition passenger cars ≤1,000cc | 2,960,802 |

The two motorcycle/scooter HS8 rows sum USD32,882,110 (about 21.16% of workbook export value). The two retail-medicine rows HS30049099 + HS30049079 sum USD17,082,799 (about 10.99%). Nine non8 value rows sum USD459,722; their original strings remain unchanged.

## 7. Listed Indian issuer / product-country relevance
### TVS Motor Company Limited (NSE TVSMOTOR; BSE 532343)
- TVS's official El Salvador page states the local distributor is the exclusive distributor of the Indian TVS motorcycle brand and lists Apache, Raider, Sport, Kargo and King models. Source: https://www.tvsmotor.com/en/sv.
- NSE filing confirms listed identity and symbol TVSMOTOR. Source: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_176462_21072026175208_iXBRL_WEB.html.
- Workbook motorcycle/scooter HS87112029 + HS87112019 value = USD32.882m. This is a strong product-category/country channel match, not proof that TVS exported the entire amount; no exporter/consignee identifiers.

### Bajaj Auto Limited (NSE BAJAJ-AUTO; BSE 532977)
- Official Bajaj El Salvador pages list motorcycle models and identify Grupo UMA as local distributor. Sources: https://www.bajajauto.com/es-sv/contact-us and https://www.bajajauto.com/en-sv/bikes.
- NSE filing confirms listed identity and symbol BAJAJ-AUTO. Source: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_176547_21072026175208_iXBRL_WEB.html.
- Product-country channel is verified, but workbook motorcycle value cannot be allocated between TVS, Bajaj or other exporters.

### Balaxi Pharmaceuticals Limited (NSE BALAXI)
- FY2025-26 annual report says Balaxi operates across six countries including El Salvador and has 964 product registrations across those geographies. NSE filing confirms listed identity and symbol BALAXI. Sources: https://nsearchives.nseindia.com/annual_reports/AR_30088_BALAXI_2025_2026_A_5870617_31072026125210.pdf and https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_213100_12112026195230_iXBRL_WEB.html.
- Retail-medicine HS8 lines 30049099 + 30049079 total USD17.083m. This is a country/product-category lead, not proof that Balaxi exported these exact rows. No transaction-level attribution.

## 8. Provenance / acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four files found | PASS | All four rows country-labelled EL SALVADOR |
| Import value/quantity pair | PASS | 31/31 exact |
| Export value/quantity pair | PARTIAL | 927 value rows; 996 quantity rows; 69 quantity-only |
| Import strict HS8 | PASS | 31/31 |
| Export strict HS8 | PARTIAL | 918/927 value rows; 9 non8 |
| Blank descriptions / country labels | PASS | Zero |
| Blank quantity units | PARTIAL | Export 2; Import 0 |
| FY25-26 aggregate reconciliation | OPEN | Workbook USD155.432m export / USD3.899m import vs Embassy USD164.59m / USD3.60m |
| Source receipt/filter/query parameters | UNKNOWN | Not present |
| Extraction timestamp | UNKNOWN | Not independently verified |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| TVS / Bajaj / Balaxi product-country channels | VERIFIED | Official company/issuer sources |
| Exact exporter/shipment allocation | NOT_ESTABLISHED | No exporter, invoice or consignee IDs |
| Country FULL_PASS / GCR ranking / stock signal | NOT_AUTHORIZED | 69 quantity-only rows, aggregate discrepancy, non8 codes, provenance and shipment attribution open |

## 9. Next action
- Keep SLV at FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN; do not promote FULL_PASS.
- Recover missing value records for the 69 quantity-only HS codes and reconcile export/import totals to DGCIS/DGFT official source extract.
- Obtain source filter receipt, extraction timestamp and effective HS vintage; seek exporter/consignee evidence before allocating trade values to TVS, Bajaj or Balaxi.
- Continue next fixed-63 NOT_INVENTORIED member, Tajikistan (TJK), after fresh preflight.

## 10. Constraints
₹0 spend; free official sources only; no external contact; no production integration or workflow dispatch. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
