# GCR Continuation 369 — Peru FY2026-27 HS8 cross-vintage diagnostic and source-vintage gate
Date: 2026-12-02
Scope: Peru FY2026-27 Apr–Sep 2026, four existing Library raw workbooks; compare only against available FY2025-26 QE/PC mapping. No production or cohort changes.

## Executive decision
- Raw four-file presence: PASS.
- Existing C353 Value/Quantity pair alignment: PASS (reused; no duplicate QA).
- FY2025-26 mapping workbook structure/readability: PASS as a 2025-26 artifact.
- Cross-vintage HS8 code-presence diagnostic: PARTIAL_PASS only; NOT an accepted FY2026-27 mapping.
- Official FY2026-27 QE/PC mapping bytes/effective-vintage proof: NOT_CAPTURED / NOT_ACCEPTED / UNKNOWN.
- Official TIA query-filter/export receipt for the four raw workbooks: NOT_CAPTURED / UNKNOWN.
- Therefore the FY2026-27 HS8 mapping/source-vintage gate is NOT PASSED. This is an evidence-based hold, not a claim that raw data is absent.

## Evidence inspected
Existing Library folder /Peru was listed recursively. Four FY2026-27 Apr–Sep files were present:
- PERU_IMPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx — 19,871 bytes; SHA-256 cf8f3d87131eaf8cd1f2b233d7701d936c34483278fc04ceeecf1202bfcfd0c8.
- PERU_IMPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx — 16,393 bytes; SHA-256 b10306f9d1fa0d2d0ce4007e963d55fefa147d8dcd54c0e217144520f4a1df37.
- PERU_EXPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx — 222,156 bytes; SHA-256 7a982757d7ee7e9ac1d3f5a2f32290c97850e12b8aab0350ada527dcf0efa0cb.
- PERU_EXPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx — 158,913 bytes; SHA-256 3e49031a278eee116d8dbc4a7c3fd12b0a39c99984e91888d2b05fefafb963f2.

Available older artifacts:
- /Peru/HS8_MAPPING/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx — 953,364 bytes; SHA-256 0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8; contains EXPORT and IMPORT tabs, each with 12,545 unique ITCHS entries, explicitly titled 2025-26.
- /Peru/DGCIS_DATA (3).csv — 155 data rows, Peru, columns 2025-26_INR_Cr and 2025-26_USD_Mn; it is FY2025-26 data, not a 2026-27 mapping.
- FY2025-26 Peru Import/Export Value and Quantity files and prior mapped/QA workbooks also exist in /Peru; this continuation does not treat those as absent or substitute them for FY2026-27 mapping.

## Reused raw QA and fresh cross-vintage diagnostic
C353/C367 pair alignment PASS and six-month Value bridge are reused. The fresh diagnostic below compares the strict 8-digit codes in the FY2026-27 files to the FY2025-26 mapping's ITCHS column only. It does not assert the codes are valid under FY2026-27 statistical mapping.

| Direction | Rows per file | Strict 8-digit rows | Non-8-digit rows | Strict HS8 found in FY25-26 map | Strict HS8 unmatched | Coverage |
|---|---:|---:|---:|---:|---:|---:|
| Import | 136 | 126 | 10 | 124 | 2 | 98.41% |
| Export | 2,240 | 2,225 | 15 | 2,216 | 9 | 99.60% |

All rows in each file identify country PERU; no duplicate HS-code rows were detected. The corresponding Value and Quantity files share the same row counts and code sets (existing C353 pair QA remains the accepted alignment evidence).
- Import strict-HS8 codes absent from the FY25-26 mapping: 13021939, 84219990.
- Export strict-HS8 codes absent from the FY25-26 mapping: 13021921, 13021925, 13021939, 29242999, 29333999, 39232999, 84159090, 84219910, 84219990.
- Import quantity units: KGS 108, NOS 25, CBM 1, blank/whitespace 1, LTR 1.
- Export quantity units are heterogeneous (KGS 1,444; NOS 642; SQM 79; PRS 29; MTR 15; CTM 11; KG 6; LTR 6; TON 5; whitespace 2; CRT 1). No cross-unit aggregation is permitted.
- Blank descriptions remain present (Import 5; Export 9). Non-8-digit rows remain excluded from strict HS8 mapping coverage; no padding or guessed normalization was applied.

## Source-vintage decision
Official Department of Commerce TRADESTAT commodity pages currently state that ITC HS codes may be dropped or re-allocated and units may change from April 2026. The official help page also states that codes may be dropped/re-allocated and commodity units can change. This is a direct warning against treating a 2025-26 mapping as automatically valid for FY2026-27.
- Official TRADESTAT Commodity-wise Import page: https://tradestat.commerce.gov.in/eidb/commodity_wise_import
- Official TRADESTAT MEIDB Export page (monthly data through Sep-2026; updated 18-Nov-2026): https://tradestat.commerce.gov.in/meidb/commoditywise_export
- Official TRADESTAT Help: https://tradestat.commerce.gov.in/eidb/help
The reviewed public pages do not themselves provide the FY2026-27 QE/PC mapping workbook bytes or a Peru-specific TIA export/filter receipt. The FY2025-26 mapping workbook is therefore diagnostic-only for this continuation.

## Gate matrix
| Gate | Status | Reason |
|---|---|---|
| Four FY26-27 raw files present | PASS | Exact files listed and bytes reopened |
| C353 Value/Quantity alignment | PASS (reused) | No changed evidence; no duplicate QA |
| FY25-26 mapping artifact inspected | PASS (artifact vintage only) | Workbook explicitly labels both tabs 2025-26 |
| FY26-27 code presence vs FY25-26 mapping | PARTIAL_PASS diagnostic | 98.41% Import / 99.60% Export; 11 unmatched strict codes |
| FY26-27 official QE/PC mapping/effective date | UNKNOWN / NOT_ACCEPTED | No 2026-27 mapping bytes or official effective-vintage receipt |
| TIA filter/export provenance | UNKNOWN / NOT_CAPTURED | No selected-filter receipt, query URL, extraction timestamp or export-job receipt embedded/attached |
| FY26-27 full-year completeness | NOT_APPLICABLE_YET | Current four files are Apr-Sep only (6/12 months) |
| Peru issuer materiality / market transmission | UNKNOWN | Separate issuer-specific evidence gate remains open |

## Required closure evidence
1. Obtain the official FY2026-27 DGCIS QE/PC mapping file or a source-published statement that identifies the mapping's effective date/version and the exact statistical HS8 directory used.
2. Obtain and retain the official TIA export receipt or reproducible capture: query URL, FY, month selection, Peru, direction, HS8 level, Value/Volume selection, currency, filter-parameter review, timestamp, downloaded original, and SHA-256. CAPTCHA must be entered manually; no bypass.
3. Reconcile the Apr-Sep source extraction against official source totals/receipts separately for Import and Export; do not infer completeness from workbook contents alone.
4. Map the 11 unmatched codes only from the accepted FY2026-27 mapping. Do not borrow 2025-26 descriptions, pad codes, or fuzzy-match.
5. Retain units separately; never aggregate unlike units.
6. Extend to remaining FY months only when official source data is available and captured.

## Integrity / invariants
- ₹0 spend; no paid sources or external contact.
- Fixed 63-country cohort unchanged.
- No change to Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A-E, IPO-PLX V2.0, workflows or automations.
- No country ranking, issuer composite, or stock signal is emitted from this partial mapping diagnostic.
- UNKNOWN remains neither PASS nor FAIL.

## Sources
- Official Department of Commerce TRADESTAT Commodity-wise Import: https://tradestat.commerce.gov.in/eidb/commodity_wise_import
- Official Department of Commerce TRADESTAT MEIDB Commodity-wise Export: https://tradestat.commerce.gov.in/meidb/commoditywise_export
- Official Department of Commerce TRADESTAT Help: https://tradestat.commerce.gov.in/eidb/help
