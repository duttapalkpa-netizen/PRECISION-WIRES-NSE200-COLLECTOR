# Research Verification 76 — Part 3 / GCR Continuation 385
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 bilateral India trade inventory; Belarus (BLR); FY2025-26; research-only; ₹0; no production integration.

## 1. Continuity / duplicate-prevention preflight
- Reopened current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 manifest; reused C380-C384 results without repeating accepted PASS pair QA.
- Belarus (BLR) was still NOT_INVENTORIED. Four FY2025-26 Library workbooks were located under /Belarus/IMPORT_HS8 and /Belarus/EXPORT_HS8.

## 2. Four raw Library workbooks
Each workbook has one Data sheet; all four identify BELARUS.
| Direction / measure | Workbook | Rows | SHA-256 |
|---|---|---:|---|
| Import Value | Belarus_IMPORT_Value_INR_USD_2025-26.xlsx | 105 | ac24d5eb54d6e1c43ea0b82b8f62c378587d72e15bb6f450f79be460860601d0 |
| Import Quantity | Belarus_IMPORT_Quantity_2025-26.xlsx | 105 | 5534eb5ca631713c79a45c15c9bc76d02fa98fde11fed4d3efd9ce8b81a5b7bd |
| Export Value | Belarus_EXPORT_Value_INR_USD_2025-26.xlsx | 765 | 9783f3c8c5a0eac820793ae8fc8e84da3e462ca049d97d4533417342d83fa2c4 |
| Export Quantity | Belarus_EXPORT_Quantity_2025-26.xlsx | 765 | d5e51839e1e9e0d9470cab12631689b7d30ff9067acdc78129e875fd599c7eb6 |

## 3. Exact-key pairing and strict-HS8 QA
- Import Value 105 rows / 105 unique HS strings; Quantity 105 / 105; exact intersection 105; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Export Value 765 / 765 unique; Quantity 765 / 765; exact intersection 765; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Strict numeric 8-digit codes: Import 105/105; Export 750/765 (15 non-8-digit).
- Blank HS descriptions: 0 in all four files. Blank Unit Name: Import Quantity 0; Export Quantity 0.
- No code padding, fuzzy joins, parent-code substitution, unit conversion or heterogeneous quantity aggregation.
Decision: Import and Export pairing PASS; import strict-HS8 PASS; export strict-HS8 PARTIAL.

## 4. FY2025-26 annual USD product leaders
The four Belarus workbooks have one annual FY2025-26 USD value field per HS row (not monthly columns). Only exact numeric 8-digit HS strings are included in strict-HS8 rankings.
### India imports from Belarus
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 44071100 | Pine (Pinus spp.) | 16,033,120 |
| 88073010 | Parts of aeroplanes/helicopters | 11,944,264 |
| 53012900 | Other flax | 10,019,623 |
| 31042000 | Potassium chloride | 3,116,247 |
| 88073020 | Parts of unmanned aircraft | 2,870,745 |
| 90312000 | Test benches | 1,098,790 |
| 11090000 | Wheat gluten, whether or not dried | 727,141 |
| 85301010 | Railway equipment | 698,441 |
| 90318000 | Other measuring/checking instruments | 624,595 |
| 85423100 | Digital monolithic integrated circuits | 496,547 |

### India exports to Belarus
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 30049099 | Other retail medicines | 9,942,062 |
| 30049067 | Ketorolac, nimesulide, nabumetone and nefopam | 2,647,600 |
| 84682010 | Gas-operated welding/cutting machines | 1,884,291 |
| 29242990 | Other cyclic amides and derivatives/salts | 1,776,683 |
| 51052910 | Wool tops | 1,533,790 |
| 30049049 | Other anticancer drugs | 1,443,037 |
| 84602930 | Centreless grinders | 1,393,315 |
| 30049029 | Other anthelmintic/antiamoebic/antiprotozoal/antifungal drugs | 1,248,768 |
| 29420090 | Other organic compounds | 1,108,772 |
| 29333990 | Other compounds containing unfused pyridine ring | 1,096,005 |

## 5. Seven-digit exception and aggregate reconciliation
- Workbook annual USD totals: Import USD 52,228,178; Export USD 71,788,919; combined USD 124,017,097.
- Strict-HS8 totals: Import USD 52,228,178; Export USD 59,328,249. Non-8-digit export rows total USD 12,460,670.
- Largest non-8-digit row is HS string 3049900, description "OTHER", USD 10,921,019. It is retained as an unclassified non-8-digit exception; no padding or product inference.
- Embassy of India, Minsk's Trade and Economic Relations page reports FY2025-26 India imports from Belarus USD52.23m, exports USD71.79m and total USD124.02m (Department of Commerce source). The Library totals match the rounded official figures to within USD1,000 in each direction. Strong aggregate cross-check, not proof of TIA/DGCIS source-filter receipt or mapping vintage.
- Embassy identifies Belarus as an important source of potash fertilizers and lists imports including fertilizers/potassium chloride, flax, vehicle parts, glass fibres and other goods; listed export families include medicines/pharmaceuticals, rice, tea/coffee, marine products, machinery and chemicals. Broad categories corroborate current HS leaders, but no detailed HS8 mapping receipt is supplied.
- Source/filter receipt, extraction timestamp and effective HS mapping revision remain NOT_CAPTURED. Vintage status UNKNOWN.

## 6. Listed issuer / country project exposure
- Embassy of India, Minsk reports BHEL supplied and installed equipment and machinery for Grodno Power Project II under a Government of India credit line contract worth USD55.5m; project commissioned in June 2013. This is a documented historic country-level project link for listed Bharat Heavy Electricals Limited (BHEL), not a current HS8 customs shipment link.
- No evidence in the four workbooks or official Embassy page assigns pine, aircraft/helicopter parts, flax, potassium chloride, unmanned-aircraft parts, or pharmaceutical HS8 exports to a named listed Indian counterparty. Do not infer HAL, BHEL, fertilizer producers/importers, pharma issuers, or textile companies from product similarity alone.
- Country-level BHEL project exposure: VERIFIED_HISTORICAL_PROJECT. Current country-specific revenue, contract backlog, HS8 exporter/importer identity, product allocation and materiality: NOT_ESTABLISHED.
- No issuer materiality score, country rank, composite Global Capital Rotation score or stock signal is produced.

## 7. Acceptance, next work and invariants
- BLR advances from NOT_INVENTORIED to FILES_FOUND_PAIRING_PASS; Import and Export pair PASS; Import strict-HS8 PASS; Export strict-HS8 PARTIAL; aggregate workbook totals match Embassy/Department of Commerce FY2025-26 rounded figures; source/filter receipt and mapping vintage UNKNOWN; historic BHEL project verified, HS8 issuer mapping NOT_ESTABLISHED; market panel UNKNOWN.
- Next: (1) obtain official TIA/DGCIS filter/export receipts, extraction timestamp and effective mapping vintage; (2) resolve 15 non-8-digit export codes, especially 3049900 USD10.921m, only from official classification evidence; (3) obtain issuer-specific shipment/customer/contract/country-revenue evidence before product-to-company allocation; (4) continue next NOT_INVENTORIED fixed-63 country.
- Fixed cohort denominator 63 unchanged. ₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion or forced ranking. UNKNOWN is neither PASS nor FAIL.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No production integration or trade trigger.
