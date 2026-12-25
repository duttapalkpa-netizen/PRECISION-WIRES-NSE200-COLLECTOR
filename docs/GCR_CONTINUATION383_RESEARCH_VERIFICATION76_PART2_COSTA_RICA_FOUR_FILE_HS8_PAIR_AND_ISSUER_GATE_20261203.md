# Research Verification 76 — Part 2 / GCR Continuation 383
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 bilateral India trade inventory; Costa Rica (CRI); FY2025-26; research-only; ₹0; no production integration.

## 1. Continuity / duplicate prevention
- Reused current Ledger, GCR Master Priority Queue, Historical Task Registry, fixed-63 manifest and C372-C382 reports. No accepted PASS pair QA rerun.
- Fixed-63 cohort remains 63 rows / 63 unique country codes.
- Costa Rica (CRI) remained NOT_INVENTORIED. Four FY2025-26 Library workbooks located under /Costa Rica/IMPORT_HS8 and /Costa Rica/EXPORT_HS8.

## 2. Four raw Library workbooks
Each workbook has one Data sheet; all four identify COSTA RICA.
| Direction / measure | Workbook | Rows | SHA-256 |
|---|---|---:|---|
| Import Value | Costa_Rica_IMPORT_HS8_Value_INR_USD.xlsx | 136 | dd6f2959c1f4b94171b90fc243e83bdde9281bf6ed953666cda24d17d94cb72d |
| Import Quantity | Costa_Rica_IMPORT_HS8_Quantity.xlsx | 136 | 4812e17d2bba7de5e0d168a9adc26a4839973ed70189f15d3b08dc230b58804c |
| Export Value | Costa_Rica_EXPORT_HS8_Value_INR_USD.xlsx | 1,364 | 57c720acaf99f044edf9da9ad746675fd7aa3159da7fa7cc19350a5e70133cab |
| Export Quantity | Costa_Rica_EXPORT_HS8_Quantity.xlsx | 1,364 | fae49f38f88e9d0a8f73a770db0d38f39f2273eab95924ce19d4842f5fe40ffe |

## 3. Exact-key pairing and strict-HS8 QA
- Import Value 136 rows / 136 unique HS strings; Quantity 136 / 136; exact intersection 136; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Export Value 1,364 / 1,364 unique; Quantity 1,364 / 1,364; exact intersection 1,364; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Strict numeric 8-digit codes: Import 135/136 (1 non-8-digit); Export 1,341/1,364 (23 non-8-digit).
- Blank HS descriptions: 0 in all four files. Blank Unit Name: Import Quantity 0; Export Quantity 2.
- No code padding, fuzzy joins, parent-code substitution, unit conversion or heterogeneous quantity aggregation.
Decision: Import and Export pairing PASS; strict-HS8 PARTIAL.

## 4. FY2025-26 strict-HS8 annual USD leaders
Annual USD = sum of the 12 monthly USD columns; only exact numeric 8-digit HS strings included.
### India imports from Costa Rica
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 84733010 | Parts and accessories of microprocessors | 54,338,384 |
| 72044900 | Other waste and scrap | 40,786,047 |
| 44034200 | Teak | 14,144,955 |
| 15111000 | Crude palm oil and fractions | 4,693,397 |
| 76020010 | Aluminium scrap | 4,349,161 |
| 90189099 | Other surgical instruments and appliances | 4,331,688 |
| 47071000 | Waste/scrap of unbleached kraft/corrugated paper | 4,046,206 |
| 74040012 | Copper scrap | 2,554,583 |
| 47079000 | Other unsorted waste and scrap | 2,140,695 |
| 90183990 | Other medical instruments | 1,346,609 |

### India exports to Costa Rica
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 87032291 | Passenger motor cars, spark ignition 1,000–1,500 cc | 50,898,544 |
| 87032191 | Passenger motor cars, spark ignition <=1,000 cc | 19,480,541 |
| 38089260 | Fungicide products specified in supplementary note | 17,258,190 |
| 30049099 | Other medicines put up for retail sale | 10,779,652 |
| 87112029 | Motorcycles >75cc and <=250cc | 9,912,003 |
| 38089299 | Other fungicides | 8,038,324 |
| 29393000 | Caffeine and its salts | 5,720,284 |
| 87113020 | Motorcycles >250cc and <=500cc | 5,543,586 |
| 30049079 | Other antihypertensive drugs | 5,347,508 |
| 87112019 | Scooters >75cc and <=250cc | 4,999,157 |

## 5. Full-year total cross-check and source-vintage gate
- Sum of all monthly USD cells in the Library workbooks: Import USD 141,431,957; Export USD 250,064,269; combined USD 391,496,226.
- Press Information Bureau / Department of Commerce release dated 07 July 2026 states bilateral merchandise trade with Costa Rica was approximately USD 391m in FY2025-26. The workbook arithmetic combined total USD 391.496m is consistent with this rounded official figure; this is a strong aggregate cross-check, not a substitute for TIA/DGCIS extraction receipts or mapping-vintage proof.
- MEA 2023 bilateral brief describes imports from Costa Rica including wood, integrated circuits/microassemblies, pulp/paper waste, iron/steel, nuts and coffee; exports include chemicals, pharmaceuticals, medical instruments, organic chemicals, rubber and plastics. Invest India 2021-22 report previously identified teak and microprocessor parts as notable imports, consistent in category with the current FY25-26 leaders.
- Source/filter receipts, exact extraction timestamp and effective HS mapping revision remain NOT_CAPTURED. Keep vintage status UNKNOWN.

## 6. Listed issuer / country presence evidence
- MEA bilateral brief reports Indian company operations in Costa Rica: Infosys, L&T Infotech, Wipro, WNS, CSS Corp and Gravita; it also reports UPL established a Costa Rica unit as its regional HQ for Central and Latin America.
- These are country-level operating-presence disclosures. They do not prove the HS84733010, teak, scrap, vehicle, fungicide or medicine lines were shipped by any named issuer or quantify issuer revenue/margin sensitivity.
- No specific listed Indian exporter/importer is assigned to an HS8 line without named counterparty, executed shipment, contract or country/product revenue disclosure. Country presence only; HS8 issuer link NOT_ESTABLISHED.
- No country score/rank/composite or stock signal is produced.

## 7. Acceptance, next work and invariants
- CRI advances from NOT_INVENTORIED to FILES_FOUND_PAIRING_PASS; Import and Export pair PASS; strict-HS8 PARTIAL; workbook combined USD total corroborates rounded PIB FY2025-26 bilateral trade; source/filter receipt and mapping vintage UNKNOWN; country-level company presence disclosed, HS8 issuer attribution NOT_ESTABLISHED; market panel UNKNOWN.
- Next: (1) official TIA/DGCIS filter/export receipts, extraction timestamp and effective mapping vintage; (2) issuer-specific shipment/customer/contract/product revenue disclosures for Costa Rica; (3) continue next NOT_INVENTORIED fixed-63 country; (4) after country and issuer gates, assemble comparable product-issuer exposure matrix.
- Fixed cohort denominator 63 unchanged. ₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion or forced ranking. UNKNOWN is neither PASS nor FAIL.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No production integration or trade trigger.
