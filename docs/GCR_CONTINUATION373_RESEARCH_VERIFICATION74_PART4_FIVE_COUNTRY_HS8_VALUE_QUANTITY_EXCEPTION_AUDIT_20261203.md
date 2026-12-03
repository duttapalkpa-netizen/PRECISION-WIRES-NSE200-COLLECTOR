# Research Verification 74 — Part 4: Five-country HS8 Value–Quantity exception audit
Date: 2026-12-03 (Asia/Kolkata)
Decision: EXCEPTION AUDIT COMPLETE FOR FIVE COUNTRIES; underlying pair gates remain PARTIAL / FAIL / NOT_ACCEPTED. No mapping, country rank, issuer score or stock signal promoted.

## 1. Preflight and duplicate prevention
- Re-read current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, Part-3 C372 report, and 63-row trade inventory manifest before starting.
- Fixed cohort remains 63 unique country codes; Part-4 changes no membership or denominator.
- Reused accepted work for Peru C353/C363, Uruguay C360, Serbia C361 and Nigeria C362. These are not re-run.
- Scope is limited to the five unresolved Part-3 countries CHN, IDN, THA, VNM and PHL. Reopened only their original four FY2025-26 source workbooks each (Import Value/Quantity, Export Value/Quantity). No additional data or user upload appeared in Library search.
- The separate Philippines file `Philippines_IMPORT_QTY_FY2025-26_HS8_VALIDATED.xlsx` was compared to `Philippines_IMPORT_HS8_Quantity_FY2025-26.xlsx`; extracted content is byte-for-byte identical (107,784 characters each). It is a duplicate alias, not an independent corrected dataset, and does not resolve the discrepancy.

## 2. Reconciliation method
- Strict exact HS Code string join, separately for Import and Export; no leading-zero padding, truncation, fuzzy match, parent-code substitution or description-based reassignment.
- Compare row counts, unique HS code sets, strict 8-digit counts, duplicates, shared-code descriptions, country labels, blank HS codes, blank descriptions, blank units and quantity-only codes.
- Quantity totals in the exception register are simple sums of monthly quantity columns within each source row, and remain in the row's original Unit Name. No cross-unit sum, conversion, or economic interpretation is applied.
- Original rows and unmatched records are retained. A quantity-only code is not assumed to have zero value; it means only that the code is absent from the paired Value workbook.

## 3. Country-by-country audit results

| Country | Direction | Value rows / Quantity rows | Quantity-only HS codes | Description mismatch | Other issue | Decision |
|---|---|---:|---:|---:|---|---|
| China | Import | 701 / 997 | 296 | 0 | Value country labels CHINA + CHINA P RP; Quantity label CHINA P RP; 1 blank Quantity unit | FAIL / NOT_ACCEPTED |
| China | Export | 813 / 997 | 184 | 0 | 1 blank Quantity unit | FAIL / NOT_ACCEPTED |
| Indonesia | Import | 876 / 997 | 121 | 0 | 1 blank Quantity unit | FAIL / NOT_ACCEPTED |
| Indonesia | Export | 831 / 997 | 166 | 0 | Value labels INDONESIA + INDONES; Quantity label INDONESIA; 1 blank Quantity unit | FAIL / NOT_ACCEPTED |
| Thailand | Import | 636 / 997 | 361 | 0 | 5 blank Quantity descriptions | FAIL / NOT_ACCEPTED |
| Thailand | Export | 674 / 996 | 322 | 0 | 4 blank Quantity descriptions | FAIL / NOT_ACCEPTED |
| Vietnam | Import | 676 / 997 | 321 | 0 | 6 blank Quantity descriptions; 1 blank Quantity unit; source label VIETNAM SOC REP | FAIL / NOT_ACCEPTED |
| Vietnam | Export | 670 / 996 | 326 | 0 | 8 blank Quantity descriptions; source label VIETNAM SOC REP | FAIL / NOT_ACCEPTED |
| Philippines | Import | 905 / 908 | 3 | 1 | Value country blank on HS 35069999; 2 blank Quantity units | PARTIAL / NOT_ACCEPTED |
| Philippines | Export | 857 raw (856 keyed) / 997 | 141 | 0 | 1 blank Value HS-code row; 2 blank Quantity units | FAIL / NOT_ACCEPTED |

- Across the five countries, strict exact-join Quantity-only codes total 2,241 (China 480; Indonesia 287; Thailand 683; Vietnam 647; Philippines 144). These are exception counts, not proof of zero-value trade.
- No duplicate HS codes were found in the keyed Value or Quantity rows of these ten directional pairs.
- No shared-code description mismatch was found for CHN, IDN, THA or VNM. Philippines Import has exactly one: HS 35069999. Value description `OTHR PRPD GLUES AND OTHR ADHS`; Quantity description `OTHR PRPD GLUES AND OTHR ADHSVS NES`. Do not auto-correct.
- Philippines Import's three quantity-only codes are 84162000, 12071090 and 33069000. Their original descriptions, units and raw quantity sums are in the exception register.
- Philippines Export Value has one raw row with blank HS Code; it is excluded from the strict keyed join and retained in the exception register.

## 4. HS8 structure and source quality
- Strict 8-digit counts (unique codes): CHN Import 687/983 Value/Quantity; Export 776/957. IDN Import 846/964; Export 815/979. THA Import 624/975; Export 644/949. VNM Import 661/976; Export 641/952. PHL Import 894/897; Export 821/957.
- These ratios are structural diagnostics only. They do not authorize mapping or indicate that non-8-digit codes can be normalized.
- Country-label variants are explicitly retained: CHINA / CHINA P RP; INDONESIA / INDONES; VIETNAM SOC REP. They are not silently normalized.
- Unit labels remain heterogeneous (KGS, KG, NOS, SQM, CBM, MTR, MTS, TON, PRS, LTR, CTM, CRT, THD, etc.). Case variants and blank units are not merged or guessed.
- TIA/DGCIS filter receipts, extraction timestamps, original source URL/filter parameter, and approved mapping-vintage proof were not found in the inspected raw workbook metadata. These remain provenance/vintage blockers.
- No HS8 mapping or row reconciliation gate is promoted to PASS by this audit.

## 5. Evidence artifacts and read-back
- Detailed exception register (one row per quantity-only code plus row-level anomalies): `docs/evidence/trade_overlay/2026Q2_C372_FIVE_COUNTRY_HS8_PAIR_EXCEPTIONS_20261203.csv`.
- Updated fixed-63 inventory (63 rows, same cohort): `docs/evidence/trade_overlay/2026Q2_fixed63_hs8_trade_inventory_20261203.csv`.
- The exception register includes original HS code, original description, country label, unit, unconverted row-level quantity sum for quantity-only entries, source filenames and disposition. No source data overwritten.
- Part-4 report is recorded as GCR Continuation 373. The manifest marks only these five countries `EXCEPTION_AUDITED_PARTIAL`; their pair statuses remain FAIL/PARTIAL. Other country rows are unchanged.

## 6. What this does and does not establish
- It establishes exactly which raw HS-code rows are absent from the paired Value files and identifies country-label, description, blank-code, blank-unit and blank-description anomalies in this five-country batch.
- It does not establish that absent Value rows are zero, prove the cause (filter cap, extraction parameter, source suppression or another cause), or permit synthetic value imputation.
- It does not identify any listed company as a verified buyer/supplier in these countries. C372's prior product-value leaders remain descriptive only.
- The comparable fixed-63 matrix, issuer materiality, synchronized market panel and 40/25/20/10/5 research-only composite remain NOT_CERTIFIED / NOT_COMPUTED. No stock signal.

## 7. Next unfinished work only
1. Obtain source-side TIA Filter Parameter/export receipts or fresh official source extracts for these five countries; do not assume the reason for Quantity-only rows.
2. Reconcile the five countries only when new source evidence arrives; retain all current exception rows.
3. Inspect SAU/ZAF/NPL/LKA combined workbook structures; reconcile KAZ missing/duplicate import files; search alternate MYS aliases.
4. Continue the remaining fixed-cohort Library inventory and provenance gates; do not rerun any accepted PASS work.
5. Only after comparable trade evidence, link country-product exposures to Indian listed issuers using official filings/contracts/shipments and disclosed materiality; synchronized market/event outcomes follow after that.
- Fixed 63 cohort, ₹0/free-official-source policy, national BOP validation, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A-E and IPO-PLX V2.0 remain unchanged. No workflow dispatch or production integration. UNKNOWN is neither PASS nor FAIL.
