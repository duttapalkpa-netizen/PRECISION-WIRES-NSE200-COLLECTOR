# GCR Continuation 433 — Research Verification 78 Part 6: Peru NANDINA 10D→8D crosswalk and FY2025-26 mapping QA
Date: 2026-12-03 (Asia/Kolkata)
Scope: Peru tariff nomenclature and existing FY2025-26 India↔Peru trade workbooks; ₹0; no production changes.

## Decision
**Crosswalk construction: COMPLETED for the supplied Peru Arancel 2022 schedule.**  
**FY2025-26 four-measure mapping QA: DIAGNOSTIC COMPLETED; direct cross-nomenclature certification NOT_ESTABLISHED.**  
Do not promote the Peru parent task or GCR to FULL_PASS. The four existing trade measures are India-side ITCHS8 bilateral workbooks, not Peru-reporter 10-digit national tariff extracts.

## 1. Official structure and tariff vintage
- SUNAT states NANDINA codes contain eight digits and Peru's national tariff adds two national digits to form the 10-digit Subpartida Nacional. The first eight digits are therefore the NANDINA parent; the last two are the national subdivision.
- SUNAT Aranceles page publishes Arancel de Aduanas 2022 and the official tariff description download.
- MEF's official 2026 definitions page states the current nomenclature remains Arancel de Aduanas 2022, approved by DS 404-2021-EF and effective 2022-01-01; it lists 8,017 national 10-digit tariff lines.
- MEF's policy page identifies DS 338-2025-EF (published 2025-12-31), updating customs price-band tables for maize, sugar, dairy and rice effective 2026-01-01 through 2026-12-31. This is a price-band schedule amendment, not evidence of a changed 10-digit nomenclature code in the supplied tariff table.
- Full line-by-line amendment-to-code concordance for every effective date in FY2025-26 was not available in the supplied tariff archive or verified as a consolidated official delta. Therefore the FY amendment gate is PARTIAL_PASS, not fully certified.

## 2. Crosswalk built from the exact Library archive
Input: Library `/Tabla del Arancel 2022.zip`; inner workbook `Cap01-98-Descripcion.xlsx`; sheet `ARANCEL 2022`.
- 8,017 source data rows.
- 8,017 valid, unique 10-digit national codes; no malformed-length or duplicate code found.
- 7,672 distinct 8-digit parent prefixes.
- 206 parent prefixes have multiple national 10-digit child codes; maximum 22 children under one parent.
- Every source row retains original national code, original Spanish description and AD VALOREM value unchanged. The workbook also contains an HS8 parent summary listing all children and their descriptions/rates.
- Source archive SHA-256: `b4fe483547d963c7cba4ab1db747090b329c9098ed9ff2cd5742b922f1480332`.
- Derived QA workbook SHA-256: `63c5d6f94367b416e19380cc1016fda9b51214b7593a13591acefa43d9f9189a`.
- Library output: `/Peru/QA/PERU_NANDINA_10D_TO_8D_CROSSWALK_AND_FY2025-26_MAPPING_QA.xlsx`.

## 3. Four-measure dataset audit
Reused existing Library workbooks:
- Import mapped V2: `PERU_IMPORT_HS8_FY2025-26_VALUE_QUANTITY_MAPPED_V2.xlsx` (154 rows; Value and Volume measures).
- Export mapped V2: `PERU_EXPORT_HS8_FY2025-26_VALUE_QUANTITY_MAPPED_V2.xlsx` (2,646 rows; Value and Volume measures).

| Dataset / measure | Rows | Unique HS8 keys | Keys in Peru NANDINA parent set | Not found |
|---|---:|---:|---:|---:|
| India Import from Peru — Value | 154 | 154 | 79 | 75 |
| India Import from Peru — Volume | 154 | 154 | 79 | 75 |
| India Export to Peru — Value | 2,646 | 2,646 | 1,047 | 1,599 |
| India Export to Peru — Volume | 2,646 | 2,646 | 1,047 | 1,599 |

**Interpretation:** these are India-side ITCHS8 codes in the existing bilateral DGCIS-style workbooks, whereas the crosswalk is Peru's national tariff schedule / NANDINA structure. A simple exact-key intersection is only a diagnostic; missing keys are not proven mapping errors, and hits are not proof of nomenclature equivalence. A dated official India ITCHS↔NANDINA concordance (and original source extracts/provenance) is required before a PASS can be awarded. Volume retains source units and is not summed across KGS/NOS/LTR/MTR etc.

## 4. Acceptance state
- 10-digit → 8-digit parent derivation from the supplied official Peru tariff structure: PASS.
- Multiple 10-digit children per parent retained: PASS.
- Original descriptions and AD VALOREM preserved: PASS.
- Official current tariff basis and 8,017-line count: PASS.
- FY2025-26 amendment sweep: PARTIAL_PASS; line-by-line dated amendment concordance NOT_CERTIFIED.
- Four-measure audit executed: YES; direct cross-nomenclature mapping QA: NOT_CERTIFIED pending India ITCHS↔NANDINA concordance.
- Peru parent GCR task: BLOCKED / NOT_ACCEPTED for full bilateral/source-vintage/issuer-materiality acceptance. No stock signal, no country ranking, no 40/25/20/10/5 composite promotion.
- Fixed 63-country cohort, CORE-672, V11.3 engines, production selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged.

## 5. Official references
- SUNAT, Arancel de Aduanas / NANDINA structure: https://www.sunat.gob.pe/orientacionaduanera/aranceles/
- SUNAT, Peru tariff structure: https://www.sunat.gob.pe/orientacionaduanera/aranceles/estructura.html
- SUNAT, Aranceles 2022 and downloads: https://www.sunat.gob.pe/orientacionaduanera/aranceles/Aranceles.html
- MEF, Definiciones 2026: https://mef.gob.pe/en/economia-internacional/politica-arancelaria/definiciones-2026
- MEF, Política Arancelaria / DS 338-2025-EF: https://www.mef.gob.pe/en/economia-internacional/politica-arancelaria

## 6. No-duplicate / safety invariants
Reuse the existing Peru V2/V3 workbooks and QA; no completed QA was overwritten or rerun. Do not reinterpret the India-side HS8 keys as Peru 10-digit codes. ₹0; no paid source, external contact, workflow dispatch or production integration. UNKNOWN is neither PASS nor FAIL.
