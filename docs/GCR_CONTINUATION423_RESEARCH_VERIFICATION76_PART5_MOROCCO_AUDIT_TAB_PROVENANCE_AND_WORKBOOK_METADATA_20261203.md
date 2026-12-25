# GCR Continuation 423 — Morocco (MAR) source-provenance audit-tab and workbook-metadata follow-up
Date: 2026-12-03 (Asia/Kolkata)
Scope: New provenance evidence only; no repeat of C403 accepted pair QA or C422 product/issuer arithmetic.

## 1. Continuity / duplicate gate
- Reopened the current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest.
- C403 Morocco four-file value/quantity QA and C422 Morocco phosphate issuer-channel comparison were reused. No unchanged HS row/pair arithmetic was rerun.
- This follow-up was selected because Morocco's phosphate/fertilizer product cluster is the largest currently observed issuer-linked channel and the two Library workbooks contain explicit AUDIT tabs.

## 2. Exact Library files and raw-byte identity
| Direction | Library file | Bytes | SHA-256 |
|---|---|---:|---|
| Import | MOROCCO_IMPORT_HS8.xlsx | 79,615 | 7d6a5f256edf03369e124c54f91affbc604048ae22c9e1d2babe569f717b68d1 |
| Export | MOROCCO_EXPORT_HS8.xlsx | 623,893 | 2dd1dfa494ce82b86da353c635a246cf67df4930d4ab2740c34a59fa5c5c3751 |

Both workbooks contain three sheets: VALUE, QUANTITY, AUDIT.

## 3. AUDIT-tab provenance facts
### Import AUDIT tab
- Country: MOROCCO; direction: IMPORT.
- Value rows: 320; Quantity rows: 320.
- Value–Quantity HS sequence match: True.
- Unique HS codes: 320.
- Codes not exactly eight digits: 12.
- Source filename strings: import-data-2026-12-01T06-53-28.xlsx; import-data-2026-12-01T06-54-28.xlsx.

### Export AUDIT tab
- Country: MOROCCO; direction: EXPORT.
- Value rows: 2,566; Quantity rows: 2,566.
- Value–Quantity HS sequence match: True.
- Unique HS codes: 2,566.
- Codes not exactly eight digits: 53.
- Source filename strings: export-data-2026-12-01T06-53-58.xlsx; export-data-2026-12-01T06-55-16.xlsx.

### Workbook core properties
- Import workbook creator = openpyxl; created/modified = 2026-12-01 11:10:21 (timezone-naive).
- Export workbook creator = openpyxl; created/modified = 2026-12-01 11:10:22 (timezone-naive).
- These properties describe the current XLSX container metadata, not an authenticated DGCIS extraction timestamp. The timestamps embedded in source filenames are also only filename tokens; no timezone or source-side query receipt accompanies them.

## 4. What is and is not accepted
| Provenance element | Result |
|---|---|
| Country and direction labels in AUDIT tab | PRESENT |
| Value/Quantity row counts and sequence-match assertions | PRESENT |
| Unique HS-code count and non-8 count | PRESENT |
| Source filename tokens | PRESENT |
| Raw current workbook hashes | CAPTURED |
| Original DGCIS/TradeStat source URL | NOT_CAPTURED |
| Portal filter / partner / period / report type / query parameters | NOT_CAPTURED |
| Original source-side export receipt | NOT_CAPTURED |
| Authenticated extraction timestamp and timezone | UNKNOWN |
| Effective HS mapping vintage / classification bridge | UNKNOWN |

Therefore provenance remains PARTIAL / NOT_ACCEPTED. No source-vintage PASS is granted. Do not interpret filename timestamps or openpyxl workbook properties as proof of source extraction time.

## 5. Product / issuer link — unchanged
- C422 records Morocco rock-phosphate HS25102010 and phosphoric-acid HS28092010 as the product channels, with Paradeep Phosphates (NSE PARADEEP), Chambal Fertilisers (NSE CHAMBLFERT) and Tata Chemicals (NSE TATACHEM) linked through OCP supply contracts / IMACID ownership.
- These are issuer-country-product contract/operating links, not customs shipment attribution. No individual workbook line or national import value is allocated to any issuer.
- C403's pairing and strict-HS8 exception results are reused: import 320/320, 12 non8; export 2,566/2,566, 53 non8. No code padding or row reprocessing.

## 6. Next exact action
1. Obtain the original DGCIS/TradeStat export receipt or source-side query record matching the four underlying import/export Value/Quantity source files.
2. Confirm partner country MOROCCO, trade direction, FY2025-26 period, report type, selected HS revision/mapping, extraction time and timezone.
3. If original receipts cannot be recovered, retain provenance UNKNOWN and keep Morocco out of any vintage-certified comparative score.
4. Reuse the same metadata-only method for other high-value channels; do not rerun accepted pair QA.

## 7. Controls
₹0; free official sources only; no external contact; no production or workflow changes. Fixed 63-country denominator unchanged. UNKNOWN is neither PASS nor FAIL.
