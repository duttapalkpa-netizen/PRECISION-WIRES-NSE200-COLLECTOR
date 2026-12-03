# GCR Continuation 436 — Research Verification 79 Part 3
## Official India ITC(HS) ↔ Peru NANDINA Concordance & Affected-Code Reconciliation
Date: 2026-12-03

### 1. Decision summary
C436 completed a bounded official-source discovery and affected-code reconciliation for the 14 directional C435 exception rows (12 distinct India ITC(HS) HS8 codes).
- A published official bilateral India ITC(HS) 8-digit ↔ Peru NANDINA 8-digit/10-digit concordance was NOT LOCATED in the reviewed SUNAT, MEF, DGCIS and DGFT public sources.
- Peru official Arancel de Aduanas 2022, SUNAT tariff structure and official India DGFT Notifications 24/2026-27 and 26/2026-27 were located and used.
- A shared HS6-prefix bridge was used only to enumerate Peru-side NANDINA8 candidates. It is not a bilateral concordance and does not authorize one-to-one mapping.
- 14 directional rows reviewed; 12 unique India codes; 55 Peru candidate tariff rows across the 12 codes; 0 accepted/certified one-to-one mappings.
- Two direct same-number code collisions with material description conflicts were identified: 08119092 and 84219910.

### 2. Official source facts
1. SUNAT states Peru tariff national subheading is created by adding two digits to the eight-digit NANDINA subheading. The national 10-digit code is required to identify a product in Peru's tariff.
2. Peru Arancel 2022 is based on HS 2022 / CAN NANDINA Decision 885 and entered into force 01-Jan-2022. MEF reports 8,017 national 10-digit subheadings.
3. SUNAT's theoretical correlation page publishes Peru tariff 2017–2022 and other correlations (including NALADISA); this is not an India ITC(HS) ↔ Peru NANDINA bilateral concordance.
4. DGFT Notification 24/2026-27 dated 22-Jul-2026 updates India Schedule-I Import Policy; Notification 26/2026-27 dated 27-Jul-2026 updates Schedule-II Export Policy. Both state immediate effect.

### 3. Critical code collisions
A. 08119092:
- India DGFT Notification 24/2026-27 Schedule-I and Notification 26/2026-27 Schedule-II describe India ITC(HS) 08119092 as Blueberries.
- Peru SUNAT Arancel 2022 lists national tariff code 0811.90.92.00 (NANDINA8 08119092) as Camu Camu (Myrciaria dubia), Ad Valorem 11%.
- Decision: same numeric HS8 is NOT equivalent. Hard collision; mapping rejected.

B. 84219910:
- India DGFT Notification 26/2026-27 describes ITC(HS) 84219910 as Reverse Osmosis (RO) membrane element for household type filters.
- Peru SUNAT Arancel 2022 lists 8421.99.10.00 (NANDINA8 84219910) as filter elements of the type used in filters for engines, Ad Valorem 0%.
- Decision: same numeric HS8 is NOT equivalent on the official descriptions. Hard scope conflict; mapping rejected.

### 4. Affected-code reconciliation matrix
The workbook includes all 14 directional rows and every Peru-side candidate from the saved SUNAT-derived Arancel 2022 crosswalk. Key conclusions:
- 08104020 (India Blueberries) → Peru HS6 081040 has one Peru NANDINA8 line 08104000 covering cranberries, bilberries and other Vaccinium fruits. Candidate is broader; not one-to-one.
- 08119092 (India Blueberries) → Peru same numeric 08119092 is Camu Camu; rejected collision.
- 08119099 (India Other) → Peru 08119099 is broad “Los demás”; numeric/description resemblance only, not item-level proof. Peru HS6 081190 has multiple national splits.
- 13021921 (Withania somnifera), 13021925 (Emblica officinalis), and 13021939 (Other) → Peru HS6 130219 has NANDINA candidates 13021911, 13021919, 13021920, 13021991 and 13021999. No species-level Peru concordance established.
- 29242999 → Peru HS6 292429 has nine Peru NANDINA candidates (29242910 through 29242990, specific subheadings). No unique match.
- 29333999 → Peru HS6 293339 has six Peru candidates (29333911, 12, 20, 30, 60, 90). No unique match.
- 39232999 → Peru HS6 392329 has three Peru candidates (39232910, 20, 90). No unique match.
- 84159090 → Peru HS6 841590 has one Peru tariff line 84159000 (“Parts”); broader category only, not item-level certification.
- 84219910 → Peru same numeric 84219910 but product scope conflicts (household RO membrane vs engine filter element); rejected.
- 84219990 → Peru HS6 842199 has 84219910 (engine-filter elements) and 84219990 (other). Broad “Other” candidate remains unverified; not certified.

Directional coverage:
- Import: 08104020, 08119092, 08119099, 13021939, 84219990.
- Export: 13021921, 13021925, 13021939, 29242999, 29333999, 39232999, 84159090, 84219910, 84219990.
- 14 directional rows / 12 unique India codes.

### 5. Method and safeguards
- Normalized the eight-digit code as text; used the first six digits only to find Peru tariff rows under the same HS6 heading.
- Preserved the saved Peru crosswalk's 10-digit national code, NANDINA8 candidate, verbatim Spanish product description and Ad Valorem rate.
- The HS6 prefix is a candidate-generation key only. National 8-digit subdivisions differ between jurisdictions; numeric 8-digit equality is not evidence of identical goods.
- Did not translate generic “Other” to a specific Peru product.
- Did not redistribute C435 trade values from India parent codes to Peru child codes.
- Did not infer company exposure or stock impact.

### 6. Acceptance and blockers
- Official Peru Arancel 2022 source: FOUND.
- Official India ITC(HS) 2022 directory: FOUND.
- Official DGFT 2026 import/export amendments: FOUND.
- Official bilateral India ITC(HS) ↔ Peru NANDINA concordance: NOT LOCATED / BLOCKED.
- HS6 candidate crosswalk: COMPLETED (candidate only).
- 14-row reconciliation: COMPLETED (candidate assessment only).
- Certified one-to-one mappings: 0.
- Two numeric collisions rejected: 08119092, 84219910.
- Parent Peru concordance gate: BLOCKED / NOT_ACCEPTED.
- GCR Peru comparability / country rank: NOT_COMPLETE / NOT_CERTIFIED.
- Issuer materiality and synchronized NSE market response: UNKNOWN / NOT_COMPUTED.
- ₹0; fixed-63 cohort unchanged; production selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged; UNKNOWN neither PASS nor FAIL.

### 7. Next required official evidence
1. Request/obtain from SUNAT Division de Clasificación Arancelaria an official item-level classification/correlation response for affected product descriptions, especially codes 08119092 and 84219910.
2. Obtain DGCIS FY2026-27 HS directory / code version / effective date and official India code-change history.
3. Obtain actual product-level description/commodity details behind the 14 bilateral source rows (C435 source Description fields were blank); do not resolve “Other” rows from code alone.
4. Only after official response, promote individual code pairs to VERIFIED with source reference, date, nomenclature version and relation type (one-to-one / one-to-many / many-to-one / no match).

### 8. Artifact
Workbook: `PERU_C436_OFFICIAL_ITCHS_NANDINA_AFFECTED_CODE_RECONCILIATION.xlsx`
SHA-256: `8a9f050c0bccce3ddde8d7f3f7fa7114497161d3f13446cada39289b5052076f`
Sheets: Executive Summary; 14 Directional Rows; Peru Candidate Codes; HS6 Bridge Audit; Sources & Method.

### Official sources
- SUNAT Aranceles portal: https://www.sunat.gob.pe/orientacionaduanera/aranceles/Aranceles.html
- SUNAT tariff structure: https://www.sunat.gob.pe/orientacionaduanera/aranceles/estructura.html
- SUNAT Arancel 2022 PDF: https://www.sunat.gob.pe/orientacionaduanera/aranceles/2022/arancel-ad-2022.pdf
- SUNAT theoretical correlations: https://www.sunat.gob.pe/orientacionaduanera/aranceles/correlaciones.html
- Peru MEF tariff policy: https://www.mef.gob.pe/en/economia-internacional/politica-arancelaria
- India DGCIS ITC-HS 2022: https://www.dgciskol.gov.in/Writereaddata/Downloads/ITC-HS_2022.pdf
- DGFT Notification 24/2026-27 (official Gazette): https://egazette.gov.in/WriteReadData/2026/274921.pdf
- DGFT Notification 26/2026-27: https://apeda.gov.in/sites/default/files/dgft_notifications/26_2026_27_Notification.pdf
