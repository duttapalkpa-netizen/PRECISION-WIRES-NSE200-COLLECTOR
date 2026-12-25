# Research Verification 76 — Part 2 / GCR Continuation 382
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 bilateral India trade inventory; Ecuador (ECU); FY2025-26; research-only; ₹0; no production integration.

## 1. Continuity / duplicate prevention
- Reused current Ledger, GCR Master Priority Queue, Historical Task Registry, fixed-63 manifest and C372-C381 evidence. No accepted PASS pair QA rerun.
- Fixed-63 cohort remains 63 rows / 63 unique country codes.
- Ecuador was still NOT_INVENTORIED in the manifest. Four FY2025-26 Library workbooks were located under /Ecuador/IMPORT_HS8 and /Ecuador/EXPORT_HS8.

## 2. Four raw Library workbooks
Each workbook has one Data sheet; all four identify ECUADOR.
| Direction / measure | Workbook | Rows | SHA-256 |
|---|---|---:|---|
| Import Value | ECUADOR_IMPORT_VALUE_INR_USD_2025-26.xlsx | 108 | bdfc0e9b7aa7b1860f52683c2ef635b5923cd456060c54bd58dc9dc07ff13a8b |
| Import Quantity | ECUADOR_IMPORT_QUANTITY_QTY_2025-26.xlsx | 108 | a53f5773a917b9a3bc6eb0f6d4d1ff22f88d8668d6b5bcba3529856fb4ab0c1f |
| Export Value | ECUADOR_EXPORT_VALUE_INR_USD_2025-26.xlsx | 1,976 | 5ac6cc988add1f0a82a1644ad8f1b40f5eb9a1fd9b38aa0bc17906d49bfbcbf9 |
| Export Quantity | ECUADOR_EXPORT_QUANTITY_QTY_2025-26.xlsx | 1,976 | 5bd0d3e3fc58bcff68879445a1fd7fca4b543c025954e898a8363c9a727bcc32 |

## 3. Exact-key pairing and strict-HS8 QA
- Import Value 108 rows / 108 unique HS strings; Quantity 108 / 108; exact intersection 108; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Export Value 1,976 / 1,976 unique; Quantity 1,976 / 1,976; exact intersection 1,976; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Strict numeric 8-digit codes: Import 102/108 (6 non-8-digit); Export 1,955/1,976 (21 non-8-digit).
- Blank HS descriptions: 0 in all four files. Blank Unit Name: Import Quantity 0; Export Quantity 2.
- No code padding, fuzzy joins, parent-code substitution, unit conversion or heterogeneous quantity aggregation.
Decision: Import and Export pairing PASS; strict-HS8 PARTIAL.

## 4. FY2025-26 strict-HS8 annual USD leaders
Annual USD = sum of 12 monthly USD columns; only exact numeric 8-digit HS strings included. Descriptive bilateral trade values only.
### India imports from Ecuador
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 44034200 | Teak | 73,778,707 |
| 18010000 | Cocoa beans, whole/broken, raw/roasted | 17,666,345 |
| 44072200 | Virola, Imbuia and Balsa | 15,624,136 |
| 76020010 | Aluminium scrap | 6,767,222 |
| 15111000 | Crude palm oil and fractions | 2,311,429 |
| 72042190 | Other stainless-steel waste and scrap | 1,804,835 |
| 74040012 | Copper scrap | 1,581,166 |
| 85491100 | Waste and scrap of lead-acid accumulators | 1,256,842 |
| 78020010 | Lead scrap | 1,222,176 |
| 78020090 | Other lead scrap | 662,652 |

### India exports to Ecuador
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 87032291 | Passenger motor cars, spark ignition 1,000–1,500 cc | 47,385,861 |
| 76012020 | Alloyed aluminium billets | 36,824,512 |
| 76052100 | Aluminium alloy wire, max cross-section >7 mm | 24,217,418 |
| 87089900 | Other motor-vehicle parts/accessories | 21,762,405 |
| 30049099 | Other medicines put up for retail sale | 20,975,346 |
| 87112029 | Motorcycles >75cc and <=250cc | 16,552,590 |
| 38089299 | Other fungicides | 12,384,172 |
| 84073410 | Spark-ignition engines for motor cars | 9,945,945 |
| 85437092 | Solar-energy-based equipment/gadgets | 8,832,786 |
| 69072100 | Ceramic tiles, water absorption <=0.5% | 8,322,127 |

## 5. Workbook coverage / source-vintage gate
- Sum of all monthly USD cells in the workbook: Import USD 126,737,707; Export USD 447,421,393. These are workbook arithmetic totals, not independently certified national totals.
- MEA / Embassy of India public brief reports bilateral trade USD 668.53m in FY2024-25 and states that crude-oil imports from Ecuador occupied more than 50% of bilateral trade by value in the last two FYs. The Library import workbook's top 10 contains teak, cocoa, balsa, scrap metals and palm oil, but no crude-oil leader. The period is not identical and official TIA/DGCIS filter receipts, extraction timestamp and mapping vintage are not present. Treat as a coverage / vintage reconciliation gate; do not infer zero crude oil, impute missing rows, or compare country ranks until resolved.
- MEA bilateral profile identifies the major product families: India exports vehicles, iron/steel, plastics, pharmaceuticals, aluminium, rubber and chemicals; imports include mineral fuels, wood, cocoa, coffee/tea/spices, hides, aluminium and zinc. This supports broad category direction but not this workbook's FY-specific completeness.

## 6. Listed issuer evidence — country presence, not HS8 attribution
- MEA's India-Ecuador bilateral brief lists Indian companies operating in Ecuador, including Tech Mahindra, TCS, Cipla, MSN Laboratories, UPL, Sharda Cropchem, Hero MotoCorp, Bajaj Auto, Mahindra and TVS Ecuador / TVS Motor-related presence, and Sonalika International Tractors.
- This establishes reported country-level operating presence for named firms / groups. It does not allocate the Library HS8 lines to any company, confirm customs exporter/importer identity, quantify country revenue or margin exposure, or prove executed shipments for the FY2025-26 rows.
- Country-level listed issuer presence can be tagged DISCLOSED_COUNTRY_PRESENCE (issuer by issuer only after exact listed-parent identity is verified); HS8 product-to-issuer mapping remains NOT_ESTABLISHED. Do not allocate passenger cars to a specific OEM, medicines to Cipla/MSN, motorcycles to Bajaj/Hero/TVS, fungicides to UPL/Sharda, or aluminium to any issuer solely from resemblance.
- No issuer materiality score, country rank, composite Global Capital Rotation score or stock signal is produced.

## 7. Acceptance, next work and invariants
- ECU advances from NOT_INVENTORIED to FILES_FOUND_PAIRING_PASS; Import and Export pair PASS; strict-HS8 PARTIAL; source/filter receipt, extraction timestamp and effective mapping vintage UNKNOWN; crude-oil/full-period coverage reconciliation OPEN; issuer country presence evidence available but HS8 issuer linkage NOT_ESTABLISHED; market panel UNKNOWN.
- Next: (1) obtain official TIA/DGCIS filter/export receipts, extraction timestamp and effective mapping vintage; (2) reconcile crude-oil and full bilateral flow coverage without imputation; (3) issuer-specific official customer, shipment, contract or country revenue disclosures for listed companies named by MEA; (4) continue next NOT_INVENTORIED fixed-63 country.
- Fixed cohort denominator 63 unchanged. ₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion or forced ranking. UNKNOWN is neither PASS nor FAIL.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No production integration or trade trigger.
