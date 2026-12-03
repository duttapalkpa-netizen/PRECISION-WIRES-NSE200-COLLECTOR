# Continuation 437 — Research Verification 79 Part 4: Peru Official Classification & Unresolved Code Resolution
Date: 2026-12-03

## Decision
**PUBLIC-SOURCE AUDIT COMPLETED; SUNAT PRODUCT-SPECIFIC CLARIFICATION PENDING.** The official public sources reviewed do not provide an India ITC(HS) ↔ Peru NANDINA bilateral concordance. No external contact was made. No one-to-one mapping is certified; Peru remains BLOCKED / NOT_ACCEPTED and GCR Peru remains NOT_COMPLETE / NOT_CERTIFIED.

## Scope and method
- Reconciled the 14 C435 directional exception rows (12 distinct Indian ITC(HS) eight-digit keys) against the saved Peru national 10-digit → NANDINA8 crosswalk and SUNAT Arancel 2022.
- Used HS6 prefix only to enumerate candidate Peru tariff lines. It is not a bilateral concordance and cannot certify a product relationship.
- C435 underlying bilateral source rows have blank item descriptions; therefore the actual commercial product cannot be independently resolved from those rows alone.
- Preserved Peru national 10-digit codes, original tariff descriptions and ad valorem fields in the C437 workbook; no parent-to-child value allocation was performed.

## Official Peru classification findings
1. SUNAT states that NANDINA is eight digits and Peru's national tariff subheading adds two digits; exact Peru tariff identification therefore requires all ten digits. See SUNAT structure: https://www.sunat.gob.pe/orientacionaduanera/aranceles/estructura.html
2. SUNAT's published theoretical correlation index lists Peru tariff correlations (including 2017–2022, CUODE, NALADISA and PECO) but no India-specific bilateral concordance: https://www.sunat.gob.pe/orientacionaduanera/aranceles/correlaciones.html
3. Arancel de Aduanas 2022 is the published tariff basis reviewed. Relevant published lines:
   - 0811.90.92.00 = Camu Camu (Myrciaria dubia), A/V 11%: https://www.sunat.gob.pe/orientacionaduanera/aranceles/2022/arancel-ad-2022.pdf
   - 1302.19 family includes Uncaria tomentosa retail extract (1302.19.11), soy extract (1302.19.20), and residual “Los demás” lines; no Withania somnifera- or Emblica officinalis-specific Peru line was found in this tariff: same PDF.
   - 8421.99.10.00 = filter elements of the type used in engine filters; 8421.99.90.00 = other: same PDF.

## India ITC(HS) version and update gate
- India base nomenclature remains ITC(HS) 2022 in the official DGFT amendment instruments reviewed.
- Notification 24/2026-27, dated 22-Jul-2026, amends Schedule-I Import Policy and states immediate effect; Gazette: https://egazette.gov.in/WriteReadData/2026/274921.pdf
- Notification 26/2026-27, dated 27-Jul-2026, amends Schedule-II Export Policy and states immediate effect; official PDF: https://apeda.gov.in/sites/default/files/dgft_notifications/26_2026_27_Notification.pdf
- Notification 26 explicitly identifies 08119092 as Blueberries and 13021921 as Withania somnifera, 13021925 as Emblica officinalis, and 13021939 as Other.
- DGCIS's public ITCHS page lists editions 2003, 2007, 2012 and 2017: https://dgciskol.gov.in/Itchs.aspx
- DGCIS eight-digit lookup page currently displays “New Website Coming Soon”: https://www.dgciskol.gov.in/Display8DigitCode.aspx
- Department of Commerce TradeStat help states its latest DGCIS directory is April 2024 and warns old codes may be dropped or reallocated: https://tradestat.commerce.gov.in/meidb/help
- Therefore a distinct, downloadable DGCIS FY2026-27 full directory/version and its effective date were **NOT VERIFIED**. DGFT notifications provide official schedule amendments, not proof that a separate DGCIS FY26-27 master directory was obtained.

## 14 directional exception outcomes
- 08104020 (Import): Peru 08104000 is a broad Vaccinium category; candidate only, not item-specific proof.
- 08119092 (Import): direct numeric collision rejected. India = Blueberries; Peru 0811.90.92.00 = Camu Camu.
- 08119099 (Import): Peru residual “Los demás”; generic label is not sufficient to prove item-level equivalence.
- 13021939 (Import and Export): Indian “Other” cannot be uniquely allocated across Peru's 1302.19 tariff splits.
- 13021921 (Export): India = Withania somnifera; no Peru species-specific tariff line found; Peru's listed 1302.19 specific botanical line is Uncaria tomentosa retail.
- 13021925 (Export): India = Emblica officinalis; no Peru species-specific tariff line found.
- 84219990 (Import and Export): Peru candidates include engine-filter elements (8421.99.10) and residual Other (8421.99.90); no unique product match.
- 29242999 (Export): Peru 2924.29 has multiple national splits; exact molecule absent from C435 bilateral source row.
- 29333999 (Export): Peru 2933.39 has multiple national splits; exact molecule absent.
- 39232999 (Export): Peru distinguishes blood-collection bags, parenteral-solution packaging and other; Indian “Other” alone is insufficient.
- 84159090 (Export): Peru 84159000 is broad “Parts”; not item-level proof.
- 84219910 (Export): direct numeric collision rejected. India = household-type RO membrane element; Peru 8421.99.10.00 = engine-filter elements.

## Acceptance matrix
- Public-source classification review: COMPLETED.
- 14-row candidate reconciliation: COMPLETED.
- Official India↔Peru bilateral concordance: NOT LOCATED.
- DGCIS FY2026-27 master directory/version: NOT VERIFIED.
- SUNAT written product-specific classification clarification: NOT REQUESTED; no external contact without explicit user approval.
- Certified one-to-one mappings: 0/14.
- Direct numeric scope collisions: 2 (08119092, 84219910), both rejected.
- Peru parent: BLOCKED / NOT_ACCEPTED.
- GCR Peru: NOT_COMPLETE / NOT_CERTIFIED.
- No issuer materiality, company exposure, country rank or stock signal computed.

## Next required evidence
1. Obtain the DGCIS FY2026-27 full eight-digit directory with publication/version date and effective date, or an official statement confirming the operative directory.
2. Obtain actual item-level commercial descriptions/specifications for the 14 C435 rows (not merely HS labels).
3. Only after explicit approval, send SUNAT a written request for item-specific classification clarification for the unresolved tariff items.
4. Store each accepted relationship with source, source version, effective date, direction, relation type (exact / one-to-many / many-to-one / HS6 candidate only), and evidence status.

## Controls
₹0 research spend. Fixed 63-country cohort unchanged. PRECISION-WIRES V11.3 production selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL. No external contact was made.
