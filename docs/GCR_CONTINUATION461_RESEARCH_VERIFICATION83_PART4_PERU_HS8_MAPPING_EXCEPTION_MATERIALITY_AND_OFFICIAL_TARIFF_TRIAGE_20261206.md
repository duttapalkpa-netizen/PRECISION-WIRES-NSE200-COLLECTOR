# GCR Continuation 461 — Research Verification 83 Part 4: Peru HS8 mapping-exception materiality and official tariff triage
Date: 2026-12-06
Scope: Continue C460 by inspecting the actual Peru mapped workbook exception tabs and cross-checking material source-description conflicts against official DGFT tariff schedules. Do not rerun accepted pair QA, change source rows, silently repair HS codes/descriptions/units, or promote Peru to accepted. ₹0.

## 1. Preflight / reuse
Re-read current Master Continuity & Acceptance Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 inventory, C460 report and Library workbooks:
- `PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx` (Library; materialized only for programmatic inspection).
- `QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx` (Library).
- Reused C363 accepted annual Value–Quantity sequence QA: Import 154/154 and Export 2,646/2,646; zero duplicate HS keys.
- Reused C460 public TIA mapping-vintage and receipt findings. No repeated pair audit.

## 2. New exact exception-tab audit
The V3 workbook has IMPORT_EXCEPTIONS (18 records including header) and EXPORT_EXCEPTIONS (293 records including header). Recounted row-level status and summed each row's existing USD value; these are exception exposure values, not extra trade value.

| Direction | Exception class | Rows | USD value |
|---|---|---:|---:|
| Import | Description mismatch | 17 | 3,382,223 |
| Import | Unit mismatch | 1 | 72 |
| Export | Description mismatch | 262 | 62,052,843 |
| Export | Unit mismatch | 28 | 7,816,669 |
| Export | Unresolved original 7-digit code | 1 | 303,465 |
| Export | Mapping unit missing | 1 | 563 |

- Import flagged exposure USD3,382,295 = 0.0381% of annual import USD8,870,464,667.
- Export flagged exposure USD70,173,540 = 6.1067% of annual export USD1,149,132,060.
- Export unit mismatch exposure USD7,816,669 = 0.6802% of annual exports.
- Import's 17 description mismatches are all generic source labels OTHER/OTHERS; USD3,382,223. This is not proof of a wrong HS code; retain as generic-description limitation.
- Export's 262 description mismatches: 248 are generic source labels OTHER/OTHERS (USD61,335,624); 14 have non-generic source descriptions (USD717,219). These 14 need row-level tariff review; do not auto-correct by fuzzy text.
- Export 7-digit source row is original code 3049900, USD303,465; preserve literal 7-digit code and block HS8 mapping. No zero-padding without official evidence.
- Export missing mapping unit is HS8 90278930, USD563. Do not impute unit.

## 3. Official tariff cross-check — confirmed source-description conflicts
Three rows were compared against DGFT official published tariff/ITC(HS) schedules:
1. HS 29309014: source description in the Peru export workbook says herbicides / anti-sprouting / plant-growth regulators, but DGFT schedule identifies 29309014 as L-cystine (alpha-amino beta-thiopropionic acid). The source-description field is inconsistent with the tariff code. The annual row is USD12. Preserve source row as received; mark code-description conflict.
2. HS 38089349: source description says tropical-wood laminated veneer lumber, while DGFT's 2025 schedule places 38089349 under plant-growth regulators, “Other”. The source-description field is inconsistent with the tariff code. Annual row USD1,747. Preserve source row; mark code-description conflict.
3. HS 95030010: source description says “DOLLS OF WOOD”, while DGFT schedules identify 95030010 as “Electronic” under heading 9503 toys. Annual row USD8,741. Preserve source row; mark code-description conflict.
These three confirmed code-description conflict rows total USD10,500. This is a source-integrity issue, not permission to rewrite the row. The remaining 11 non-generic mismatches remain REVIEW_REQUIRED; generic OTHER/OTHERS remain GENERIC_DESCRIPTION_LIMITATION.

DGFT also labels 95030020 “Non electronic”; source description “DOLLS OF METAL” may be compatible at a broad product level and is not classified as a confirmed conflict here.

## 4. Unit mismatch interpretation
The mapped workbook records 28 export rows where DGCIS source Unit Name differs from FY25-26 QE/PC mapping ITCHS Unit; combined source value USD7,816,669. Highest exposure example:
- HS 73082011 transmission-line towers: source KGS vs mapping NOS; USD5,400,719.
Other rows include mixed KGS/NOS and a KG/KGS distinction. These are not interchangeable quantity units. No conversion, substitution, or aggregation is authorized. Retain source quantity and source unit exactly; keep mapping unit separately. Import has one unit mismatch HS90319000 (KGS vs NOS), USD72.

## 5. Interpretation / revised gate
- HS8 code joins are not automatically validated by a mapping join alone. A joined row may still have a source-description conflict, generic source description, or unit conflict.
- Many description mismatches arise because DGCIS source says OTHER/OTHERS while QE/PC mapping provides a more detailed category label. These are generic-label limitations, not automatically wrong HS8 keys.
- At least 3 explicit source-description conflicts are independently supported by DGFT tariff schedules; preserve them as immutable source exceptions.
- Do not collapse 248 generic-description export rows into false PASS, and do not classify all 262 as wrong codes. Keep separate flags.
- FY25-26 annual Value–Quantity pair QA remains PASS (reused); mapping QA remains PARTIAL. Annual totals remain unchanged.
- Peru remains BLOCKED / NOT_ACCEPTED because source-description conflicts, remaining non-generic review, unit mismatches, unresolved 7-digit code, missing mapping unit, monthly coverage and source receipt/vintage gates remain open. No country score/rank, issuer shipment attribution, stock signal, or matrix completion claim.

## 6. Next exact work
1. Build an immutable exception register with original HS code, source description, source unit, mapping description/unit, row value, exception class, official tariff reference, and disposition. Keep source columns untouched.
2. Review remaining 11 non-generic description mismatches using FY25-26 ITC(HS) schedules and official classification documents; only classify when code-specific official evidence supports it.
3. Keep generic OTHER/OTHERS rows separately flagged, not false PASS.
4. Obtain original public TIA monthly extraction files/metadata (FY25-26, PERU, import/export separately, HS8, Value/Volume) through normal public workflow; recover March export and missing monthly import legs. No CAPTCHA bypass, no inferred March.
5. Preserve units; resolve 28 export + 1 import unit conflicts only with official source-specific unit evidence.
6. Keep FY26-27 mapping vintage distinct from FY25-26.

## 7. Sources
- DGFT Trade Notice 04 (official tariff schedule): https://content.dgft.gov.in/Website/dgftprod/3f0c9750-fe34-478a-9aae-d318d43b988f/Trade%20Notice%2004-signed.pdf (29309014 L-cystine).
- DGFT Appendix 4RE, effective 01-Jun-2025: https://content.dgft.gov.in/Website/dgftprod/13be3318-2140-49c1-acfd-6fbd1f3f8b28/Appendix%204RE%20%281%29.pdf (29309014 L-cystine; 38089349 under herbicides/plant-growth regulators).
- DGFT Appendix 4R: https://content.dgft.gov.in/Website/dgftprod/0f9aa468-8345-4b09-a8d0-9b7c8be5920f/Appendix%204R%20%281%29.pdf (95030010 Electronic).
- DGFT Trade Notice 11 ITC(HS) export policy: https://content.dgft.gov.in/Website/dgftprod/f6d9d4ad-5eda-411b-be3d-508cd1013618/Trade%20Notice%2011%20-%20ITC%28HS%29%20based%20Export%20Policy.pdf (95030010 Electronic).
- TIA public Data Extraction / FY mapping notes: https://trade-analytics.commerce.gov.in/public/de?pg=de
- Library workbooks listed in Section 1; source row values and descriptions are from the Library V3 workbook, not web inference.

## 8. Invariants
₹0; official/free sources only; no external contact, paid API/license, CAPTCHA bypass, fabricated timestamps, synthetic rows, fuzzy joins, silent code padding, unit conversion, or source-row edits. Fixed 63 countries unchanged. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge, or production integration.
