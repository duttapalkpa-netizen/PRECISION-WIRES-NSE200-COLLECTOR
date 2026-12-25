# Research Verification 75 — Part 1: Fixed-63 Combined Workbook and Remaining Country Gate Audit
Date: 2026-12-03 (Asia/Kolkata)
Scope: Research-only; immutable 63-country cohort; ₹0; free official sources only; no production integration.

## 1. Continuity preflight and PASS reuse
- Reopened the current Master Continuity & Acceptance Ledger (pre-task blob SHA ce53c4a01862cd89d242a1ee9899105f987854e2) and GCR Master Priority Queue (pre-task blob SHA 79977c91ffaf52ab1526a1d5b571b98fd308816e).
- Reused C372 Part-3 product screen, C373 Part-4 five-country exception audit, the 63-row immutable cohort, and prior accepted country QA. No accepted PASS work rerun.
- Fixed cohort membership and denominator remain 63; no substitutions or additions.

## 2. Library evidence reopened — combined/two-workbook structures
### Saudi Arabia (SAU), FY2025-26
- Library contains separate Import and Export workbooks and a separate SAUDI_ARAB_HS8_VALUE_QUANTITY_AUDIT_FY2025-26.xlsx.
- Existing audit reports Import: 1,067 Value rows and 1,067 Quantity rows; 1,067 matched HS codes; zero Value-only/Quantity-only, zero duplicates, zero description/country mismatches; 1,050 exact 8-digit codes and 17 non-8-digit codes.
- Export: 5,808 Value rows and 5,808 Quantity rows; 5,808 matched HS codes; zero Value-only/Quantity-only, zero duplicates, zero description/country mismatches; 5,540 exact 8-digit codes and 268 non-8-digit codes.
- Audit decision: DATA_CAPTURED; VALUE_QUANTITY_MATCH_PASS; HS8_VALIDATION_PARTIAL; NOT_FULL_PASS. Pair QA is reused from the Library audit, not newly rerun. Source/filter receipt and mapping vintage remain unverified.

### South Africa (ZAF), FY2025-26
- Two direction-specific combined Value/Quantity workbooks exist.
- Import audit: 1,216 Value source rows, 1,216 Quantity source rows, 1,216 paired output rows, zero unmatched; 1,176 exact 8-digit codes and 40 non-8-digit codes.
- Export audit: 5,335 Value source rows, 5,335 Quantity source rows, 5,335 paired output rows, zero unmatched; 5,141 exact 8-digit codes and 194 non-8-digit codes.
- Pair structure is recorded as paired in the existing Library workbook summaries. Strict HS8 remains PARTIAL. This bounded review does not establish TIA/DGCIS source receipt, extraction timestamp or effective mapping vintage.

### Nepal (NPL), FY2025-26
- Two direction-named workbooks contain combined Value/Quantity output with pairing audits.
- Import: 537 Value rows, 537 Quantity rows, 537 paired HS codes, zero unpaired, 21 codes not 8 digits, zero description mismatches.
- Export: 7,891 Value rows, 7,891 Quantity rows, 7,891 paired HS codes, zero unpaired, 292 codes not 8 digits, one description mismatch.
- Pair alignment is supported by the existing workbook audits; strict HS8 and export description exception remain PARTIAL. Source receipts and mapping vintage are not established.

### Sri Lanka DSR (LKA), FY2025-26
- Two direction-named workbooks each contain separate Value and Quantity sheets plus Pairing_Audit.
- Import: 1,554 rows in each source, 1,554 unique HS8 keys in each, 1,554 matched; zero quantity-only/value-only; 100 original 7-digit codes recorded as normalized with leading zeros.
- Export: 6,273 rows in each source, 6,273 unique keys in each, 6,273 matched; zero quantity-only/value-only; 324 original 7-digit codes recorded as normalized with leading zeros.
- Pairing is supported by the workbook audits. The normalization history means strict source-code fidelity must be reviewed against the original raw source before HS8 acceptance; do not treat the normalized outputs as proof that all original source codes were strict HS8. Source receipts/vintage remain unverified.

## 3. Other active blockers retained
- Kazakhstan (KAZ): prior manifest still shows Import Value missing and two Import Quantity candidates requiring exact duplicate/hash reconciliation. Export pair structure is present. No new Import Value evidence accepted in this bounded search.
- Malaysia (MYS): exact /MALAYSIA path previously returned no items; alternate aliases not yet exhausted. No absence conclusion.
- Philippines (PHL) and CHN/IDN/THA/VNM: C373 exceptions remain unresolved; do not repeat pair QA. Need fresh source-side receipts/raw extracts for correction.

## 4. Acceptance decision
- New evidence review advances SAU, ZAF, NPL and LKA from “combined/two-file structure uninspected” to “existing workbook audit evidence located; pair alignment supported, strict HS8/provenance still partial”.
- No country FULL_PASS is granted. SAU/ZAF/NPL/LKA remain PARTIAL / NOT_FULL_PASS pending source provenance, mapping-vintage and original-code fidelity checks.
- The 63-country comparable Top-HS8 matrix remains NOT_CERTIFIED; no normalized country score or ranking is authorized. Issuer-level materiality and synchronized NSE/sector/FX/commodity/VIX/final FPI-DII panel remain NOT_CAPTURED. No stock signal or 1–5 session edge.
- Next unfinished tasks: (1) source receipts/mapping vintage and raw-code fidelity for SAU/ZAF/NPL/LKA; (2) KAZ missing Import Value and duplicate Quantity hash check; (3) MYS alias inventory; (4) continue remaining NOT_INVENTORIED cohort members; (5) only then issuer and market confirmation gates.
- ₹0; no paid services, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion, mixed-unit quantity aggregation or forced ranking. Fixed 63 cohort, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
