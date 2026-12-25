# Research Verification 75 — Part 2: Malaysia Four-File HS8 Reconciliation and Kazakhstan Import Gap Audit
Date: 2026-12-03 (Asia/Kolkata)
Scope: fixed 63-country research-only trade overlay; FY2025-26; ₹0; no production integration.

## 1. Mandatory continuity and duplicate prevention
- Reopened the current Master Continuity & Acceptance Ledger (pre-task blob d97e855b68404337443c20f200ba7e3bd4dd2d22), GCR Master Priority Queue (pre-task blob 4ef8bd9245ceaf6dc59de4e7e5893aa5c478f7f0), Historical Task Registry (blob 607941634846ea980807f176c811cbfb1b06be85), RV75 Part-1 report, and fixed-63 manifest.
- Reused C372/C373 and the RV75 Part-1 SAU/ZAF/NPL/LKA audit results. No accepted PASS work rerun.
- Fixed cohort remains 63 rows / 63 unique country codes. No membership or denominator change.

## 2. Malaysia (MYS) Library alias recovery and four-file audit
- Exact Library folder paths /MALAYSIA, /Malaysia and /MYS returned no items; this is a path-resolution issue, not evidence that Malaysia files are absent.
- Semantic Library search located all four FY2025-26 workbooks:
  1. MALAYSIA_IMPORT_VALUE_INR_USD_FY2025-26.xlsx
  2. MALAYSIA_IMPORT_QUANTITY_FY2025-26.xlsx
  3. MALAYSIA_EXPORT_VALUE_INR_USD_FY2025-26.xlsx
  4. MALAYSIA_EXPORT_QUANTITY_FY2025-26.xlsx
- Original files were materialized and audited by exact HS Code string keys. No code padding, fuzzy mapping, parent-code substitution or unit conversion.
### Import pair
- Value rows 3,224; Quantity rows 3,224; keyed unique codes 3,224 each; matched 3,224; Value-only 0; Quantity-only 0.
- Duplicate HS codes: 0 in both files. Description mismatches: 0. Country-label mismatches: 0.
- Non-8-digit codes: 24 in Value and 24 in Quantity.
### Export pair
- Value rows 5,475; Quantity rows 5,475; keyed unique codes 5,475 each; matched 5,475; Value-only 0; Quantity-only 0.
- Duplicate HS codes: 0 in both files. Description mismatches: 0. Country-label mismatches: 0.
- Non-8-digit codes: 283 in Value and 283 in Quantity.
- Decision: value/quantity pair alignment PASS for both directions; strict HS8 completeness PARTIAL. Source/filter receipts, extraction timestamps and effective mapping vintage NOT_CAPTURED. MYS must not receive FULL_PASS.

## 3. Malaysia descriptive product leaders — strictly 8-digit HS only
Annual USD values are the sum of the 12 monthly USD columns in the existing FY2025-26 workbooks. These are bilateral India–Malaysia descriptive trade values, not issuer exposure or stock signals. Only exactly 8-digit numeric HS codes are included in this list; heterogeneous quantity units are not summed.

### India imports from Malaysia — highest annual USD values
| HS8 | Product description | FY2025-26 USD |
|---|---|---:|
| 15111000 | Crude palm oil and fractions | 2,948,330,881 |
| 27090010 | Petroleum crude | 578,049,562 |
| 85423100 | Monolithic integrated circuits — digital | 514,620,378 |
| 84715000 | Digital processing units | 387,890,780 |
| 70071900 | Other toughened/tempered safety glass | 332,893,980 |
| 40051000 | Rubber compounded with carbon black/silica | 317,453,790 |
| 76012010 | Alloyed aluminium ingots | 228,091,073 |
| 74081990 | Copper wire, cross-section ≤6 mm | 227,443,768 |
| 84733010 | Parts/accessories of microprocessors | 205,695,792 |
| 84111200 | Turbo-jets, thrust >25 kN | 203,314,440 |

### India exports to Malaysia — highest annual USD values
| HS8 | Product description | FY2025-26 USD |
|---|---|---:|
| 84111200 | Turbo-jets, thrust >25 kN | 444,367,740 |
| 27101961 | Distillate oil | 363,079,357 |
| 27101944 | Automotive diesel fuel, IS 1460 | 315,422,362 |
| 27101920 | Aviation turbine fuel | 246,997,341 |
| 27101939 | Aviation turbine fuel, kerosene type | 229,180,902 |
| 76011010 | Non-alloyed aluminium ingots | 197,635,535 |
| 27101959 | Grade HV | 155,131,105 |
| 71131911 | Jewellery parts | 143,873,487 |
| 29024300 | P-xylene | 142,133,104 |
| 27101241 | Motor gasoline, IS 2796 | 130,268,983 |

- One raw Malaysia export value leader outside the strict 8-digit set (HS code 2023000) was excluded from the strict-HS8 list rather than padded or silently normalized.
- Product leaders are source-workbook descriptive rankings only. They do not establish Indian listed-company sourcing, revenue sensitivity, margins, market share, supplier identity, or equity materiality. Issuer mapping remains a separate evidence gate.

## 4. Kazakhstan (KAZ) Import Quantity duplicate-content check and missing Value gate
- Reopened /KAZAKHSTAN recursively. Import folder contains two Import Quantity workbooks and no Import Value workbook; Export Value and Export Quantity workbooks are present.
- Compared the two Import Quantity workbooks programmatically. Both contain one Data sheet, 113 rows × 17 columns, and all cell values are identical.
- Raw file sizes differ (16,541 vs 16,542 bytes) and SHA-256 differs:
  - IMPORT_HS8_QUANTITY_2025-26_2026-12-01_051505.xlsx: 92f673ca1c5bc72e44465cd8840c81b6ff4a6fca155c1f5d76d45b82773b81ee
  - IMPORT_HS8_QUANTITY_2025-26_DUPLICATE_2026-12-01_051457.xlsx: c5bea1c6ed7450d51a544e69601e6e9045f42d7d352122c072c14c047922f462
- This is cell-content identity, not byte-for-byte identity. Do not count the second file as independent evidence. KAZ Import Value remains NOT_FOUND in its country folder and no distinct matching workbook surfaced in the bounded Library search.
- Decision: KAZ remains BLOCKED_MISSING_IMPORT_VALUE; no imputation or inferred zero.

## 5. Acceptance, next work and invariants
- MYS advanced from NOT_FOUND_AT_CHECKED_PATH to FILES_FOUND_PATH_ALIAS_UNRESOLVED; both Value/Quantity pair gates PASS, strict HS8 remains PARTIAL (24 import / 283 export non-8-digit codes), provenance/vintage UNKNOWN.
- KAZ duplicate-content finding recorded; Import Value gap remains open.
- 63-country comparable matrix remains PARTIAL / NOT_CERTIFIED. No country composite, rank or 1–5 session edge is authorized. Issuer materiality and synchronized NSE/sector/FX/commodity/VIX/final FPI-DII panel remain NOT_CAPTURED.
- Next unfinished work: (1) identify Malaysia source receipts, DGCIS mapping vintage and Indian listed-company issuer transmission for its strict-HS8 leaders; (2) locate an official KAZ Import Value source/export receipt; (3) continue country inventory and country-level source-vintage gates; (4) issuer/market overlay only after country-product gates.
- Report: docs/GCR_CONTINUATION375_RESEARCH_VERIFICATION75_PART2_MALAYSIA_KAZAKHSTAN_TRADE_PAIR_AUDIT_20261203.md.
- Updated fixed-63 manifest: docs/evidence/trade_overlay/2026Q2_fixed63_hs8_trade_inventory_20261203.csv; commit 9db3c830eba961c5ba2e47ad1365e6b3b8a20d1c.
- ₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion, cross-unit quantity aggregation or forced ranking. Fixed cohort, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
