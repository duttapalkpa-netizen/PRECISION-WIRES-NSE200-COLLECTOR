# GCR Continuation 414 — Tajikistan (TJK) four-file HS8 trade, mixed-vintage and issuer-product gate
Date: 2026-12-03 (Asia/Kolkata)
Period target: FY2025-26; fixed 63-country cohort unchanged.

## 1. Mandatory preflight / duplicate prevention
- Reopened the latest Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 trade inventory after C413 El Salvador. C413's corrected El Salvador four-file coverage audit is reused; no repeat.
- Tajikistan was the next NOT_INVENTORIED country in the fixed-63 trade queue. Four exact country-named Library workbooks were found.
- Prior Tajikistan BOP C240 (NBT workbook route / byte-access boundary) is a separate portfolio-flow source task. It remains PARTIAL / NOT PASS; same failed XLSX retrieval route was not retried. This C414 work is merchandise HS8 trade only.

## 2. Library files and raw-byte integrity
| Direction / layer | File | Product rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | TAJIKISTAN_IMPORT_HS8_Value_INR_USD.xlsx | 5 | 7,528 | 708d713f61cbf3fea7bb696f67ea9229358deaee9e8525083d47804f55e7f601 |
| Import quantity | TAJIKISTAN_IMPORT_HS8_Quantity.xlsx | 5 | 7,327 | 2d01920b7d829d5cd630ee39af89e9854975596fd5103ed4cd9c6bd397d9c813 |
| Export value | TAJIKISTAN_EXPORT_HS8_Value_INR_USD.xlsx | 641 | 113,628 | c130fbf51cb54df1ef4353e13578ac37182104ec91d79c1edd64ab14478407f7 |
| Export quantity | TAJIKISTAN_EXPORT_HS8_Quantity.xlsx | 641 | 73,230 | cf239f680c3359790044ba51a7a3f5ac98e4c7ee02899532d173db1c11abe325 |

## 3. Pairing, code and row-quality QA
- Import value/quantity exact HS-string join: 5/5; zero unmatched either direction, zero duplicates, zero description mismatches, zero country-label mismatches. Strict numeric HS8 5/5; no blank descriptions or units. All five units KGS.
- Export value/quantity exact HS-string join: 641/641; zero unmatched either direction, zero duplicates, zero country-label mismatches. Description comparison has three blank descriptions in both value and quantity files, at HS strings 29242999, 29333999 and 84159090; these are retained as description exceptions. Strict numeric HS8 609/641; 32 non8 source strings retained unchanged. Export quantity unit distribution: KGS 449, NOS 177, SQM 6, MTR 4, PRS 2, KG 1, plus two whitespace-only blank units. No unit inference or aggregation across heterogeneous units.
- The two export workbooks contain 641 rows each and align by exact HS string; no code padding, fuzzy joins or parent-code substitutions.

## 4. Mixed financial-year columns and annual coverage
### Import
- Import value and quantity workbooks contain only four FY2025-26 monthly columns (December, January, February and March) plus five FY2026-27 monthly columns (May through September, plus June/July/August as represented in the workbook headers; exact five columns are May, June, July, August and September 2026-27). The other eight FY2025-26 months are absent from the files.
- FY2025-26 displayed subtotal across the four available months: USD791,819 (INR72,093,390). FY2026-27 five-month subtotal: USD136,190 (INR13,019,982).
- Only five import HS rows are present. HS13019013 Asafoetida accounts for USD791,819 in the four displayed FY25-26 months; the other four listed codes have zero USD in those four columns.
- Embassy of India Dushanbe reports full-FY2025-26 Indian imports from Tajikistan USD0.79m. The four-month workbook subtotal rounds to that value, but the missing eight months and limited five-row scope prevent a coverage PASS. The rounded agreement is an aggregate cross-check only, not proof of complete monthly/product capture.

### Export
- Export value and quantity workbooks mix 12 FY2025-26 monthly columns with six FY2026-27 monthly columns. FY2025-26 monthly columns April 2025 through March 2026 are complete.
- FY2025-26 export workbook row-sum: USD58,120,273 (INR5,142,842,405). Strict-HS8 subtotal USD50,145,577; 32 non8 rows sum USD7,974,696.
- FY2026-27 six-month displayed subtotal: USD14,946,180 (INR1,423,006,865); do not merge this into FY2025-26.
- Embassy of India Dushanbe / Department of Commerce reports FY2025-26 Indian exports USD58.12m and imports USD0.79m. Export workbook sum matches rounded official export figure closely. Official source: https://www.eoidushanbe.gov.in/page/bilateral-relations-and-visits/.
- PIB reports FY2025-26 exports to Tajikistan USD58.12m, up 27.23%, led by drug formulations and biologicals, then pulses, industrial machinery for dairy/related sectors, medical/scientific instruments, tea, Ayush/herbal products and refrigeration machinery. Source: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2271366&lang=1&reg=3.

## 5. Product leaders
### India imports from Tajikistan — partial FY25-26 workbook scope only
| HS8 | Description | USD (four displayed months) |
|---|---|---:|
| 13019013 | Asafoetida | 791,819 |
| 27011290 | Bituminous coal: other | 0 |
| 28044090 | Other oxygen | 0 |
| 73110090 | Other pressure containers for compressed gases | 0 |
| 85049010 | Parts of transformers | 0 |

Do not treat this as a full import basket; only four FY25-26 months and five HS rows are present.

### India exports to Tajikistan — full FY25-26 monthly columns
Top strict numeric HS8 rows:
| HS8 | Description | USD |
|---|---|---:|
| 30049099 | Other medicines put up for retail sale | 18,084,188 |
| 17011490 | Other cane sugar | 3,041,579 |
| 30042019 | Other cephalosporins and derivatives | 2,103,654 |
| 69072100 | Ceramic tiles, water absorption ≤0.5% | 1,429,565 |
| 30024129 | Other vaccines / biological preparations | 1,353,854 |
| 30049069 | Other NSAID / analgesic / antipyretic medicines | 1,214,678 |
| 30049022 | Metronidazole formulations | 1,128,308 |
| 21069099 | Other food preparations | 1,005,932 |
| 30049029 | Other anthelmintics / antiprotozoal / antifungal medicines | 964,334 |
| 30024123 | Measles, mumps and rubella vaccine | 923,678 |
| 30049011 | Ayurvedic medicaments | 845,976 |
| 30049039 | Other antihistaminics / antacids / antiulcer / antiemetic / gastrointestinal preparations | 691,135 |
| 30041020 | Ampicillin in capsules/injections etc. | 677,559 |
| 30041030 | Amoxicillin in capsules/injections etc. | 677,260 |
| 84798970 | Chemical/pharmaceutical manufacturing plant and other machinery | 646,496 |

- The largest non8 row is HS string 2023000, “boneless meat of bovine animals, frozen”, USD7,175,414. It remains a seven-digit exception and is excluded from strict-HS8 ranking; no padding.
- Total 32 non8 rows include numerous seven-digit food/spice/tea/animal-product codes; their aggregate FY25-26 value is USD7.974696m. Do not treat the seven-digit strings as verified HS8 codes.

## 6. Listed Indian issuer / product-country gate
- Official Embassy Dushanbe describes historical Indian projects in Tajikistan: a pharmaceutical plant established with Ajanta Pharma in 1995 under a USD5m credit line; KEC/RPG's 116km transmission line completed in 2010; BHEL supplied a 7MW generator in 2011; Kalpataru engaged in transmission/CASA-1000 work; Tata Power management services for Tajikistan Distribution Company from Jan-2022 to Jan-2027. These are country/project-level historical or service links, not current merchandise shipment attribution. Source: https://www.eoidushanbe.gov.in/page/bilateral-relations-and-visits/.
- Tajikistan export basket is heavily pharmaceutical: HS30 strict-HS8 lines dominate; PIB and Embassy also identify drug formulations/biologicals as the main export category. This makes Indian listed pharma issuers a sector research universe, not a confirmed company assignment.
- Ajanta Pharma's current official site describes sales in 34+ countries and its FY2025-26 annual-report subsidiary list does not identify a Tajikistan subsidiary. Historical 1995 plant project alone does not establish current Ajanta exports or link to HS30049099 / other HS30 lines. Sources: https://www.ajantapharma.com/ and https://www.ajantapharma.com/assets/frontend/images/investors/files/annual_results/1781758151_AjantaPharma-AR-2025-26.pdf.
- KEC, BHEL, Kalpataru and Tata Power country-level projects do not prove exporter identity for HS85030010 generator parts, HS73082011 towers or other HS8 lines. No shipment, invoice, importer, consignee or exporter identifiers exist in the four workbooks.
- Exact listed issuer-to-HS8 shipment attribution remains NOT_ESTABLISHED. No issuer revenue, order book, margin, GCR ranking or stock signal is assigned.

## 7. Acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Four Library files found | PASS | Exact country-named files |
| Import value/quantity pairing | PASS | 5/5 exact HS strings |
| Export value/quantity pairing | PASS | 641/641 exact HS strings |
| Import strict numeric HS8 | PASS | 5/5 |
| Export strict numeric HS8 | PARTIAL | 609/641; 32 non8 strings |
| Export blank descriptions | PARTIAL | 3 blank descriptions |
| Export blank quantity units | PARTIAL | 2 whitespace-only blanks |
| Import full-FY coverage | PARTIAL | Four FY25-26 monthly columns only; five HS rows; eight FY months absent |
| Export FY25-26 coverage | PASS | 12 FY25-26 monthly columns present |
| Official export aggregate cross-check | PASS | Workbook USD58.120273m vs official rounded USD58.12m |
| Official import aggregate cross-check | PARTIAL | Four-month subtotal USD0.791819m rounds to official full-year USD0.79m, but 8 months absent |
| Source filter/query receipt | UNKNOWN | Not in files/context |
| Extraction timestamp | UNKNOWN | Not in files/context |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| Listed issuer exact-HS8 link | NOT_ESTABLISHED | Country project references only; no shipment identifiers |
| Country FULL_PASS / GCR rank | NOT_AUTHORIZED | Import coverage incomplete; export non8/description/unit exceptions; source vintage unknown |

## 8. Next actions
1. Obtain complete FY2025-26 Tajikistan import value/quantity extracts with all 12 months and full product rows; do not infer missing months as zero.
2. Obtain the official DGCIS/TIA filter/query receipt, extraction timestamp and effective HS mapping vintage for all four workbooks.
3. Retain 32 non8 export strings unchanged; resolve only against an official source correction. Resolve three blank descriptions and two blank units from source evidence.
4. Search official issuer disclosures for Tajikistan-specific executed shipments/contracts before assigning any HS30 or industrial machinery values to Ajanta, other pharma issuers, KEC, BHEL, Kalpataru or Tata Power.
5. Continue the next fixed-63 NOT_INVENTORIED member after fresh GitHub and Library preflight.

## 9. Integrity and constraints
- SHA-256 values computed from exact raw Library workbook bytes. No rows edited, no HS padding, fuzzy joins, parent-code substitutions, unit conversions or heterogeneous-unit aggregation.
- ₹0 spend; free official sources only; no external contact; no production integration or workflow dispatch.
- Fixed 63-country cohort unchanged. UNKNOWN is neither PASS nor FAIL. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
