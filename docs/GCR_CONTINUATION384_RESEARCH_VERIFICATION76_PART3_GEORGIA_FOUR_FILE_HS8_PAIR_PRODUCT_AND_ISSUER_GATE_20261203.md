# Research Verification 76 — Part 3 / GCR Continuation 384
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 bilateral India trade inventory; Georgia (GEO); FY2025-26; research-only; ₹0; no production integration.

## 1. Continuity / duplicate-prevention preflight
- Reopened latest Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, Fixed-63 Manifest, and C383 Costa Rica report before selecting work.
- Reused accepted C380-C383 results; no PASS work rerun.
- Georgia was NOT_INVENTORIED in the latest 63-row / 63-unique-country manifest. Four FY2025-26 Library workbooks were found under /Georgia/IMPORT_HS8 and /Georgia/EXPORT_HS8.

## 2. Four raw Library workbooks
Each workbook has one Data sheet; all four country labels are GEORGIA.
| Direction / measure | Workbook | Rows | SHA-256 |
|---|---|---:|---|
| Import Value | GEORGIA_IMPORT_VALUE_INR_USD.xlsx | 92 | 5e30e7450185583f596b327685b3b9a20e87a8200c811e8cc7c56f089b0913c3 |
| Import Quantity | GEORGIA_IMPORT_QUANTITY_QTY.xlsx | 92 | d5dccbeeffab2d0228f989801aae4f30cb13c1224a694ce74e479669012bc444 |
| Export Value | GEORGIA_EXPORT_VALUE_INR_USD.xlsx | 1,658 | 622442d0d800d4b40016c7391f70f6ede3d666ce6c6ffe56d68b13163c2554a9 |
| Export Quantity | GEORGIA_EXPORT_QUANTITY_QTY.xlsx | 1,658 | 5899dfbd05796f82f6d54a4a181f74179db513d8dd56811e1869e8a308fed460 |

## 3. Exact-key pairing and strict-HS8 QA
- Import Value 92 rows / 92 unique HS strings; Quantity 92 / 92; exact intersection 92; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Export Value 1,658 / 1,658 unique; Quantity 1,658 / 1,658; exact intersection 1,658; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Strict numeric 8-digit codes: Import 90/92 (2 non-8-digit); Export 1,573/1,658 (85 non-8-digit).
- Blank HS descriptions: 0 in all four files. Blank Unit Name: Import Quantity 0; Export Quantity 0.
- No code padding, fuzzy joins, parent-code substitution, unit conversion or heterogeneous quantity aggregation.
Decision: Import and Export pairing PASS; strict-HS8 PARTIAL.

## 4. FY2025-26 strict-HS8 annual USD leaders
Annual USD = sum of the 12 monthly USD columns; only exact numeric 8-digit HS strings included.
### India imports from Georgia
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 31021090 | Other urea | 32,355,672 |
| 31021010 | Fertilizer-grade urea | 31,705,429 |
| 31023000 | Ammonium nitrate | 6,074,279 |
| 78019920 | Unrefined lead, NES | 3,443,631 |
| 26131000 | Roasted molybdenum ores and concentrates | 2,367,256 |
| 28012000 | Iodine | 1,955,480 |
| 74040012 | Copper scrap | 1,357,918 |
| 76020010 | Aluminium scrap | 1,157,416 |
| 72042190 | Stainless-steel waste and scrap | 1,133,748 |
| 27101971 | Base oil | 929,779 |

### India exports to Georgia
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 73051121 | Longitudinally submerged-arc-welded iron/steel pipes for oil or gas | 101,526,787 |
| 24012010 | Flue-cured Virginia tobacco, partly/wholly stemmed | 12,546,517 |
| 30049099 | Other retail medicines | 11,367,832 |
| 21069099 | Other food preparations | 5,531,692 |
| 84501100 | Fully automatic washing machines, <=10kg | 5,513,811 |
| 10063012 | Parboiled basmati rice | 5,455,955 |
| 76141000 | Stranded wire/cables with steel core | 4,451,451 |
| 20089999 | Other prepared/preserved fruits | 4,319,066 |
| 84295900 | Other mechanical shovels/excavators/loaders | 4,062,115 |
| 21011120 | Unflavoured instant coffee | 3,539,833 |

## 5. Seven-digit HS exception / coverage and aggregate reconciliation
- Workbook arithmetic annual USD totals across all rows: Import USD 87,021,751; Export USD 345,178,729; combined USD 432,200,480.
- Strict-HS8 totals only: Import USD 86,774,887; Export USD 265,334,703.
- Non-8-digit rows account for Import USD 246,864 and Export USD 79,844,026. A material export line is HS string 2023000 (7 digits), frozen boneless bovine meat, USD 70,224,014. It is not padded or inserted into strict-HS8 ranking; retained in an explicit exception bucket.
- MEA July 2026 bilateral brief figures, as relayed in the October 2026 summary sourced to that brief, report FY2025-26 India exports USD345.18m, imports USD87.03m, total USD432.21m. Library totals differ by only about USD1.3k exports and USD8.2k imports from those rounded figures; combined workbook USD432.200m is consistent with rounded official USD432.21m. This is a strong aggregate cross-check, not proof of HS8 source-filter receipt or mapping vintage.
- MEA March 2025 brief lists broad exports (meat, rice, tobacco, medicines, polyacetals) and imports (aluminium scrap, petroleum coke, copper scrap, unwrought lead); it is older and not used as the FY25-26 source-vintage certificate.
- Source/filter receipt, exact extraction timestamp and effective HS mapping revision remain NOT_CAPTURED. Keep vintage status UNKNOWN.

## 6. Listed issuer / strategic country exposure gate
- MEA identifies Indian investments in Georgia of about USD769m in steel, infrastructure, agriculture and services, naming Tata Power, Geo Steel and Jindal Petroleum. It also states KEC International Limited won a March 2022 tender for 103 km overhead transmission lines in Georgia.
- KEC International is a listed Indian issuer with a documented country-level infrastructure project/tender link. This does not establish KEC as exporter of HS73051121 steel pipes, nor connect the 103 km transmission-line project to the listed trade products.
- Tata Power and the other named investors represent country-level investor evidence only; no HS8 customs shipment, named buyer/seller, product allocation or country-specific revenue/materiality is established for them from the reviewed sources.
- No listed company is assigned to urea, ammonium nitrate, lead, molybdenum, welded steel pipes, tobacco or medicines solely by product resemblance. HS8 product-to-issuer linkage remains NOT_ESTABLISHED.
- No issuer materiality score, country rank, composite Global Capital Rotation score or stock signal is produced.

## 7. Acceptance, next work and invariants
- GEO advances from NOT_INVENTORIED to FILES_FOUND_PAIRING_PASS; Import and Export pair PASS; strict-HS8 PARTIAL; workbook aggregate strongly corroborated by MEA FY2025-26 figures; source/filter receipt and mapping vintage UNKNOWN; KEC country-level infrastructure project evidence VERIFIED, HS8 issuer mapping NOT_ESTABLISHED; market panel UNKNOWN.
- Next: (1) obtain official TIA/DGCIS filter/export receipts, extraction timestamp and effective mapping vintage; (2) preserve 7-digit HS exceptions, especially the frozen bovine meat line, pending official classification correction/evidence; (3) seek issuer-specific shipment/customer/contract/country-revenue disclosure before any product-to-company allocation; (4) continue next NOT_INVENTORIED fixed-63 country.
- Fixed cohort denominator 63 unchanged. ₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion or forced ranking. UNKNOWN is neither PASS nor FAIL.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No production integration or trade trigger.
