# Research Verification 76 — Part 5 / GCR Continuations 402–403: Timor-Leste path check and Türkiye four-file HS8 audit
Date: 2026-12-03 (Asia/Kolkata)

## 1. Preflight and queue selection
- Reopened the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 manifest before selection.
- Fixed cohort remains 63 countries. At preflight, 6 remained NOT_INVENTORIED; next was TLS Timor-Leste, followed by TUR Türkiye.
- TJK C401 had been read-back verified and was not repeated.

## 2. C402 — Timor-Leste (TLS) bounded path check
- Country-specific semantic Library searches for Timor-Leste / Timor Leste import/export HS8 value and quantity did not surface a matching country file.
- Recursive inspection of /DGCIS Trade Data, /Trade Data, /Trade_Data and /TradeData surfaced no Timor-Leste country file/folder in those inspected roots.
- Search results included generic datasets whose rows were labelled U K or other countries; these were excluded as non-matching. Status PATH_CHECKED only, not proof of no trade or whole-Library absence.

## 3. C403 — Türkiye (TUR) four Library files and raw integrity
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | TURKEY_IMPORT_HS8_VALUE_INR_USD_2025-26_2026-12-02.xlsx | 3,111 | 619,859 | 9971762ed8bacf0d2023bbd6f5d19a75ff090f313a0138418c80b37a072aa21c |
| Import quantity | TURKEY_IMPORT_HS8_QUANTITY_2025-26_2026-12-02.xlsx | 3,111 | 351,378 | e78c295741ed19a8decbefe2dbfff52d0fba8d11223cb76db97f85ca6674e9da |
| Export value | TURKEY_EXPORT_HS8_VALUE_INR_USD_2025-26_2026-12-02.xlsx | 4,884 | 1,020,155 | ad595ca85fc370dcbbe1ee811f23a99d8edeaced06df2d50a608d5b12728819a |
| Export quantity | TURKEY_EXPORT_HS8_QUANTITY_2025-26_2026-12-02.xlsx | 4,884 | 567,190 | d5780cf0562ea92b54ca8266ed97258bf7a617bd1649a12282031119dcbd0cfd |

## 4. Exact pair / strict-HS8 QA
- Import value/quantity exact HS-string join 3,111/3,111; Export value/quantity 4,884/4,884. Both directions: zero unmatched, zero duplicate HS codes, zero description mismatches and zero country-label mismatches.
- Strict numeric HS8: Import 3,055/3,111 (56 non8); Export 4,757/4,884 (127 non8). All non8 source strings retained unchanged; no zero-padding, fuzzy matching, parent-code substitution or unit conversion.
- Blank Unit Name: Import 4 rows; Export 2 rows. Import blank-unit HS rows include HS68021000 (stone tiles), HS99930090 (special transactions), HS99930020 (returned goods), HS99930010 (samples). Export blank-unit rows are HS99930090 and HS99930010.
- Pairing PASS both directions; strict-HS8 PARTIAL both directions.

## 5. Period totals and official reconciliation
- Both value workbooks contain all 12 FY2025-26 USD monthly columns plus six FY2026-27 columns. Only the 12 FY2025-26 columns were included; FY2026-27 was excluded.
- Workbook sums: India imports from Türkiye USD2,342.298363m; India exports to Türkiye USD4,544.876040m; combined USD6,887.174403m.
- Embassy of India Ankara / DoC FY2025-26 table reports exports USD4,544.88m, imports USD2,342.78m and total USD6,887.65m. Export workbook agrees to rounding; import is lower by USD0.481637m (~0.021%); combined is lower by USD0.475597m (~0.007%). This is a close aggregate cross-check, not a substitute for source receipt or HS mapping vintage.
- Source filter/query receipt, extraction timestamp and effective HS mapping vintage remain UNKNOWN.
- Important official-page internal inconsistency: narrative paragraph says India’s imports from Türkiye stood at USD3.78bn, while the FY2025-26 table states USD2,342.78m and total trade USD6,887.65m. The table reconciles with exports to the stated total and is the benchmark used here; the narrative figure is flagged, not silently reconciled.

## 6. Leading product patterns — FY2025-26 workbook totals
### India imports from Türkiye — top HS8
| HS8 | Description | USD |
|---|---|---:|
| 27090010 | Crude petroleum | 351,104,320 |
| 84111200 | Turbo-jets, thrust >25 kN | 292,610,713 |
| 25151210 | Marble/travertine blocks | 184,193,697 |
| 71081290 | Other unwrought gold | 84,575,424 |
| 27101971 | Base oil | 79,726,836 |
| 72042190 | Stainless steel scrap | 66,769,576 |
| 28401900 | Other disodium tetraborates | 50,203,257 |
| 28362010 | Dense disodium carbonate | 45,861,617 |
| 84221100 | Household dishwashers | 41,710,412 |
| 31053000 | Diammonium hydrogenorthophosphate | 33,486,452 |

### India exports to Türkiye — top HS8
| HS8 | Description | USD |
|---|---|---:|
| 85171300 | Smartphones | 213,697,404 |
| 87089900 | Other motor-vehicle parts/accessories | 137,810,408 |
| 72023000 | Ferro-silico-manganese | 130,509,351 |
| 85030090 | Parts of other rotating electric plants | 71,897,140 |
| 76012020 | Alloyed aluminium billets | 71,462,100 |
| 76011010 | Non-alloy aluminium ingots | 69,891,171 |
| 54023300 | Textured polyester yarn | 66,623,706 |
| 27101944 | Automotive diesel fuel | 63,748,539 |
| 55041019 | Other artificial staple fibres | 60,900,562 |
| 71023910 | Worked non-industrial diamonds | 59,912,845 |

- Non8 imports total USD43.740529m; non8 exports total USD103.643719m. The largest non8 import strings include apples HS8081000 USD26.845159m and whey powder HS4041020 USD3.593039m. Largest non8 export strings include coffee HS9011149 USD20.423755m, black tea HS9024010 USD19.087557m and cumin seeds HS9093129 USD19.006145m. These remain exceptions, not padded HS8.
- Embassy broad principal export categories include iron/steel USD446m, auto components USD302m, telecom instruments USD217m, man-made yarn/fabrics USD212m and electrical machinery USD190m. Principal imports include crude petroleum USD351m, electric machinery USD329m, granite/natural stone USD190m, inorganic chemicals USD155m and industrial machinery for dairy USD154m. Broad categories provide a reasonableness context, not exact row attribution.

## 7. Listed Indian issuer / product linkage
- **Samvardhana Motherson International Ltd (NSE: MOTHERSON)** has named Turkish subsidiaries/operations including SMR Plast Met Automotive Tech Turkey and SMR Plast Met Molds and Tools Turkey; official group material describes automotive components, moulded parts and tooling. This supports a listed issuer / Türkiye / auto-component product-presence lead.
- The workbook's HS87089900 vehicle-parts line is USD137.810m, but the files contain no exporter, consignee, invoice or shipment counterparty fields. Motherson's Turkish local operations do not prove that it supplied the India-to-Türkiye HS87089900 export flow. Exact HS8 issuer shipment attribution = NOT_ESTABLISHED.
- Crude-oil, smartphone, aluminium and steel flows are not assigned to listed companies without named seller/buyer/shipment evidence. No issuer revenue, order book, margin or stock signal is inferred.

## 8. Acceptance matrix
| Gate | Result |
|---|---|
| Four Library files found | PASS |
| Import exact pairing | PASS 3,111/3,111 |
| Export exact pairing | PASS 4,884/4,884 |
| Import strict HS8 | PARTIAL 3,055/3,111 |
| Export strict HS8 | PARTIAL 4,757/4,884 |
| Blank quantity units | OPEN 4 import / 2 export |
| FY2025-26 month coverage | PASS; 12 months used, FY26-27 excluded |
| Official aggregate reconciliation | CLOSE; export rounded PASS, import residual USD0.482m |
| Source receipt/filter, extraction timestamp, HS mapping vintage | UNKNOWN |
| Country-product listed issuer presence | VERIFIED Motherson auto-components / Türkiye |
| Exact listed issuer-to-HS8 shipment | NOT_ESTABLISHED |
| Country FULL_PASS / GCR rank / composite / stock signal | NOT_AUTHORIZED |

## 9. Next actions
1. Obtain source receipt/filter/query parameters, exact extraction timestamp and HS mapping vintage for the four Türkiye files.
2. Resolve 56 import and 127 export non8 strings, plus 4/2 blank units, only through source-backed correction.
3. Search public customer/contract/shipment evidence before attributing HS87089900 to Motherson or any other listed issuer.
4. Continue with next fixed-63 NOT_INVENTORIED member, Tanzania (TZA), after fresh preflight.

## 10. Integrity
- Raw SHA-256 captured from exact Library bytes. No source rows edited.
- FY2026-27 columns excluded from FY2025-26 calculations.
- ₹0 spend, no paid APIs, no external contact, no workflow dispatch, no production changes.
- CORE-672, Engines A–E, production selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
