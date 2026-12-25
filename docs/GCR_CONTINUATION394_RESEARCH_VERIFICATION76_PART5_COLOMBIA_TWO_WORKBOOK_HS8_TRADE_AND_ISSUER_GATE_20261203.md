# GCR Continuation 394 — Research Verification 76 Part 5 / Colombia two-workbook HS8 trade and listed-issuer product gate
Date: 2026-12-03 (Asia/Kolkata)
Country: Colombia (COL)
Period label: FY2025-26

## 1. Preflight and duplicate prevention
- Reopened the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 HS8 trade manifest.
- Prior Colombia Q2-2026 national BOP portfolio asset/liability work C151/C152/C162/C248 remains BLOCKED / NOT PASS: no Q2 observations/raw export bytes/hash or same-vintage bridge. Its known SUAMECA 502/dashboard timeout route is closed for identical retries. This work is a separate HS8 merchandise trade overlay; no BOP route was retried, no portfolio proxy substituted and no IMF panel/cohort rebuilt.
- Fixed-63 manifest had COL as NOT_INVENTORIED for trade overlay. Found two workbooks in /Trade Data/COLOMBIA, one direction-specific Import and one Export. This C394 is the first trade overlay audit for COL.
- No previously accepted country trade pair QA was repeated. No production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0 or workflows changed.

## 2. Library files and raw-byte integrity
| Direction | File | Main sheet rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Export | COLOMBIA_EXPORT_HS8.xlsx | 2,852 | 597,539 | a50c5379e76b6ea67ed37ebdfc044375254663ce55da9046b27398fdfd273911 |
| Import | COLOMBIA_IMPORT_HS8.xlsx | 230 | 48,627 | 5f5f58c2429f21fc23e6885043b9729fe4375c9ed736453db678e86d887f1378 |

Each workbook contains one combined monthly Value/Quantity sheet plus an AUDIT sheet.

## 3. Internal value/quantity merge QA
- Export: 2,852 HS rows; value and quantity serial numbers align 2,852/2,852; HS descriptions match 2,852/2,852; country label COLOMBIA on all rows; no duplicate HS strings; all 2,852 HS codes are exactly eight numeric characters. AUDIT tab independently states Value rows 2,852, Quantity rows 2,852, Merged rows 2,852, HS Code length 8 digits (normalized).
- Import: 230 HS rows; value and quantity serial numbers align 230/230; HS descriptions match 230/230; country label COLOMBIA on all rows; no duplicate HS strings; all 230 HS codes are exactly eight numeric characters. AUDIT tab states Value rows 230, Quantity rows 230, Merged rows 230, HS Code length 8 digits (normalized).
- Blank Unit Name: Export 3 rows (HS68021000 tiles/cubes; HS99930010 samples; HS99930090 special transactions); Import 1 row (HS99930010 samples). No units were inferred. No heterogeneous quantity-unit aggregation.
- These are already-merged files, not four separate value/quantity files. The exact in-row value/quantity serial and description consistency checks PASS; this is not a separate-file join claim.

## 4. FY2025-26 monthly USD totals and official reconciliation
- Import sum across 12 monthly USD columns: USD2,902,755,565 (USD2.903bn).
- Export sum across 12 monthly USD columns: USD1,805,720,440 (USD1.806bn).
- Combined: USD4,708,476,005 (USD4.708bn).
- Embassy of India, Bogota reports FY2025-26 exports USD1.8bn, imports USD2.9bn and total bilateral trade USD4.7bn. The workbook sums reconcile to these rounded official figures. Source: https://www.eoibogota.gov.in/page/india-colombia/.
- This aggregate check does not supply the DGCIS query/filter receipt, extraction timestamp or effective HS mapping vintage; those remain UNKNOWN.

## 5. Major import product concentrations (India imports from Colombia)
| HS8 | Product | FY2025-26 USD | Share of import |
|---|---|---:|---:|
| 27090010 | Crude petroleum | 1,565,615,565 | 53.94% |
| 71081290 | Unwrought gold, other forms | 805,597,174 | 27.75% |
| 26169010 | Gold ores and concentrates | 147,412,919 | 5.08% |
| 27011920 | Steam coal | 131,137,076 | 4.52% |
| 27040090 | Other coal coke | 80,504,741 | 2.77% |
| 15111000 | Crude palm oil | 42,755,211 | 1.47% |
| 74040012 | Copper scrap | 39,141,561 | 1.35% |
| 76020010 | Aluminium scrap | 23,716,907 | 0.82% |
| 87041090 | Off-highway dumpers | 10,122,482 | 0.35% |
| 44034200 | Teak | 7,855,495 | 0.27% |

Crude petroleum alone is 53.94% of the import workbook. Gold (HS71081290) plus gold ores (HS26169010) is USD953.010m, about 32.83%. These are product concentration observations, not importer identity or listed-company revenue attribution.

## 6. Major export product concentrations (India exports to Colombia)
| HS8 | Product | FY2025-26 USD | Share of export |
|---|---|---:|---:|
| 87112029 | Motorcycles, 75–250cc | 493,906,260 | 27.35% |
| 87032291 | Passenger cars, 1,000–1,500cc | 131,907,409 | 7.30% |
| 87141090 | Motorcycle parts/accessories | 65,209,993 | 3.61% |
| 30049099 | Other retail medicines | 50,557,157 | 2.80% |
| 87113020 | Motorcycles, 250–500cc | 50,075,578 | 2.77% |
| 52094200 | Denim | 37,200,018 | 2.06% |
| 69072100 | Ceramic tiles, water absorption ≤0.5% | 32,653,574 | 1.81% |
| 87112019 | Scooters, 75–250cc | 32,575,348 | 1.80% |
| 52052310 | Grey cotton yarn | 23,611,402 | 1.31% |
| 52052210 | Grey cotton yarn | 19,570,225 | 1.08% |
| 30049049 | Other anticancer drugs | 17,115,905 | 0.95% |
| 29420090 | Other organic compounds | 15,980,778 | 0.89% |
| 52051210 | Grey cotton yarn | 15,646,172 | 0.87% |
| 52114200 | Denim of mixed cotton fabrics | 15,513,085 | 0.86% |
| 87032120 | Three-wheelers, up to 1,000cc | 14,673,986 | 0.81% |

The three largest motorcycle HS8 lines (87112029, 87113020, 87112019) total USD576.557m, about 31.93% of export value; motorcycle parts add USD65.210m. Passenger cars HS87032291 add USD131.907m.

## 7. Listed Indian issuer / product / country evidence
Positive country-product evidence:
- Hero MotoCorp Ltd: its FY2024-25 annual report lists Colombia among the two countries with manufacturing operations and reports 66% YoY growth in Colombia with launches including Hunk 160R 4V and Xpulse 200 4V. This is direct listed issuer–Colombia–motorcycle market evidence, but not proof that the workbook's HS87112029 rows are Hero-origin shipments. Source: https://www.heromotocorp.com/content/dam/hero-aem-website/in/en-in/company-section/investors/annual-report/annual-reports/2024-2025/hero_motocorp_ir_2024_25_c2c_v3.pdf.
- Bajaj Auto Ltd: official annual-report material states it grew market share in Colombia; FY2026 management discussion also includes Colombia among export-growth contributors for commercial vehicles. This verifies country-market relevance, not exact shipment allocation to HS87112029/87141090. Sources: https://investors.bajajauto.com/management-discussion-analysis/ and https://investors.bajajauto.com/ar26/management-discussion-analysis/.
- TVS Motor Company Ltd: official FY2024-25 annual report lists Colombia among top export destinations; FY2025-26 materials confirm an Apache RTR 310 launch in Colombia. This supports a listed issuer–country–motorcycle product link, but not a shipment allocation to HS87113020 or another workbook line. Sources: https://www.tvsmotor.com/api/InvestorDownloadData?ItemId=028dbc7f-4e01-447b-b709-54c73667469f and https://www.tvsmotor.com/ar-25-26/key-events-of-fy-2025-26.html.
- No named Indian listed refiner/importer was identified for HS27090010 crude oil or HS71081290 gold from the workbook. No importer names or bills of entry are present.
- Acceptance status: COUNTRY_PRODUCT_LINK_VERIFIED for Hero MotoCorp, Bajaj Auto and TVS Motor in motorcycles; EXACT_HS8_SHIPMENT_ISSUER_ATTRIBUTION NOT_ESTABLISHED. Do not assign the full HS8 value to any one issuer.

## 8. Separate Colombia BOP workstream remains blocked
- Prior C248 official BanRep portfolio-series scope work remains BLOCKED / NOT PASS: quarterly portfolio asset/liability series metadata was identified but exact Q2-2026 observations, raw export bytes/hash, sign bridge and vintage were not captured. C394 merchandise trade overlay does not close this BOP gate. Do not retry the known SUAMECA 502/dashboard timeout route.

## 9. Acceptance matrix and remaining gates
| Gate | Result |
|---|---|
| Two Library workbooks found | PASS |
| In-row value/quantity serial alignment | PASS 2,852/2,852 Export; 230/230 Import |
| In-row description/country consistency | PASS |
| Duplicate HS strings | 0 both directions |
| Strict numeric HS8 | PASS 2,852/2,852 Export; 230/230 Import |
| Blank Unit Name | PARTIAL; 3 Export / 1 Import |
| Monthly coverage | 12 month columns in both workbooks |
| Official aggregate cross-check | PASS to rounded Embassy FY25-26 totals |
| Source filter/query receipt | UNKNOWN |
| Extraction timestamp | UNKNOWN |
| Effective HS mapping vintage | UNKNOWN |
| Listed issuer-country-product relevance | VERIFIED for Hero/Bajaj/TVS motorcycles |
| Exact issuer-to-HS8 shipment allocation | NOT_ESTABLISHED |
| Colombia Q2-2026 BOP A/L gate | BLOCKED / NOT PASS (separate C248 work) |
| Country FULL_PASS / GCR rank / stock signal | NOT_AUTHORIZED |

## 10. Next actions
1. Obtain the official DGCIS/TIA filter/export receipt, extraction timestamp and effective HS mapping vintage for both workbooks.
2. Resolve the four blank Unit Name values only from source records; preserve source data unchanged until evidence arrives.
3. Seek public company filing/contract or named shipment evidence to allocate Colombia HS87112029/87113020/87141090 among Hero, Bajaj, TVS or other issuers. Until then, retain only country-product relevance labels.
4. Continue next fixed-63 NOT_INVENTORIED member after fresh preflight; do not repeat the blocked Colombia BOP route.

## 11. Integrity and constraints
- Raw SHA-256 computed from exact Library workbook bytes. No row edits, code padding, fuzzy matching, unit conversion or fabricated company attribution.
- ₹0 spend; no paid APIs; no external contact; no production integration or workflow dispatch.
- Fixed-63 cohort and production invariants unchanged. UNKNOWN is neither PASS nor FAIL.
