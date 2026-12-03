# Research Verification 76 — Part 3 / GCR Continuation 386
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 bilateral India trade inventory; Guinea (GIN); FY2025-26; research-only; ₹0; no production integration.

## 1. Continuity / duplicate-prevention preflight
- Reopened current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 manifest; reused C380-C385 accepted results without repeating their PASS QA.
- Guinea (GIN) remained NOT_INVENTORIED. Four FY2025-26 Library workbooks were found under /Guinea/IMPORT_HS8 and /Guinea/EXPORT_HS8.

## 2. Four raw Library workbooks
Each workbook has one Data sheet; all four identify GUINEA.
| Direction / measure | Workbook | Rows | SHA-256 |
|---|---|---:|---|
| Import Value | Guinea_IMPORT_Value_INR_USD_FY2025-26.xlsx | 30 | 08c4d08e1be7d1b13e0187a78f039ba3ebb168617df4ed51ba3f63d223e36dac |
| Import Quantity | Guinea_IMPORT_Quantity_FY2025-26.xlsx | 30 | 604189416f9df1f995e11193752a28051f9a02f10d7c5e3c110c2c648e7780c0 |
| Export Value | Guinea_EXPORT_Value_INR_USD_FY2025-26.xlsx | 2,675 | 2f73e9b9240d385e4c1d5643e55a47ff47db76cd59ea8f5bcf0b1d25c03a92da |
| Export Quantity | Guinea_EXPORT_Quantity_FY2025-26.xlsx | 2,675 | 8719354b92bd9864514b9c3d606b55cbae7cd843071fc86915d21b2d25b32c5f |

## 3. Exact-key pairing and strict-HS8 QA
- Import Value 30 rows / 30 unique HS strings; Quantity 30 / 30; exact intersection 30; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Export Value 2,675 / 2,675 unique; Quantity 2,675 / 2,675; exact intersection 2,675; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Strict numeric 8-digit codes: Import 29/30 (1 non-8-digit); Export 2,563/2,675 (112 non-8-digit).
- Blank HS descriptions: 0 in all four files. Blank Unit Name: Import Quantity 0; Export Quantity 0.
- No code padding, fuzzy joins, parent-code substitution, unit conversion or heterogeneous quantity aggregation.
Decision: Import and Export pairing PASS; strict-HS8 PARTIAL in both directions.

## 4. FY2025-26 strict-HS8 annual USD leaders
Annual USD = sum of the 12 monthly USD columns; only exact numeric 8-digit HS strings included.
### India imports from Guinea
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 71081290 | Other unwrought gold forms | 833,779,372 |
| 26060010 | Bauxite, natural, not calcined | 470,076,004 |
| 78019920 | Unrefined lead, NES | 9,224,961 |
| 15111000 | Crude palm oil | 5,789,901 |
| 12079990 | Other oil seeds and oleaginous fruits | 4,586,576 |
| 52010024 | Foreign cotton, staple length 30mm and above | 4,176,263 |
| 18010000 | Cocoa beans, raw or roasted | 2,987,149 |
| 44089090 | Other wood sheets | 983,510 |
| 76011010 | Non-alloy aluminium ingots | 642,253 |
| 76012010 | Alloyed aluminium ingots | 523,836 |

### India exports to Guinea
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 10063019 | Other parboiled rice | 383,691,811 |
| 87112029 | Motorcycles >75cc and <=250cc | 152,723,532 |
| 86021000 | Diesel-electric locomotives | 73,418,483 |
| 52085290 | Other woven cotton fabrics | 14,667,696 |
| 39232990 | Other plastic sacks/bags | 12,129,068 |
| 87141090 | Motorcycle parts/accessories | 10,896,278 |
| 30049099 | Other retail medicines | 9,558,317 |
| 69072100 | Ceramic tiles, water absorption <=0.5% | 8,700,049 |
| 21011120 | Unflavoured instant coffee | 8,314,663 |
| 19053100 | Sweet biscuits | 7,856,204 |

## 5. Non-HS8 exceptions and official aggregate reconciliation
- Workbook annual USD totals: Import USD 1,472,079,032; Export USD 941,932,872; combined USD 2,414,011,904.
- Strict-HS8 totals: Import USD 1,333,549,811; Export USD 932,412,461.
- Non-8-digit rows: Import USD 138,529,221 (one row, HS string 8013100, cashew nuts in shell); Export USD 9,520,411 (112 rows). Do not pad the cashew HS code or include it in strict-HS8 rank.
- Embassy of India, Conakry official bilateral page reports FY2025-26 exports USD941.93m, imports USD1,472.08m, total USD2,414.01m (Department of Commerce source). Library totals match rounded figures within USD1,000 in each direction. Strong aggregate corroboration.
- Embassy describes India's major imports from Guinea as gold, aluminium, pearls/stones/jewellery, cashew, scrap metals and coffee; exports include non-basmati rice, two/three-wheelers, engineering goods, pharmaceuticals, textiles, transport equipment, iron/steel and construction equipment. This supports the broad HS8 leaders. Official aggregate validation does not prove exact TIA/DGCIS source filter, extraction timestamp or mapping revision; those remain NOT_CAPTURED.

## 6. Listed Indian issuer / product-country linkage — material positive finding
- Ashapura Minechem Limited (NSE: ASHAPURMIN; BSE: 527001) is a listed Indian issuer with a direct Guinea bauxite business. Its SEBI/stock-exchange investor note says its Guinea business mines and exports bauxite and iron ore through wholly owned overseas subsidiary Ashapura Holdings FZE; it established Guinea presence in 2016 through Ashapura Guinea Resources SARL and holds bauxite concessions at Houda and Boffa (active) and Fako (in development).
- The same investor note reports 3.37 million metric tonnes of Guinea bauxite exported in FY2024-25 and 2.05 MMT in Q1 FY2025-26; Guinea business turnover ₹1,841.99 crore and EBITDA ₹323.82 crore in FY2024-25; Q1 FY2025-26 turnover ₹1,111.86 crore and EBITDA ₹158.46 crore. This is direct, disclosed listed-issuer / Guinea / bauxite product exposure, not an inference from product similarity.
- India imported HS26060010 Guinea bauxite worth USD470.076m in the Library FY2025-26 file. However, the issuer note says China is the largest buyer of Guinea bauxite and does not identify India as the destination of Ashapura's shipments. Therefore: issuer-to-Guinea-bauxite link VERIFIED; exact issuer-to-India HS26060010 shipment/counterparty linkage NOT_ESTABLISHED. Do not attribute the USD470.076m India import total or any share of it to Ashapura.
- India imported HS71081290 unwrought gold worth USD833.779m. Embassy confirms gold as a major import from Guinea, and WITS/UN Comtrade 2025 confirms India as a leading importer of Guinea HS7108 gold. No listed Indian gold importer/refiner is identified by the reviewed sources; issuer mapping remains NOT_ESTABLISHED.
- Other Guinea investors named by Embassy include private companies; they are not presumed listed. No issuer assignment to rice, motorcycles, locomotives, medicines, or other export lines without shipment/customer/contract/country revenue evidence.
- No country score/rank/composite or stock signal is produced. This is the first direct listed issuer–country–product operational exposure identified in this continuation batch; still distinguish it from a verified India-bound shipment.

## 7. Acceptance, next work and invariants
- GIN advances from NOT_INVENTORIED to FILES_FOUND_PAIRING_PASS; Import/Export pair PASS; strict-HS8 PARTIAL both directions; workbook totals strongly match Embassy/Department of Commerce FY2025-26 figures; source filter receipt/timestamp/mapping vintage UNKNOWN.
- Ashapura Minechem Guinea bauxite operations and production/export volumes: VERIFIED_LISTED_ISSUER_PRODUCT_COUNTRY_LINK. Ashapura shipment destination into India / attribution to India's HS26060010 import total: NOT_ESTABLISHED. Gold HS8 issuer link: NOT_ESTABLISHED. Market panel UNKNOWN.
- Next: (1) obtain official TIA/DGCIS filter/export receipts, extraction timestamp and effective mapping vintage; (2) preserve 7-digit cashew exception; (3) seek Ashapura shipment destination / bill-of-entry / customer evidence before linking its production to India imports; (4) seek gold importer identity through official named-counterparty evidence; (5) continue next NOT_INVENTORIED fixed-63 country.
- Fixed cohort denominator 63 unchanged. ₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion or forced ranking. UNKNOWN is neither PASS nor FAIL.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No production integration or trade trigger.
