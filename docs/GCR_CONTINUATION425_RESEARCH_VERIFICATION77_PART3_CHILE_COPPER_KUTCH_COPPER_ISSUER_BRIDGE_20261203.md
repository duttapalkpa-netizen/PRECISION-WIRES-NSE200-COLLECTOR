# GCR Continuation 425 — Chile (CHL) FY2025-26 copper trade and listed-issuer supply-chain bridge
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 bilateral merchandise trade overlay; Chile; FY2025-26; research-only; ₹0.
Decision: Current Library four-file HS8 pair QA PASS; Chile–copper–Kutch Copper/Adani Enterprises supply-chain channel VERIFIED; exact national HS8 customs-line allocation to KCL NOT_ESTABLISHED. Hindustan Copper–Codelco relationship is an exploration/processing cooperation MoU, not current mine output or a verified Chile import contract. CHL remains PARTIAL / NOT FULL PASS. No country rank, market signal or trade recommendation.

## 1. Mandatory continuity / duplicate-prevention preflight
- Re-fetched Master Continuity & Acceptance Ledger (pre-task blob SHA 8d56f59a8a60f3c4f1994020b52a82971f3bbfa6), GCR Master Priority Queue (blob SHA 0c6e045966156b24dd0eac7ab58bda2fae43f21f), Historical Task Registry (blob SHA 13067ae5ee53b28badc57edb9cbbb8f2df723c77), fixed-63 manifest (blob SHA 9383505f82dace0a4cd64a2932a4bd507d05124c), C422 cross-country issuer bridge, C423 Morocco provenance follow-up, C424 Malaysia/AWL bridge and the earlier C372 initial product screen.
- Fixed cohort remains 63 unique country codes. CHL is a member; no cohort rebuild, substitution or denominator change.
- Reused C372 Chile product leads and C422 commodity-cluster conclusion that copper remains without a named issuer shipment link; no BOP or IMF/BCCh work repeated. The present task is a distinct current-Library raw-file and issuer bridge, not the blocked Chile Q2-2026 BOP task.
- Existing CHL manifest snapshot recorded Import 282 and Export 996 rows. Current Library files were re-opened and their raw bytes audited: Import remains 282 rows, while both current Export files contain 2,713 rows. The previous export count of 996 is not consistent with the current file bytes. Prior hashes are unavailable in the earlier manifest, so this report does not infer whether that discrepancy is a new file version or a stale prior count. Current hashes and row counts below supersede the old snapshot for the current inspected files.

## 2. Current Library files and raw identity
Four current files surfaced through Library semantic search:
- CHILE_IMPORT_HS8_VALUE.xlsx — 282 data rows; 21,205 bytes; SHA-256 c3bd5f478066b509345a22c918926cd8b77f5edc36cd6d0f6ca24b05693f92d1
- CHILE_IMPORT_HS8_QUANTITY.xlsx — 282 data rows; 19,846 bytes; SHA-256 7b19fe69492883cbe3d37f40299b55d7203afcd7225822215a1c1cfec801352f
- CHILE_EXPORT_HS8_VALUE.xlsx — 2,713 data rows; 148,713 bytes; SHA-256 340fdc9d614172c066ea966722029da3e427327ae8f3e3def7413b0bb5167986
- CHILE_EXPORT_HS8_QUANTITY.xlsx — 2,713 data rows; 137,943 bytes; SHA-256 04e51f82df86ee03f56b2d8ba4207cd7b2265eaf436834c00e7b2b8f79bd0239

All files have one Sheet1 tab. Value sheets contain Sr. No., HS Code, HS Description, Country Name, 2025-26_INR, 2025-26_USD. Quantity sheets contain Sr. No., HS Code, HS Description, Country Name, Unit Name, 2025-26_QTY.

## 3. Pair QA and source-code fidelity
| Test | Import | Export |
|---|---:|---:|
| Value rows | 282 | 2,713 |
| Quantity rows | 282 | 2,713 |
| Exact HS-code keyed matches | 282/282 | 2,713/2,713 |
| Value-only / quantity-only | 0 / 0 | 0 / 0 |
| Duplicate HS codes | 0 | 0 |
| HS-description sequence mismatch | 0 | 0 |
| Country-label mismatch | 0 | 0 |
| Blank HS code / description / value / quantity | 0 | 0 |
| Strict numeric 8-digit HS rows | 259/282 | 2,628/2,713 |
| Non-8-digit source strings retained | 23 | 85 |
| Blank/whitespace Unit Name | 1 | 2 |

- Value and Quantity HS-code sequences match row-for-row in both directions.
- All rows identify Country Name = CHILE.
- No code padding, fuzzy matching, parent-code substitution or unit conversion was applied.
- Quantity units are heterogeneous; never sum across KGS, NOS, PRS, MTR, LTR, CBM, TON or other units. The three blank/whitespace unit cells remain exceptions.

## 4. FY2025-26 Library value totals and leading products
Value totals are sums of the USD column in the current Library value workbooks; they are not certified source-side totals because original TIA/DGCIS filter/export receipts and mapping vintage are not attached.

| Direction | USD | INR |
|---|---:|---:|
| India imports from Chile | 5,034,865,724 | 448,042,672,359 |
| India exports to Chile | 1,220,326,802 | 107,688,659,587 |
| Two-way total | 6,255,192,526 | 555,731,331,946 |
| India balance (exports less imports) | -3,814,538,922 | -340,354,012,772 |

The exact INR sums are preserved in the raw files; this report focuses on USD comparison. No FX conversion is performed.

### India imports from Chile — strict HS8 leaders
| HS8 | Description | FY25-26 USD |
|---|---|---:|
| 26030000 | Copper ores and concentrates | 2,199,477,771 |
| 71081290 | Unwrought gold, other forms | 1,817,486,732 |
| 28012000 | Iodine | 243,641,957 |
| 26131000 | Roasted molybdenum ores and concentrates | 175,401,788 |
| 74020010 | Blister copper for electrolytic refining | 121,418,199 |
| 47032100 | Bleached/semi-bleached coniferous chemical wood pulp | 55,875,720 |
| 74020090 | Other unrefined copper; copper anodes | 46,613,650 |
| 47020000 | Dissolving-grade chemical wood pulp | 36,378,460 |
| 72044900 | Other waste and scrap | 33,698,363 |
| 76020010 | Aluminium scrap | 33,059,689 |

Copper-product basket (HS26030000, 74020010, 74020090, 74040012 and 74040022) sums to USD2,382,751,948, or 47.33% of the Library import value total. Copper ore/concentrate HS26030000 alone is USD2.199bn (43.68%). Unwrought gold HS71081290 is USD1.817bn (36.10%). Keep copper, gold, iodine and molybdenum separate; they have different buyers, processing chains and price drivers.

The HS26030000 quantity row records 746,782,626 KGS in the current workbook. This is a source-workbook quantity only, not a verified customs/shipment allocation to a listed issuer.

### India exports to Chile — strict HS8 leaders
| HS8 | Description | FY25-26 USD |
|---|---|---:|
| 87032291 | Spark-ignition passenger cars 1,000–1,500cc | 234,540,428 |
| 30049099 | Other retail medicines | 86,393,575 |
| 87032191 | Spark-ignition passenger cars up to 1,000cc | 30,264,000 |
| 85030090 | Parts of other rotating electric plants | 25,234,709 |
| 85446090 | Other electric conductors above 1,000V | 22,711,636 |
| 73259100 | Grinding balls and similar mill articles | 22,122,567 |
| 76149000 | Other stranded wire/cables | 20,418,643 |
| 42032910 | Industrial-use gloves | 19,243,614 |
| 56081190 | Made-up fishing nets, other than nylon | 18,314,763 |
| 23099090 | Other animal-feed preparations | 17,868,012 |

Product-country leads include vehicles/auto components, pharmaceuticals, electrical machinery, high-voltage conductors, mining consumables and engineering products. The workbook has no exporter/brand/consignee field, so no line is assigned to a particular listed issuer.

## 5. Cross-checks and period boundaries
- Chile's SUBREI official 2025 country sheet reports bilateral exchange of USD5.6918bn, Chilean exports to India USD4.2404bn and Chilean imports from India USD1.4513bn; copper exports to India USD2.3287bn. This is CY2025 Chile-side data, not the FY2025-26 India-side Library period. It provides broad context, not exact workbook reconciliation.
- India's Embassy in Santiago reports 2025 bilateral trade USD5.38bn, Indian imports USD3.97bn and exports USD1.41bn, and identifies copper concentrate, molybdenum, iodine and gold among India's imports from Chile. The difference from SUBREI is retained as a source/scope discrepancy; neither is silently substituted for the FY25-26 Library values.
- WITS/UN Comtrade 2025 HS6 data reports India imports of HS260300 from Chile USD1.749bn / 623,550 tonnes, while Chile's exporter-reported 2025 data reports exports to India USD2.2218bn / 203,458 tonnes. These are CY2025 HS6 partner-reported values and differ materially in quantity; they are not merged into the FY25-26 HS8 series. Treat as a reconciliation flag requiring source/period/valuation/mirror-trade investigation, not as proof the Library file is wrong.
- Source receipts, original TIA query/filter parameters, authenticated extraction timestamp/timezone and effective FY25-26 HS mapping vintage remain UNKNOWN. A portal note about the latest 2026-27 mapping cannot certify the mapping vintage applied to these files.

## 6. Listed-issuer transmission evidence
### A. Adani Enterprises (NSE: ADANIENT) — Kutch Copper (KCL) — Chile copper concentrate
- Codelco's official 1-Apr-2025 release says it agreed to supply copper concentrates to Kutch Copper from 2025; the same release records a separate MoU with Hindustan Copper for cooperation and information exchange in exploration, exploitation and processing.
- Codelco's official 21-Nov-2025 release says Kutch Copper Ltd (KCL), a subsidiary of Adani Enterprises, signed a non-binding MoU to explore three copper projects in Chile. The MoU provides technical/legal information exchange and due diligence; it is not a commissioned mine or guaranteed output contract.
- Adani's official 12-Nov-2026 release confirms KCL and Codelco signed another MoU for potential exploration partnership at the Kaburkaala copper project in Chile's Calama belt. This is a proposed exploration partnership, not current production or a guaranteed future offtake.
- Adani Enterprises' official copper business page identifies KCL as a wholly owned AEL subsidiary, with a 0.5 MTPA copper smelting/refining complex at Mundra and ongoing production/sales ramp-up of cathodes and cast rods.
- Therefore a direct company-country-product supply-chain channel is VERIFIED: Chile/Codelco copper concentrate → KCL → Adani Enterprises (listed parent). The national India import HS26030000 USD2.199bn and blister/anode HS74020010/74020090 lines are NOT allocated to KCL; no customs importer, bill of entry, shipment ID, supplier invoice or KCL-specific import value was present in the Library workbooks.
- The 2026 exploration MoU is long-horizon strategic optionality, not a near-term revenue catalyst. Do not infer reserves, production start, output, cost, purchase volume or earnings uplift.

### B. Hindustan Copper (NSE: HINDCOPPER) — Codelco cooperation
- Codelco's official 1-Apr-2025 release confirms a preliminary MoU with Hindustan Copper for cooperation and information exchange on exploration/exploitation properties and mineral processing.
- This verifies a Chilean counterpart and copper-sector cooperation channel only. It does not establish current Chile-origin copper shipments to Hindustan Copper, an awarded mine, production, contract value or near-term earnings. The 2026 Reuters report describes prospective Chile asset due diligence and possible future supply arrangements; production from any contemplated mine could be many years away. Keep status EXPLORATORY / NOT_CURRENT_SUPPLY.
- Hindalco (NSE: HINDALCO) remains a relevant Indian copper processor, but no direct Chile-specific contract or shipment to Hindalco was established in this bounded task. Do not infer a Chile link from its sector role.

## 7. Evidence-grade matrix
| Country-product channel | Indian listed issuer | Evidence grade | Not established |
|---|---|---|---|
| Chile → copper concentrate → KCL | Adani Enterprises (NSE ADANIENT) | VERIFIED direct Codelco supply arrangement to KCL; subsidiary relationship verified | National HS8 line allocation, shipment/value share, FY26 importer split, KCL Chile-specific procurement quantity/value, segment earnings sensitivity |
| Chile → copper exploration / processing cooperation | Hindustan Copper (NSE HINDCOPPER) | OFFICIAL MoU / exploratory cooperation | Current supply, commissioned asset, production, offtake, revenue or earnings |
| Chile → copper ores/concentrates HS26030000 | Hindalco / other copper processors | Product/sector relevance only | Direct Chile counterparty or customs shipment link |
| Chile → gold HS71081290, iodine HS28012000, molybdenum HS26131000 | Listed refiners/chemical/mining users | Product exposure only | Named importer/issuer, contract, materiality or shipment |

## 8. Gate status
| Gate | Status |
|---|---|
| CHL fixed-63 membership | PASS (reused) |
| Current four raw Library files identified and SHA-256 captured | PASS |
| Import exact Value/Quantity pair | PASS 282/282 |
| Export exact Value/Quantity pair | PASS 2,713/2,713 |
| Duplicate / unmatched / description / country mismatch | PASS (zero) |
| Strict HS8 completeness | PARTIAL (23 import / 85 export non8) |
| Quantity Unit Name coverage | PARTIAL (1 import / 2 export blank) |
| Chile–Codelco–KCL supply chain channel | VERIFIED |
| KCL national HS8 line allocation | UNKNOWN / NOT_ESTABLISHED |
| Hindustan Copper current supply from Chile | NOT_ESTABLISHED; exploratory MoU only |
| Hindalco Chile issuer link | NOT_ESTABLISHED |
| Original DGCIS/TIA receipt/filter/source URL | NOT_CAPTURED |
| Authenticated extraction timestamp/timezone | UNKNOWN |
| Effective FY25-26 HS mapping vintage | UNKNOWN |
| Issuer financial materiality / segment revenue sensitivity | NOT_CAPTURED |
| Synchronized NSE/sector/FX/copper/VIX/FPI-DII panel | NOT_CAPTURED |
| Matured H+1/H+3/H+5 outcomes | NOT_CAPTURED |
| Comparable 63-country score / rank | NOT_AUTHORIZED |

## 9. Next bounded actions
1. Preserve the four current Chile files and hashes; investigate why the old manifest showed 996 export rows while the current files show 2,713, using any prior raw file version/receipt if it becomes available. Do not overwrite historical evidence.
2. Recover original TIA/DGCIS source URL, country/direction/FY filter receipt, extraction timestamp/timezone and applicable HS mapping revision for the four workbooks.
3. Seek KCL/AEL official exchange filings or annual-report disclosures that quantify Chile-origin concentrate procurement, KCL import volumes/values, supply agreement duration and copper-segment contribution; do not allocate the national HS8 value without transaction evidence.
4. Track HINDCOPPER/Codelco only for a genuine executed mine/offtake/production milestone; do not treat exploration MoUs as current supply.
5. Continue next unclosed fixed-63 issuer/product gate, reusing all accepted country QA and the C422 bridge. Calculate 40/25/20/10/5 scores only when the full 63-country data/provenance/issuer comparability rule is satisfied.

## 10. Sources
- Codelco official, 1-Apr-2025 — Codelco supply agreement to KCL and separate HCL cooperation MoU: https://www.codelco.com/maximo-pacheco-se-reunio-con-el-presidente-del-grupo-adani-en-india-y
- Codelco official, 21-Nov-2025 — KCL/Codelco Chile exploration MoU: https://www.codelco.com/codelco-y-grupo-adani-de-india-firman-acuerdo-para-avanzar-en-la
- Adani official, 12-Nov-2026 — KCL/Codelco Kaburkaala exploration MoU: https://www.adani.com/newsroom/media-releases/adanis-kutch-copper-and-chiles-codelco-sign-strategic-mou-for-exploration-of-kaburkaala-project
- Adani Enterprises copper business / KCL subsidiary and capacity: https://www.adanienterprises.com/businesses/materials/copper
- Adani Enterprises Integrated Annual Report FY2025-26: https://www.adanienterprises.com/-/media/project/enterprisesv1/investors/investor-downloads/annual-report/ael-fy26.pdf
- Embassy of India, Santiago, India–Chile Bilateral Brief: https://indianembassysantiago.gov.in/chile-bilateral-brief.php
- Chile SUBREI official India country sheet 2025: https://www.subrei.gob.cl/docs/default-source/fichas-pais/india-anual2025.pdf
- WITS/UN Comtrade India imports HS260300 by partner, 2025: https://wits.worldbank.org/trade/comtrade/en/country/IND/year/2025/tradeflow/Imports/partner/ALL/product/260300
- WITS/UN Comtrade Chile exports HS260300 by partner, 2025: https://wits.worldbank.org/trade/comtrade/en/country/CHL/year/2025/tradeflow/Exports/partner/ALL/product/260300
- Reuters, 10-Aug-2026 — prospective HCL Chile mine diligence; long lead time: https://www.reuters.com/world/india/indias-hindustan-copper-plans-sell-copper-concentrate-sourced-chile-hindalco-adani-2026-08-10/

## 11. Integrity controls
₹0; free official/company/exchange sources only; no paid API, external contact, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion, mixed-unit quantity aggregation, fabricated timestamp or forced issuer allocation. Fixed 63-country cohort unchanged. No BOP/BCCh/IMF retry. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch or production integration. UNKNOWN is neither PASS nor FAIL.
