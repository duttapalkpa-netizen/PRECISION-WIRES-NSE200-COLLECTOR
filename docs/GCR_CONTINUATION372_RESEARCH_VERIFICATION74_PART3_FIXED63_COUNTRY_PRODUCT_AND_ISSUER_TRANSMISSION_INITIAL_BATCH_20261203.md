# Research Verification 74 — Part 3: Fixed-63 Country × Product × Indian Listed-Sector Transmission (initial evidence batch)
Date: 2026-12-03 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Decision: INITIAL COMPARATIVE EVIDENCE BATCH COMPLETE; full 63-country comparison NOT_CERTIFIED. No country score, issuer materiality pass, or stock signal.

## 1. Mandatory continuity preflight and duplicate prevention
- Re-read the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, immutable fixed-63 cohort CSV, India Trade Exposure / Indian Equity Market Country Priority Overlay, and relevant prior country reports.
- Current fixed cohort file: `docs/evidence/imf_bop_emde_20261119/coverage_qa/2026Q2_both_legs_candidate_cohort.csv`; 63 rows / 63 unique country codes; blob SHA-1 `31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8`; cohort membership and denominator unchanged.
- Reused prior accepted work: Peru C353/C363 pair alignment and C355/C369 mapping diagnostics; Uruguay C360 import pair alignment; Serbia C361 import pair alignment; Nigeria C362 import/export pair alignment. No accepted PASS task rerun.
- Reused prior country product evidence in C360-C363. This Part-3 task is a distinct cross-country trade-product comparison, not a repeat of national BOP validation.
- The separate research-only priority policy remains 40/25/20/10/5 (bilateral trade scale / strategic commodity criticality / Indian listed-sector transmission / shock relevance / source quality). It is not a production weight. No normalized 63-country score is calculated until the cohort has comparable validated inputs.

## 2. Bounded Library inventory inspected
Eighteen fixed-cohort country locations were checked: CHN, IDN, BRA, CHL, THA, VNM, BGD, PHL, NGA, SRB, URY, PER, SAU, ZAF, NPL, LKA, KAZ and MYS. This is a bounded inventory, not a complete 63-country scan.
- Twelve countries have four separately named Value/Quantity Import/Export source-file candidates: CHN, IDN, BRA, CHL, THA, VNM, BGD, PHL, NGA, SRB, URY and PER. File presence is not pair or provenance acceptance.
- SAU: two direction-specific multi-tab workbooks plus a separate audit and exception-mapping register; embedded quantity tabs require validation.
- ZAF: two direction-specific workbooks combine monthly Value and Quantity columns; embedded row/key QA remains to be completed.
- NPL and LKA: two direction-named workbooks each; whether they contain combined Value/Quantity tabs is not yet verified.
- KAZ: inspected folder has export Value/Quantity and two import Quantity candidates, but no import Value file; import gate blocked pending exact-file reconciliation.
- MYS: exact `/MALAYSIA` folder path returned no items; alternate aliases/locations have not been exhausted. Do not infer country data absence.
- Australia and Iraq Library folders were also seen in the bounded search but are outside the immutable 63-country cohort and are excluded from the cohort matrix. They remain separate watchlist candidates only.

## 3. FY2025-26 bilateral product-value leaders — descriptive raw-workbook screen
All values below are annual USD value-file sums from the named Library workbooks, or previously recorded C360-C363 values. They are product exposure leads, not audited official totals: TIA filter receipts, source extraction timestamps and mapping-vintage receipts were not captured for the new batch. HS codes/descriptions are retained as supplied; no padding, fuzzy mapping, unit conversion or cross-unit quantity aggregation.

| Cohort country | India imports from country — leading products | India exports to country — leading products | Current pair gate |
|---|---|---|---|
| China (CHN) | Rotating electric plant parts HS85030090 $1,042.5m; PVC resin HS39041020 $735.4m; other electric power machinery parts HS85049090 $648.9m | Agglomerated iron ore pellets HS26011210 $352.1m; iron ore below 55% Fe HS26011141 $305.7m; black tiger shrimp HS3061740 $213.8m | Import 296 quantity-only codes; export 184 quantity-only codes; import country labels include CHINA and CHINA P RP; not accepted |
| Indonesia (IDN) | Steam coal HS27011920 $5,839.7m; semi-finished stainless steel HS72189100 $1,174.8m; copper ores HS26030000 $434.2m | Spark-ignition engines HS84073410 $87.7m; ferro-chromium HS72024100 $27.1m; tankers HS89012000 $21.7m | Import 121 and export 166 quantity-only codes; export country labels INDONESIA / INDONES; not accepted |
| Brazil (BRA) | Crude petroleum HS27090010 $2,276.3m; cane sugar HS17011490 $1,243.8m; crude soybean oil HS15071000 $1,024.0m | Mancozeb and related fungicide preparations HS29302010 $112.3m; alloy aluminium billets HS76012020 $110.7m; tractors HS87019300 $51.6m | Both direction code sets match; zero duplicates and shared-code description mismatches; strict HS8 partial; provenance not audited |
| Chile (CHL) | Copper ores HS26030000 $2,199.5m; unwrought gold HS71081290 $1,817.5m; iodine HS28012000 $243.6m | Rotating electric plant parts HS85030090 $25.2m; stranded wire/cables HS76149000 $20.4m; animal-feed preparations HS23099090 $17.9m | Both direction code sets match; strict HS8 partial; provenance not audited |
| Thailand (THA) | Platinum jewellery HS71131922 $662.6m; telecom equipment HS85176290 $551.9m; photovoltaic cells HS85414200 $523.7m | Non-alloy aluminium ingots HS76011010 $195.9m; emeralds HS71039130 $86.7m; ferro-silico-manganese HS72023000 $55.1m | 361 import and 322 export quantity-only codes; blank descriptions present; not accepted |
| Vietnam (VNM) | Laptops HS84713010 $440.5m; true-wireless earphones HS85183011 $302.3m; aluminium articles HS76169990 $259.8m | Cashew kernels HS12024210 $136.0m; aluminium wire HS76051100 $75.6m; animal bladders/stomachs HS5040059 $68.8m | 321 import and 326 export quantity-only codes; blank descriptions present; not accepted |
| Bangladesh (BGD) | Cotton garments HS62034290 $117.6m; areca nuts HS8028090 $101.6m; cotton rags HS63101020 $99.8m | Electrical energy HS27160000 $1,277.3m; raw cotton HS52010015 $381.6m; motorcycle parts HS87141090 $267.1m | Code sets match both directions; 12 import and 23 export source codes are not strict 8-digit; provenance not audited |
| Philippines (PHL) | Unwrought gold HS71081290 $218.2m; copper ores HS26030000 $110.0m; copper anodes/unrefined copper HS74020090 $95.4m | Scooters HS87112019 $44.7m; car tyres HS40111090 $19.4m; fungicides HS38089299 $15.5m | Import 3 quantity-only + 1 description mismatch + blank country labels; export 141 quantity-only; not accepted |
| Nigeria (NGA) | Crude petroleum HS27090010 $4,089.1m; LNG HS27111100 $1,190.6m; cashew nuts HS8013100 $261.1m | Three-wheelers HS87032120 $128.9m; antimalarial medicines HS30046000 $32.7m; synthetic-fibre dresses HS62044390 $17.5m | C362 import/export pair alignment PASS; HS8 and provenance partial |
| Peru (PER) | Unwrought gold HS71081290 $7,920.9m; copper ores HS26030000 $720.6m; primary tin HS80011090 $64.8m | Passenger cars HS87032291 $125.4m; motorcycles HS87112029 $69.7m; cotton yarn HS52052310 $66.9m | FY25-26 pair alignment PASS; V3 mapping PARTIAL_PASS. FY26-27 Apr-Sep pair PASS by C353 reuse; mapping/effective vintage remains BLOCKED/UNKNOWN |
| Uruguay (URY) | Crude petroleum HS27090010 $137.1m; saw logs HS44032110 $72.4m; other logs HS44032190 $38.6m | 1000–1500cc cars HS87032291 $41.6m; edible fixed vegetable oils HS15159091 $28.3m; <=1000cc cars HS87032191 $10.6m | C360 import pair PASS; export has 194 quantity-only codes and is FAIL / NOT_ACCEPTED |
| Serbia (SRB) | Rotating electric plant parts HS85030090 $28.7m; grafted trees HS6022090 $2.4m; shotgun cartridges HS93062100 $2.2m | Compressor parts HS84149090 $12.9m; turbojet parts HS84119100 $9.2m; HS93069000 line $9.1m | C361 import pair PASS; export has 7 quantity-only codes; PARTIAL / NOT_ACCEPTED |

## 4. Cross-country product clusters — what appears strategically relevant
- **Copper / critical minerals:** HS26030000 appears among leading imports from Chile ($2,199.5m), Indonesia ($434.2m), Brazil ($278.9m) and Philippines ($110.0m), while Peru also has a large copper-ore line ($720.6m). This supports a high-priority copper supply-chain channel for Indian copper smelting/refining, cables, electrical equipment and industrial users. It does not prove a specific listed company's country-wise purchase share.
- **Energy / feedstock:** Indonesia steam coal ($5,839.7m), Nigeria crude + LNG, Brazil crude petroleum, and Peru's high-value gold/copper profile imply distinct energy/commodity channels. Keep crude, coal, LNG and petroleum products separate; do not net or convert into a single energy quantity.
- **Gold / precious metals:** Peru, Chile and Philippines show high-value unwrought gold lines; these are relevant to bullion refining, jewellery, financing and inventory-cost channels, but no country-specific listed-company procurement is established in this batch.
- **Electronics / telecom / renewables:** China machinery/electrical components, Thailand telecom/PV cells, Vietnam laptops/earphones and Philippines integrated circuits support electronics/EMS, telecom and renewable-energy supply-chain research.
- **Fertilizer / agrochemicals / textiles:** Urea is a notable import line from Nigeria (C362), Indonesia and Vietnam; Bangladesh is a major export destination for Indian cotton/textiles, power and motorcycle components.
- **Auto / engineering / pharma:** India export lines include three-wheelers and medicines to Nigeria, cars/motorcycles/textiles to Peru and Uruguay, and machinery/industrial components to China, Brazil, Chile and Serbia.

These are product-to-sector hypotheses, not named-issuer attribution. The only currently verified country-origin issuer evidence in this batch is Hindalco's disclosed Peru copper sourcing; Peru-specific volume/value/share and earnings materiality remain UNKNOWN. No other issuer is promoted from commodity similarity alone.

## 5. Indian listed-company attribution and market confirmation gates
- Company attribution requires an official annual report, exchange filing, supplier/counterparty disclosure, shipment/contract/order evidence, subsidiary revenue disclosure or other source that directly links the issuer to the country/product and establishes materiality.
- Sector channels to test: copper/metals/cables; upstream oil & gas/refining/OMCs; power/fertilizer; electronics/EMS/telecom; auto/auto-components; pharma/agrochemicals; textiles; capital goods/industrial machinery; gold/jewellery.
- Synchronized market confirmation is a separate gate: issuer/sector price-volume and relative strength; relevant commodity; USD/INR; freight/logistics where relevant; India VIX; final FPI/DII flows; exact publication and observation timestamps; and matured H+1/H+3/H+5 outcomes.
- In the current batch, issuer-specific shipment/counterparty/materiality is NOT_ESTABLISHED except Peru/Hindalco country-origin only; synchronized market panel is NOT_CAPTURED; 1–5 session market edge remains UNKNOWN / NOT_RANKED.

## 6. Fixed-63 inventory acceptance matrix
- Full 63-country manifest is now initialized at `docs/evidence/trade_overlay/2026Q2_fixed63_hs8_trade_inventory_20261203.csv` using the immutable cohort source rows. Eighteen member locations were checked; twelve countries have four separately named source-file candidates; the remaining 45 rows are conservatively `NOT_INVENTORIED`, not presumed absent.
- Country pair statuses, non-8-digit counts, country-label issues, and unresolved combined-workbook/duplicate-file structures are recorded in the manifest. No country FULL_PASS is granted by this Part-3 initial batch.
- The 40/25/20/10/5 research-priority score is NOT_COMPUTED; a normalized comparison is not authorized until the 63-country inputs are comparable and issuer evidence is present.

## 7. Next unfinished actions — only new work
1. Complete canonical file/hash/receipt manifest for remaining fixed-cohort members; do not rescan the twelve already-audited pair PASSes unless new raw bytes or receipts arrive.
2. Resolve the new code-set exceptions first: CHN (296 import / 184 export quantity-only), IDN (121/166), THA (361/322), VNM (321/326), PHL (3 import / 141 export plus one description mismatch), and preserve all unmatched rows.
3. Inspect combined/ambiguous Library structures for SAU, ZAF, NPL and LKA; reconcile KAZ duplicate import-quantity candidates and obtain its missing import Value file; search alternate MYS Library aliases before declaring no file.
4. Reconcile source receipts and mapping vintage for new country files; no official source provenance is assumed from workbook filenames.
5. Continue issuer attribution by official filings only. Start with Peru/Hindalco copper materiality; do not infer Adani/Kutch Peru sourcing from plans or Chile sourcing.
6. Only after the trade/issuer gates, build synchronized market panel and test event/matured outcome association. No 1–5 session signal before that gate.
7. Continue one country at a time in the existing research-priority order; do not change fixed 63 cohort membership.

## 8. Acceptance and controls
- Initial evidence batch: 12 country product profiles compiled; full 63-country matrix remains PARTIAL / NOT_CERTIFIED.
- Pair structure: Brazil, Chile and Bangladesh code-set alignment preliminarily matches; C362 Nigeria and C361/C360/C363 Peru/Serbia/Uruguay statuses are reused from prior reports; CHN/IDN/THA/VNM/PHL have unresolved code-set/description/country-label exceptions.
- Source provenance and vintage for the new Library batch: NOT_AUDITED / NOT_ACCEPTED. No TIA extraction receipts, download timestamps or approved mapping-vintage proof inferred.
- ₹0; official/free sources only; no paid API, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion, cross-unit quantity aggregation, fabricated timestamps, look-ahead or forced ranking.
- Fixed 63 cohort, national BOP state, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch or production integration. UNKNOWN is neither PASS nor FAIL.


## Correction addendum — source-code fidelity (2026-12-03)
A final source-code fidelity check corrected five display strings in the product table that had been padded with a leading zero. The report now preserves the original Library/source codes exactly: China shrimp `3061740`, Nigeria cashew `8013100`, Bangladesh areca nuts `8028090`, Serbia grafted trees `6022090`, and Vietnam animal bladders/stomachs `5040059`. These are 7-digit source codes, not strict HS8 codes; no normalization or padding is applied. All values, pair QA statuses and conclusions are unchanged. This correction supersedes the padded strings in the initial report commit.
