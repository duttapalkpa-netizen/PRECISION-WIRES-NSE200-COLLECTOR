# Research Verification 75 — Part 3: Poland Four-File FY2025-26 Trade Pair and HS8 Audit
Date: 2026-12-03 (Asia/Kolkata)
Scope: immutable 63-country cohort; Poland (POL); FY2025-26; research-only; ₹0; no production integration.

## 1. Mandatory continuity preflight
- Reopened current GitHub Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, RV75 Part-1 and Part-2 reports, and fixed-63 manifest.
- Reused all earlier PASS work; did not rerun Malaysia pairing or Kazakhstan duplicate-content check.
- Fixed cohort remains 63 unique country codes. This Part-3 country selection came from the manifest's NOT_INVENTORIED set.

## 2. Poland Library evidence recovery
Library semantic search located all four FY2025-26 workbooks:
1. POLAND_IMPORT_HS8_VALUE_INR_USD_FY2025-26.xlsx
2. POLAND_IMPORT_HS8_QUANTITY_FY2025-26.xlsx
3. POLAND_EXPORT_HS8_VALUE_INR_USD_FY2025-26.xlsx
4. POLAND_EXPORT_HS8_QUANTITY_FY2025-26.xlsx
Files were materialized and inspected as original workbooks. All contain a Data sheet.

## 3. Exact HS-code pair audit
No code padding, fuzzy matching, parent-code substitution, unit conversion, or inferred values.

### Import Value vs Quantity
- Value: 1,938 rows, 1,938 unique keyed codes, 32 non-8-digit codes, no blank HS code, no duplicate HS code, no blank description; Country Name POLAND on all 1,938 rows.
- Quantity: 1,938 rows, 1,938 unique keyed codes, 32 non-8-digit codes, no blank HS code, no duplicate HS code, no blank description; one blank Unit Name; Country Name POLAND on all 1,938 rows.
- Exact matched HS codes: 1,938; Value-only 0; Quantity-only 0; shared-code description mismatches 0; country-label mismatches 0.
- Decision: Import Value/Quantity pair alignment PASS; strict HS8 completeness PARTIAL (32 source codes outside exactly 8 numeric digits).

### Export Value vs Quantity
- Value: 3,451 rows, 3,451 unique keyed codes, 109 non-8-digit codes, no blank HS code, no duplicate HS code, no blank description; Country Name POLAND on all 3,451 rows.
- Quantity: 3,451 rows, 3,451 unique keyed codes, 109 non-8-digit codes, no blank HS code, no duplicate HS code, no blank description; one blank Unit Name; Country Name POLAND on all 3,451 rows.
- Exact matched HS codes: 3,451; Value-only 0; Quantity-only 0; shared-code description mismatches 0; country-label mismatches 0.
- Decision: Export Value/Quantity pair alignment PASS; strict HS8 completeness PARTIAL (109 source codes outside exactly 8 numeric digits).

### Raw workbook SHA-256
- Import Value: 790efd2b53fd8b67a216eef60632daab38fe68a935bae7f2e67ed7a61c734e94
- Import Quantity: da235dea4c8fd47e908c9f2973924a01ce5be71152220e681034890e016ac76f
- Export Value: e1100a4547c817652e64bec2de5a7b1bd568e91429e861c5c5cfcc8151c9288b
- Export Quantity: b4a293850107b494207daf33c922cb981ce69a8458bd6902edf9ab1b36cc8407

## 4. Poland strict-HS8 product leaders
Method: sum the 12 monthly USD columns in the existing FY2025-26 Value workbook; retain only rows whose raw HS Code is exactly eight numeric digits. These are bilateral descriptive trade values. They are not Indian issuer exposure, market share, margin, supplier identity, or equity materiality.

### India imports from Poland — top 10
| HS8 | Product description | FY2025-26 USD |
|---|---|---:|
| 27040090 | Other cokes of coal | 239,988,386 |
| 35022000 | Milk albumin, including concentrates of whey proteins | 62,600,315 |
| 84111200 | Turbo-jets, thrust >25 kN | 56,994,689 |
| 76061200 | Rectangular aluminium alloy plates/sheets | 52,455,329 |
| 72044900 | Other waste and scrap | 48,576,941 |
| 40021990 | Other synthetic rubber | 37,440,095 |
| 74040022 | Brass scrap | 29,761,780 |
| 85451900 | Other electrodes | 26,052,382 |
| 90181300 | Magnetic resonance imaging apparatus | 21,788,046 |
| 85389000 | Other parts of heading 8538 | 17,718,491 |

### India exports to Poland — top 10
| HS8 | Product description | FY2025-26 USD |
|---|---|---:|
| 61091000 | T-shirts of cotton | 70,255,420 |
| 69072100 | Ceramic tiles, water absorption ≤0.5% | 65,423,794 |
| 30049099 | Other medicines put up for retail sale | 64,848,633 |
| 68022390 | Other worked granite | 50,264,079 |
| 21011120 | Instant coffee, not flavoured | 41,212,345 |
| 90011000 | Optical fibres, bundles and cables | 40,505,254 |
| 40117000 | Tyres for agricultural/forestry vehicles and machines | 37,265,993 |
| 72107000 | Flat-rolled products painted/varnished/coated with plastics | 34,680,752 |
| 87089900 | Other motor vehicle parts/accessories | 31,029,190 |
| 84111200 | Turbo-jets, thrust >25 kN | 28,143,209 |

## 5. Acceptance and unresolved gates
- Poland (POL) advances from NOT_INVENTORIED to FILES_FOUND_PATH_ALIAS_UNRESOLVED.
- Import and Export Value/Quantity pair alignment: PASS.
- Strict HS8 completeness: PARTIAL; 32 Import and 109 Export non-8-digit source codes retained as exceptions; no normalization.
- Both Quantity files contain one blank Unit Name; preserve as exception.
- Official source/filter receipts, extraction timestamps, effective mapping vintage, and issuer-level source/contract/supply evidence remain NOT_CAPTURED. No FULL_PASS, issuer materiality PASS, or stock signal.
- The 63-country comparable matrix remains PARTIAL / NOT_CERTIFIED. No 40/25/20/10/5 composite, country ranking, or 1–5 session edge is authorized until source-vintage and issuer/market gates are complete.
- Next unfinished work: continue from the remaining NOT_INVENTORIED cohort countries; then provenance/vintage gates and issuer evidence only after country/product acceptance. Do not reopen Poland pair QA unless source files change or new official receipts/vintage evidence arrives.

## 6. GitHub records and invariants
- Report: docs/GCR_CONTINUATION376_RESEARCH_VERIFICATION75_PART3_POLAND_FOUR_FILE_HS8_PAIR_AND_PRODUCT_AUDIT_20261203.md.
- Updated manifest: docs/evidence/trade_overlay/2026Q2_fixed63_hs8_trade_inventory_20261203.csv; commit ff5a14b14209e5e86592d64f12fa57824e7f1108.
- ₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion, cross-unit quantity aggregation or forced ranking.
- Fixed 63-country cohort, national BOP, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
