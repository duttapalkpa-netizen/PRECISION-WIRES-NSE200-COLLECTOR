# Research Verification 76 — Part 5 / GCR Continuations 388–389: Angola path check and Albania four-file HS8 trade audit
Date: 2026-12-03 (Asia/Kolkata)
Fixed cohort: 63 countries; no denominator change.

## 1. Mandatory preflight
- Reopened the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 trade inventory. Current manifest before this work: 63 country rows; 33 NOT_INVENTORIED, 9 FILES_FOUND_PAIRING_PASS, 2 FILES_FOUND_PAIRING_PASS_COVERAGE_EXCEPTION_OPEN, 12 PATH_CHECKED, 5 EXCEPTION_AUDITED_PARTIAL and 2 FILES_FOUND_PATH_ALIAS_UNRESOLVED.
- C387 Mongolia is already recorded and verified; no repeat of its four-file QA.
- The next manifest country was AGO Angola. A Library search for Angola import/export HS8 FY2025-26 files and recursive inspection of the four known trade roots (/DGCIS Trade Data, /Trade Data, /Trade_Data, /TradeData) found no Angola-named country files/folder. The only country folder in /DGCIS Trade Data is Afghanistan; no Angola folder/file was present in the inspected roots. This is a bounded PATH_CHECKED result, not proof that no Angola data exists anywhere in the Library.
- As no Angola trade files were found in the inspected roots, no fabricated rows or proxy data were used. To maintain progress, the next country ALB was selected and its four existing directional files were audited. The 63-country denominator is unchanged.

## 2. C388 — Angola (AGO) bounded Library path check
- Exact-name/semantic Library searches for Angola import value, import quantity, export value and export quantity did not surface country files.
- Recursive folder inspection: /DGCIS Trade Data (8 items; Afghanistan only); /Trade Data (36 items; no Angola); /Trade_Data (140 items; no Angola); /TradeData (12 items; no Angola).
- Status: PATH_CHECKED. Do not interpret as NOT_AVAILABLE or zero trade. Reopen only if new Angola files, an Angola country folder, or a distinct Library location/source receipt is supplied/discovered.
- No external source substitute was used to fabricate HS8 rows.

## 3. C389 — Albania (ALB) Library file inventory and raw integrity
Four files in /Trade Data/ALBANIA:
| Direction / layer | File | Product rows (excluding TOTAL) | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | ALBANIA_PAIR_B_VALUE_HS8.csv | 13 | 1,498 | 117944cb7eb33be69abd0ca52e9820469b9b8f5f6f55cd569f80fa300c95180f |
| Import quantity | ALBANIA_PAIR_B_VOLUME_HS8.csv | 13 | 1,526 | 69b371e175bd893cb874e848a571736e40cd913276f98eb68a25db51de95182d |
| Export value | ALBANIA_PAIR_A_VALUE_HS8.csv | 701 | 57,439 | ea41af07d77607cb68b3df8c31ed2cfb76e97c5bf43f7c9650b78c309ab7edf6 |
| Export quantity | ALBANIA_PAIR_A_VOLUME_HS8.csv | 701 | 57,510 | 587c4961940557afec7a6fa4ae3d4a849d54c09c7519ab33afb1bf1d6bd21858 |

## 4. Pairing, HS8 and data-quality QA
- Import value/quantity exact HS-string join: 13/13; zero unmatched either side, zero duplicates, zero shared-code description mismatches, zero country-label mismatches. All 13 codes are exactly eight numeric characters. Quantity units: KGS 12, NOS 1; no blank units/descriptions.
- Export value/quantity exact HS-string join: 701/701; zero unmatched either side, zero duplicates, zero shared-code description mismatches, zero country-label mismatches. All 701 codes are exactly eight numeric characters. Export quantity unit distribution: KGS 451, NOS 205, SQM 26, PRS 10, KG 3, MTR 3, CRT 1, blank 2. Do not combine heterogeneous quantity units.
- The original CSV bytes preserve leading zero HS strings such as 09011149 and 09072000. A spreadsheet preview may render some values as numeric floats; QA used original raw CSV strings and did not coerce or normalize the codes.
- Pairing gate PASS both directions. Strict numeric HS8 gate PASS both directions. Two blank export Unit Name values remain a coverage/data-quality exception; no unit was inferred.

## 5. FY2025-26 value totals and reconciliation
- Import total row: USD 4.783m (INR 42.427 crore); sum of displayed HS8 line items equals USD 4.783m.
- Export total row: USD 88.227m (INR 780.385 crore); sum of displayed rounded HS8 line items is USD 88.201m (INR 780.372 crore), a USD 0.026m / INR 0.013 crore displayed-line rounding residual. Preserve the reported total row and disclose the residual; do not force-adjust any HS8 line.
- Combined total-row bilateral value: USD 93.010m. Embassy of India Tirana / Department of Commerce publishes FY2025-26 export USD88.23m, import USD4.78m, total USD93.01m. This is a strong aggregate reconciliation, but not a substitute for the missing source filter receipt, extraction timestamp or HS mapping vintage.
- Embassy page identifies India's main exports to Albania as ceramic products, coffee, engineering goods, minerals, marine products and electronic goods; main imports include ferro-chromium, iron and steel, marble/travertine, metal scrap, salt/sulphur/earths/stones. Source: https://indembtirana.gov.in/bilateral-relations.

## 6. Product leaders in Albania HS8 workbook
### India imports from Albania (13 HS8 lines; USD)
| HS8 | Description | USD |
|---|---|---:|
| 72024100 | Ferro-chromium, carbon content >4% | 3,100,000 |
| 25151210 | Blocks of marble and travertine | 1,360,000 |
| 79020010 | Zinc scrap | 95,000 |
| 74040012 | Copper scrap | 64,000 |
| 78019920 | Unrefined lead | 61,000 |
| 72044900 | Other waste and scrap | 25,000 |
| 12119090 | Other plants/parts for perfumery/pharmacy etc. | 24,000 |
| 64069090 | Other footwear parts | 19,000 |
| 25062090 | Quartzite | 11,000 |
| 76020010 | Aluminium scrap | 10,000 |
| 47079000 | Other waste and scrap | 9,000 |
| 74040022 | Brass scrap | 3,000 |
| 84333000 | Other haymaking machinery | 2,000 |

Ferro-chromium and marble/travertine account for USD4.460m, about 93.2% of Albania's USD4.783m import total in this workbook. WITS/UN Comtrade calendar-2025 HS6 data separately records India importing USD2.743m / 1,211,140 kg of HS720241 ferro-chromium from Albania; calendar year and HS6 scope are not identical to this FY/HS8 workbook, so this is corroboration, not an exact row-level vintage reconciliation. Source: https://wits.worldbank.org/trade/comtrade/en/country/IND/year/2025/tradeflow/Imports/partner/ALL/product/720241.

### India exports to Albania (701 HS8 lines; USD)
| HS8 | Description | USD |
|---|---|---:|
| 69072100 | Ceramic tiles, water absorption ≤0.5% | 35,644,000 |
| 09011149 | Robusta coffee, cherry, other grade | 10,546,000 |
| 68022390 | Other worked granite/stone | 5,516,000 |
| 09011141 | Robusta coffee, cherry AB | 3,221,000 |
| 69072200 | Ceramic tiles, water absorption >0.5% and ≤10% | 1,606,000 |
| 84328020 | Rotary tillers | 1,495,000 |
| 48239019 | Decorative laminates | 1,491,000 |
| 03074320 | Whole frozen squid | 1,375,000 |
| 87019200 | Tractors, 18–37 kW | 1,249,000 |
| 30049099 | Other retail medicines | 1,204,000 |
| 84329090 | Parts of agricultural/horticultural machinery | 1,127,000 |
| 48025610 | Litho/offset paper | 1,113,000 |
| 84322990 | Other ploughs | 1,012,000 |
| 03074310 | Frozen cuttlefish | 972,000 |
| 39232990 | Other plastic sacks/bags | 696,000 |

Ceramic HS8 lines 69072100 and 69072200 total USD37.250m; the largest line 69072100 alone is about 40.4% of the USD88.227m export total. Robusta coffee HS8 lines 09011149 and 09011141 total USD13.767m. The 2025 UN Comtrade/WITS HS6 record reports India as the largest exporter to Albania under HS690790, USD41.189m and 11.135m sqm. The HS6 classification and calendar-year period are not an exact match to FY25-26 HS8 69072100/69072200; use only as broad product-flow corroboration. Source: https://wits.worldbank.org/trade/comtrade/en/country/All/year/2025/tradeflow/Exports/partner/ALB/product/690790.

## 7. Indian listed issuer/product gate
- The four HS8 files contain no exporter, importer, consignee, bill-of-entry, invoice or named manufacturer fields. No Indian listed company can be assigned to the ferro-chromium, marble, ceramic-tile or coffee lines from these files alone.
- Public trade sources corroborate country/product flows but do not identify an Indian listed issuer. Shipment-data snippets with masked importer identities are not sufficient for issuer attribution.
- Therefore exact issuer-to-HS8 linkage remains NOT_ESTABLISHED for Albania. No company revenue, order-book, margin, country rank, GCR composite score or stock signal is inferred.
- Product-to-sector research leads only: ferro-chromium may be relevant to stainless/steel value chains; ceramic tiles to Indian ceramic manufacturers/exporters; coffee to coffee exporters. These are industry relevance observations, not named-company evidence.

## 8. Acceptance matrix and remaining gates
| Gate | Angola | Albania |
|---|---|---|
| Library path/file discovery | PATH_CHECKED; no country files found in inspected roots | PASS; four files found |
| Import value/quantity pairing | NOT_TESTED | PASS 13/13 |
| Export value/quantity pairing | NOT_TESTED | PASS 701/701 |
| Strict numeric HS8 | UNKNOWN | PASS 13/13 and 701/701 |
| Unit quality | UNKNOWN | PARTIAL; 2 blank export units |
| Aggregate official cross-check | NOT_TESTED | PASS rounded Embassy total-row match |
| Source filter/query receipt | UNKNOWN | UNKNOWN |
| Extraction timestamp | UNKNOWN | UNKNOWN |
| Effective HS mapping vintage | UNKNOWN | UNKNOWN |
| Listed issuer exact-HS8 link | NOT_ESTABLISHED | NOT_ESTABLISHED |
| Country FULL_PASS / GCR ranking | NOT_AUTHORIZED | NOT_AUTHORIZED |

## 9. Next actions
1. Angola: reopen only if four direction-specific files or a country-specific Library folder/new source receipt appears; do not treat PATH_CHECKED as no trade.
2. Albania: recover official DGCIS/TIA filter receipt, extraction timestamp and effective HS mapping vintage; resolve two blank export units from source evidence; retain the USD26k export rounded-line residual without adjustment.
3. Search official company filings/stock-exchange disclosures for Albania-specific shipments/contracts and exact HS8 products. No issuer mapping until shipment/contract attribution is explicit.
4. Continue with next fixed-63 NOT_INVENTORIED member after fresh preflight.

## 10. Constraints and integrity
- SHA-256 hashes computed from exact raw Library CSV bytes. No row edits, HS padding, fuzzy joins, parent-code substitutions or unit conversions.
- ₹0 spend; no paid APIs; no external contact; no production integration or workflow dispatch.
- Fixed 63-country cohort retained. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 and Engines A–E unchanged.
