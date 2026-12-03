# GCR Continuation 435 — Research Verification 79 Part 2
## Peru FY2026-27 Code-Level Exception Matrix
Date: 2026-12-03

### 1. Scope and method
- Re-fetched current Master Continuity Ledger, Master Priority Queue, Historical Task Registry and C434 report before work.
- Reused Library files:
  - PERU_IMPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx
  - PERU_IMPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx
  - PERU_EXPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx
  - PERU_EXPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx
  - PERU_NANDINA_10D_TO_8D_CROSSWALK_AND_FY2025-26_MAPPING_QA.xlsx
- Normalized HS code strings to eight digits by zero-padding omitted leading zeros only. Compared India import data only with DGFT Notification 24/2026-27 Schedule-I Annexure-I; compared India export data only with Notification 26/2026-27 Schedule-II Annexure-II.
- Matched only exact normalized eight-digit code equality. No fuzzy description joins and no old-parent value redistribution.

### 2. Pair-key QA
| Dataset pair | Value rows | Quantity rows | Unique keys each | Intersection | Duplicate keys | Result |
|---|---:|---:|---:|---:|---:|---|
| Import Value vs Import Quantity | 136 | 136 | 136 | 136 | 0 | PASS |
| Export Value vs Export Quantity | 2,240 | 2,240 | 2,240 | 2,240 | 0 | PASS |

All 14 affected code rows have blank HS Description cells in the bilateral source files. Labels below are taken from DGFT notification descriptions, not from the source workbook's missing description fields.

### 3. Import Schedule-I exceptions — 5 matches
Source: DGFT Notification 24/2026-27, dated 22-Jul-2026, Schedule-I Import Policy, Annexure-I. Policy shown as Free in the notification.

| Current HS8 | Legacy/deleted parent | Notification description | FY26-27 Apr-Sep value USD | Quantity / unit |
|---|---|---|---:|---:|
| 08104020 | 08104000 | Blueberries | 5,420,695 | 755,216 KGS |
| 08119092 | 08119090 | Other — blueberries | 13,632 | 5,000 KGS |
| 08119099 | 08119090 | Other — other | 92,058 | 63,010 KGS |
| 13021939 | 13021919 / 13021920 / 13021930 | Extracts — other | 10,782 | 2,000 KGS |
| 84219990 | 84219900 | Other parts of filtering/purifying machinery | 4,006 | 1 NOS |
Total matched import value: USD 5,541,173 (six months).

### 4. Export Schedule-II exceptions — 9 matches
Source: DGFT Notification 26/2026-27, dated 27-Jul-2026, Schedule-II Export Policy, Annexure-II. Codes 13021921, 13021925 and 13021939 are Free subject to Chapter Policy Conditions 2 and 3; the other matched codes are shown Free.

| Current HS8 | Legacy/deleted parent | Notification description | FY26-27 Apr-Sep value USD | Quantity / unit |
|---|---|---|---:|---:|
| 13021921 | 13021919 / 13021920 / 13021930 | Extracts of Withania somnifera | 15,117 | 200 KGS |
| 13021925 | 13021919 / 13021920 / 13021930 | Extracts of Emblica officinalis | 154,153 | 5,600 KGS |
| 13021939 | 13021919 / 13021920 / 13021930 | Extracts — other | 3,634 | 425 KGS |
| 29242999 | 29242990 | Other — other | 137,035 | 4,224 KGS |
| 29333999 | 29333990 | Pyridine derivatives — other | 405,658 | 6,112 KGS |
| 39232999 | 39232990 | Other plastic sacks/bags — other | 284,299 | 94,843 KGS |
| 84159090 | 84159000 | Other parts of air-conditioning machines | 29,170 | 1,133 KGS |
| 84219910 | 84219900 | Parts — other | 10,735 | 24 NOS |
| 84219990 | 84219900 | Other | 329,369 | 87,597 NOS |
Total matched export value: USD 1,369,170 (six months).

### 5. Cross-direction and description-only observations
- There are 14 directional matches, representing 12 distinct HS8 codes because 13021939 and 84219990 appear in both directions.
- The six Import Schedule-I Annexure-II description-revision codes (29171970, 29333700, 73051119, 73051219, 73051919, 73061919) have zero exact matches in all four FY26-27 bilateral files.
- Import Schedule-I and Export Schedule-II are direction-specific controls; policy status must not be transferred from one schedule to the other.
- Six-month value sums are USD values recorded in the source files. Quantity totals remain in their original units; KGS and NOS are never combined.

### 6. Research significance
- Identifies which observed bilateral HS8 rows fall under codes restructured by the 2026 policy notifications.
- Preserves legacy-parent to new-child lineage for future historical comparison and prevents silent mixing of old parent codes with new child codes.
- Highlights high-value observation 08104020 (USD 5.421m import value) for blueberry trade monitoring, but this is not issuer materiality or an investment signal.
- These results are a classification-risk/exception watchlist, not evidence that every historical shipment was reclassified or that values should be redistributed among new children.

### 7. Hard limitations and acceptance
- The four data files are India-side bilateral ITC(HS) HS8 extracts with Country Name PERU; they are not Peru-reporter national 10-digit customs files.
- Peru Arancel 2022 10D→NANDINA8 crosswalk remains a separate nomenclature. Official India ITCHS8↔Peru NANDINA8/10D concordance was not found; exact HS8 overlap is diagnostic only.
- All 14 matched source rows have blank HS Description fields; notification labels are not substitutes for missing source descriptions.
- No official DGCIS FY2026-27 mapping file/version/effective-date proof or Peru-specific TIA extraction receipt/filter/timestamp/hash was obtained.
- No issuer-specific importer/exporter allocation, procurement/shipment evidence, earnings materiality or synchronized NSE market response was computed.
- C435 bounded code-level exception audit: COMPLETED. Pair-key QA: PASS. Code overlap: DIAGNOSTIC ONLY. Parent PER: BLOCKED / NOT_ACCEPTED. GCR: NOT_COMPLETE / NOT_CERTIFIED. No country rank or stock signal.
- Next gate: obtain DGCIS FY2026-27 effective mapping/version and official India ITCHS↔Peru NANDINA concordance; then validate new receipts/source vintages and only then map company-level exposure.
- ₹0; fixed-63 cohort unchanged; production selector, RANKING_SCORE, +1 PRESSURE_FADE unchanged; UNKNOWN neither PASS nor FAIL.

### 8. Artifact
- Conversation workbook: `PERU_C435_FY2026-27_CODE_LEVEL_EXCEPTION_MATRIX.xlsx`
- SHA-256: `564b1dcc89d84f652313e3006d26d7ba3431b3d7ab0efc4cf4294b0c1778355f`
- Workbook includes Executive Summary, 14-row Code-Level Exception Matrix, Import/Export detail tabs, Pair Key QA and Methodology.

### Official and supporting sources
- DGFT Notification 24/2026-27 official APEDA-hosted PDF: https://apeda.gov.in/sites/default/files/dgft_notifications/Notification_24_2026_27.pdf
- DGFT Notification 26/2026-27 official APEDA-hosted PDF: https://apeda.gov.in/sites/default/files/dgft_notifications/26_2026_27_Notification.pdf
- Notification 24 code-list and Annexure-II description details: https://indusdesk.com/dgft/tracker/amends-itc-hs-2022-import-schedule-to-align-274921/
- Notification 26 code-list and policy details: https://indusdesk.com/dgft/tracker/aligns-schedule-ii-export-policy-codes-with-finance-275734/
