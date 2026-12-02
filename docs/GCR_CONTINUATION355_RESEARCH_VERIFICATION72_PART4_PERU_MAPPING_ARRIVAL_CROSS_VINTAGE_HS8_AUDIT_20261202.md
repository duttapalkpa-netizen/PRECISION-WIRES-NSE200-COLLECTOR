# GCR Continuation 355 — Research Verification 72 Part-4: Peru mapping workbook arrival and cross-vintage HS8 coverage audit
Date: 2026-12-02
Scope: Research-only Library QA. No cohort, BOP, production, selector, workflow, ranking or trade-rule change.

## 1. Preflight and reuse
- Re-fetched the current Master Continuity Ledger (blob dc8642865622da9fc268a6e9fc45ac9cd6664562), GCR Master Priority Queue (blob 46ba7d5fe303b6551b8c3279295220245748a28f), C354 preflight report, and C353 Peru FY2026-27 audit.
- Queue and ledger direct the active unfinished trade-data work to Peru; C344 Israel, C345 Kazakhstan, C353 Peru pair QA and previously accepted country pair-QA were reused, not repeated.
- The fixed 63-country cohort remains immutable. No country ranking or cohort completion percentage is inferred from national BOP/source status.
- Read-only recursive Library listing of /Peru confirmed the original user-uploaded workbook at /Peru/HS8_MAPPING/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx (created 2026-12-01 19:11 UTC; 953,364 bytes), plus the four C353 FY2026-27 Apr-Sep Peru raw workbooks. The mapping file is user-supplied original bytes, not a generated workbook.

## 2. Raw workbook identity
Mapping workbook SHA-256 (independently computed from materialized raw bytes):
0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8
Workbook tabs: EXPORT, IMPORT. Both tab headings identify QE/PC composition mapping for FY2025-26 and contain Major Commodity Groups, Principle Commodity Groups, units for principal commodity groups, ITCHS, ITCHS Unit and ITCHS Description.

Reused C353 raw file SHA-256 values:
- PERU_IMPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx: cf8f3d87131eaf8cd1f2b233d7701d936c34483278fc04ceeecf1202bfcfd0c8
- PERU_IMPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx: b10306f9d1fa0d2d0ce4007e963d55fefa147d8dcd54c0e217144520f4a1df37
- PERU_EXPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx: 7a982757d7ee7e9ac1d3f5a2f32290c97850e12b8aab0350ada527dcf0efa0cb
- PERU_EXPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx: 3e49031a278eee116d8dbc4a7c3fd12b0a39c99984e91888d2b05fefafb963f2

## 3. Bounded mapping code-coverage test
Compared distinct strict eight-digit HS Code values in each C353 Value workbook against the corresponding ITCHS codes in the FY2025-26 mapping tab:
- IMPORT: 126 strict HS8 codes; 124 found in mapping; 2 not found: 13021939, 84219990.
- EXPORT: 2,225 strict HS8 codes; 2,216 found in mapping; 9 not found: 13021921, 13021925, 13021939, 29242999, 29333999, 39232999, 84159090, 84219910, 84219990.
- This is a code-presence crosswalk check only. It does not establish that the FY2025-26 mapping is applicable to FY2026-27, nor does it validate commodity-group assignment for a newer classification vintage.
- No code padding, fuzzy mapping, guessed group assignment, quantity conversion or cross-unit aggregation was performed.

## 4. Acceptance and status
- C353 FY2026-27 Apr-Sep Import/Export Value-Quantity pair QA remains PASS by reuse; no raw pair arithmetic or pair QA was rerun.
- Mapping workbook arrival: FILE_PRESENT / RAW_HASH_CAPTURED.
- FY2025-26 mapping workbook structure: two tabs and ITCHS crosswalk columns observed.
- FY2026-27 mapping applicability: UNKNOWN / NOT_ACCEPTED pending official evidence that this FY2025-26 workbook is valid for FY2026-27 or the actual 2026-27 mapping bytes.
- Strict-HS8 code coverage against this workbook: IMPORT 124/126; EXPORT 2,216/2,225. Unmatched codes remain unresolved.
- Peru FY2025-26 monthly gap remains open: March-2026 monthly EXPORT payload absent; complete 12-month monthly IMPORT Value+Quantity absent; filter receipts and source extraction metadata not fully evidenced.
- Peru FY2026-27 remains a six-month Apr-Sep snapshot only; no Oct-2026 onward monthly files in the checked /Peru folder.
- Named listed-issuer HS8 shipment attribution, issuer revenue materiality, and synchronized NSE/sector/FX/commodity/VIX/final FPI-DII event panel remain NOT_CAPTURED. Peru 1-5 session edge remains UNKNOWN / NOT_RANKED; no stock call.
- National BOP status remains separate and unchanged. Macro-Geo P0 remains 6/8; strict hard gate BLOCKED; candidate_release_allowed=false.

## 5. Next actions
1. Obtain official evidence for the classification mapping applicable to FY2026-27, including original workbook bytes/hash and effective-vintage statement; do not promote the FY2025-26 mapping merely because it is present.
2. Resolve the 2 import and 9 export unmatched HS8 codes only from the applicable official mapping.
3. Close the FY2025-26 March Export and 12-month Import monthly gaps when the user supplies official TIA/TRADESTAT raw exports and filter receipts; do not bypass CAPTCHA or automate restricted downloads.
4. Only after the data/mapping gate, continue issuer-specific counterparty/order/filing evidence and a synchronized dated NSE market-response panel.
5. Reconcile the separate 63-country Library inventory from country-specific IMPORT_HS8 Value+Quantity and EXPORT_HS8 Value+Quantity evidence. Existing overlays remain reused; no uninspected country is labelled complete.

## 6. Invariants
₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic values, guessed timestamps, HS8 padding, proxy substitution or unsupported mapping. UNKNOWN is neither PASS nor FAIL. Fixed 63-country cohort unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56x12), Engines A-E and IPO-PLX V2.0 unchanged. No workflow dispatch, production integration, factor admission or stock recommendation.
