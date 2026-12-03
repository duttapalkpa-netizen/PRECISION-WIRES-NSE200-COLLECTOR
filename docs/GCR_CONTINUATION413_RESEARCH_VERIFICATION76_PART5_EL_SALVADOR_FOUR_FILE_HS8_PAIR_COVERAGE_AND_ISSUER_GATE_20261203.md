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
| Export Value | EL_SALVADOR_EXPORT_HS8_VALUE.xlsx | 1,087 | 154,603 | b2c139f335da30abba58c462856674ad247f69c1e4b40505e32e12af944742a1 |
| Export Quantity | EL_SALVADOR_EXPORT_HS8_QUANTITY.xlsx | 1,087 | 101,286 | 4e96de572e3ec32de56516290fb2fd008edefb18b9335025a700e1f8a426396d |

## 3. Pairing, coverage and strict-HS8 QA
- Import Value/Quantity ordered HS-string, description and country sequence: 31/31 exact; 0 unmatched, duplicates or blank descriptions. Strict numeric HS8 31/31. Quantity units KGS 19, NOS 11, CBM 1; no blank units.
- Export Value and Export Quantity each contain 1,087 product rows. Full ordered HS-string, description and country sequences match exactly 1,087/1,087; zero unmatched rows, duplicates, description mismatches or country-label mismatches. No quantity-only or value-only records.
- Export Value strict numeric HS8: 1,077/1,087; ten original non8 strings sum USD459,736 and are excluded from strict-HS8 ranking. Export Quantity strict HS8: 1,077/1,087; the same ten non8 strings remain unchanged. Quantity units: KGS 726, NOS 314, SQM 27, CTM 7, MTR 5, KG 2, PRS 2, TON 1, CRT 1, plus 2 blank (HS99930010 SAMPLES; HS99930090 SPECIAL TRANSACTIONS N.E.S.).
- No duplicates or blank descriptions in either direction. Import and export value/quantity pair gates PASS. Separate coverage exceptions remain: ten non8 export codes, two blank export units and unresolved aggregate/source-vintage reconciliation.

## 4. FY2025-26 values and official reconciliation
| Direction | Workbook USD | Official Embassy FY25-26 USD | Difference |
|---|---:|---:|---:|
| India imports from El Salvador | 3,899,354 | 3,600,000 | +299,354 |
| India exports to El Salvador | 184,421,340 | 164,590,000 | +19,831,340 |
| Combined | 188,320,694 | 168,190,000 | +20,130,694 |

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
| 21011110 | Instant coffee, flavoured | 9,479,806 |
| 69072100 | Ceramic tiles, water absorption ≤0.5% | 8,944,000 |
| 87032199 | Other spark-ignition passenger cars ≤1,000cc | 7,274,066 |
| 72106100 | Flat-rolled iron/non-alloy steel coated with aluminium-zinc alloys | 6,024,853 |
| 87032291 | Spark-ignition passenger cars 1,000–1,500cc | 5,295,083 |
| 84295900 | Other mechanical shovels, excavators and shovel loaders | 4,897,392 |
| 87112019 | Scooters, engine capacity >75cc and ≤250cc | 3,900,116 |
| 30049079 | Other antihypertensive medicines | 3,175,705 |

The two motorcycle/scooter HS8 rows sum USD32,882,110 (about 17.83% of the corrected USD184.421m export workbook sum). The two retail-medicine rows HS30049099 + HS30049079 sum USD17,082,799 (about 9.27%). Ten non8 value rows sum USD459,736; their original strings remain unchanged.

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
| Export value/quantity pair | PASS | 1,087/1,087 exact ordered HS strings; no unmatched rows |
| Import strict HS8 | PASS | 31/31 |
| Export strict HS8 | PARTIAL | 1,077/1,087 value and quantity rows; 10 non8 |
| Blank descriptions / country labels | PASS | Zero |
| Blank quantity units | PARTIAL | Export 2; Import 0 |
| FY25-26 aggregate reconciliation | OPEN | Corrected workbook USD184.421m export / USD3.899m import vs Embassy USD164.59m / USD3.60m |
| Source receipt/filter/query parameters | UNKNOWN | Not present |
| Extraction timestamp | UNKNOWN | Not independently verified |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| TVS / Bajaj / Balaxi product-country channels | VERIFIED | Official company/issuer sources |
| Exact exporter/shipment allocation | NOT_ESTABLISHED | No exporter, invoice or consignee IDs |
| Country FULL_PASS / GCR ranking / stock signal | NOT_AUTHORIZED | 69 quantity-only rows, aggregate discrepancy, non8 codes, provenance and shipment attribution open |

## 9. Next action
- Keep SLV at FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN; do not promote FULL_PASS.
- Reconcile the corrected full 1,087-row export sum (USD184.421m) to the Embassy/DGCIS FY25-26 export benchmark (USD164.59m); the prior 927-row slice was incomplete. Recover source filter receipt, extraction timestamp and HS vintage.
- Obtain source filter receipt, extraction timestamp and effective HS vintage; seek exporter/consignee evidence before allocating trade values to TVS, Bajaj or Balaxi.
- Continue next fixed-63 NOT_INVENTORIED member, Tajikistan (TJK), after fresh preflight.

## 10. Constraints
₹0 spend; free official sources only; no external contact; no production integration or workflow dispatch. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.


## C413-R1 — Post-audit raw-file row-coverage correction (2026-12-03)
A second raw-byte verification found that the earlier C413 write-up had inadvertently truncated the export workbook row count at 927 and the quantity workbook at 996, even though the exact same SHA-256 files each contain 1,087 product rows. This amendment supersedes the earlier export pair count, export total and product ranking above.
- Re-read the exact Library files by raw bytes; export value SHA-256 b2c139f335da30abba58c462856674ad247f69c1e4b40505e32e12af944742a1 and export quantity SHA-256 4e96de572e3ec32de56516290fb2fd008edefb18b9335025a700e1f8a426396d.
- Both export files contain 1,087 rows; exact ordered HS code, description and country sequence matches 1,087/1,087. No quantity-only/value-only rows; no duplicate codes, blank descriptions or country-label mismatch. Strict HS8 1,077/1,087 in both files; ten non8 codes retained unchanged.
- Corrected export quantity units: KGS 726, NOS 314, SQM 27, CTM 7, MTR 5, KG 2, PRS 2, TON 1, CRT 1, plus two blank units at HS99930010 and HS99930090.
- Corrected export monthly USD sum across all 1,087 rows is USD184,421,340; strict-HS8 rows sum USD183,961,604; ten non8 rows sum USD459,736. Import remains USD3,899,354. Combined workbook sum USD188,320,694.
- Compared with Embassy of India Guatemala FY25-26 El Salvador figures (exports USD164.59m, imports USD3.60m), corrected workbook export is +USD19.831m and import +USD0.299m; aggregate reconciliation remains OPEN. Do not infer a corrected official national total or choose between versions without source receipt/vintage.
- The previous 927-row subtotal was USD155,431,987 from the first 927 data rows; the earlier report's USD155,431,810 was USD177 lower than even that subtotal. Rows 928–1,087 contain 160 additional country-labelled HS rows with USD28,989,353. These are not excluded or zero-filled; full workbook data are retained.
- Updated top export list now includes HS21011110 instant coffee USD9.480m as the third-largest line; all ranks are based on full 1,087-row workbook.
- TVS, Bajaj Auto and Balaxi remain country/product-channel research leads only; no transaction-level shipment attribution. No company is assigned the national HS line value.


---

## C414 correction notice (2026-12-03)
The C413 export row counts (927 value / 996 quantity), 69 quantity-only claim, nine-non8 count and USD155.431810m export total are superseded. Raw file SHA-256 values are unchanged from C390/C413; full Data-sheet counts are 1,087 export value and 1,087 export quantity rows, exact ordered HS-string/description/country pairing 1,087/1,087. Correct export strict HS8 is 1,077/1,087 with 10 non8 strings totaling USD459,736; two blank export units remain. Correct full export workbook sum is USD184.421340m. See C413-R1 correction report: docs/GCR_CONTINUATION414_RESEARCH_VERIFICATION76_PART5_EL_SALVADOR_C413_ROW_COUNT_TRUNCATION_CORRECTION_20261203.md. C390 full-workbook result is corroborated.
