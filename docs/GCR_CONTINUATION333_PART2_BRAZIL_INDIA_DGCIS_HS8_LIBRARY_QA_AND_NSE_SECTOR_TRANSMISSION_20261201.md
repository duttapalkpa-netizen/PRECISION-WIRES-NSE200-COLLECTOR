# GCR Continuation 333 Part-2 — Brazil–India FY2025-26 Library HS8 payload QA and NSE sector-transmission extension
Date: 2026-12-01 (Asia/Kolkata)
Country: BRA — Brazil
Scope: Reopen the completed C333 trade-to-equity overlay only because new country-specific FY2025-26 item-level HS8 Value/Quantity files are now present in Library. This is not a Brazil Q2-2026 national BOP task.

## 1. Mandatory preflight and duplicate prevention
- Re-fetched the current GitHub Master Continuity Ledger, GCR Master Priority Queue and Historical Task Registry; re-read C333 Brazil report, C334 Philippines report, India Market Transmission Country Priority Layer, fixed 63-country Q2-2026 cohort and current country matrix.
- Reused existing C333 official CY2025 bilateral baseline and CY2024 ComexStat top-10 table as period-specific context only. Did not repeat Brazil BOP, BCB PA/Dataflow identity, IMF, cohort or Brazil Reconstruction work.
- Brazil (BRA) is present in the immutable 63-country Q2-2026 cohort. The national BOP matrix remains BLOCKED because the BCB PA/Dataflow identity/history issue is an external-owner dependency. This task does not reopen that route.
- C333's registry reopen condition explicitly permits reopening on new official item-level data. Four new Library HS8 files provide the new FY2025-26 item-level payload. This report is a bounded C333 extension, not a duplicate country overlay.

## 2. Library evidence inspected
Four files in the country-specific Library folders:
- `/Brazil/IMPORT_HS8/Brazil_IMPORT_HS8_VALUE_2025-26.xlsx`
- `/Brazil/IMPORT_HS8/Brazil_IMPORT_HS8_QUANTITY_2025-26.xlsx`
- `/Brazil/EXPORT_HS8/Brazil_EXPORT_HS8_VALUE_2025-26.xlsx`
- `/Brazil/EXPORT_HS8/Brazil_EXPORT_HS8_QUANTITY_2025-26.xlsx`

Raw-byte SHA-256 / byte count:
| File | Rows | Bytes | SHA-256 |
|---|---:|---:|---|
| Brazil_IMPORT_HS8_QUANTITY_2025-26.xlsx | 1,630 | 86,471 | c92a0ebc2ab467961cc6fbe41e39d70664ad5052e5bb4a59ab03f9cb937e31d3 |
| Brazil_EXPORT_HS8_QUANTITY_2025-26.xlsx | 3,750 | 190,220 | 97ff62f9238e7c85d847291ae03c5eff823c7e19b3769810d465bc15a71c46ba |
| Brazil_IMPORT_HS8_VALUE_2025-26.xlsx | 1,630 | 94,996 | e7a8b48e2e49256533933fd704485314997205b5ae0e0769a464e62aa6593511 |
| Brazil_EXPORT_HS8_VALUE_2025-26.xlsx | 3,750 | 210,101 | d8661b40b2f4c3b97cd663b3aa2ea6830d27e886c90deea080b899d0031395d6 |

### Structural QA
- All four sheets identify `Country Name=BRAZIL`; all HS codes normalize to exactly eight characters.
- Import Value and Quantity each contain 1,630 rows; exact HS8 + description sequence alignment PASS.
- Export Value and Quantity each contain 3,750 rows; exact HS8 + description sequence alignment PASS.
- No duplicate HS8 keys in any file; no missing HS8/description/country/value/quantity fields.
- One export quantity row has a blank Unit Name. All quantity units are mixed (KGS, NOS, MTR, SQM, CTM, PRS, etc.); do not sum quantities across units. Preserve unit at HS8 grain.
- The workbooks do not themselves expose a source URL, exact extraction timestamp, TIA filter receipt, source publication vintage or mapping-workbook hash. The data are retained as Library evidence; raw payload structure and pair alignment are PASS, but extraction provenance/vintage is PARTIAL. Do not overstate the raw-file publisher based on file naming alone.

## 3. FY2025-26 India–Brazil trade totals from Library value sheets
Value totals (sum of HS8 detail rows; USD and INR columns retained as published):
| Direction | USD | INR |
|---|---:|---:|
| India imports from Brazil (IMPORT) | 8,050,427,665 | 715,553,886,366 |
| India exports to Brazil (EXPORT) | 7,022,096,144 | 619,758,779,146 |
| Two-way total | 15,072,523,809 | 1,335,312,665,512 |
- Derived Library trade balance for India: exports less imports = -USD1,028,331,521 (deficit).
- The official PIB Commerce & Industry release dated 31-Aug-2026 reports FY2025-26 India–Brazil bilateral trade of USD15.07bn. Library detail sum = USD15.072524bn, a USD2.524m (0.0167%) difference from the rounded official headline; consistent at two-decimal-billion presentation.
- The official PIB source confirms the aggregate total, not this Library export/import split. The split above is therefore attributed to the inspected Library value files, not to PIB.
- Do not compare this FY2025-26 split directly with C333's CY2025 Embassy totals (USD15.21bn; exports USD8.35bn; imports USD6.85–6.86bn) or the calendar-H1 2026 USD8.774bn snapshot. Period bases differ.

Official aggregate reference:
https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2304804&lang=1&reg=3

## 4. HS8 commodity concentration — India imports from Brazil
Top 10 HS8 items by Library USD value total USD6.493bn, 80.645% of the import value file:
| HS8 | Commodity | USD | Share of imports |
|---|---|---:|---:|
| 27090010 | Crude petroleum oils | 2,276,274,864 | 28.275% |
| 17011490 | Other cane sugar | 1,243,775,158 | 15.450% |
| 15071000 | Crude soybean oil | 1,024,016,936 | 12.720% |
| 26011139 | Iron ore, 65% Fe and above | 545,538,629 | 6.777% |
| 52010024 | Cotton, staple length 30mm and above | 393,851,473 | 4.892% |
| 26030000 | Copper ores and concentrates | 278,948,045 | 3.465% |
| 71081290 | Unwrought gold, other forms | 219,502,714 | 2.727% |
| 07133110 | Mung beans | 211,561,971 | 2.628% |
| 72044900 | Other iron/steel waste and scrap | 172,703,558 | 2.145% |
| 12074090 | Other sesame seeds | 126,067,210 | 1.566% |

Other observed import exposures include wood pulp, additional iron ore grades, chrysotile, teak, petroleum coke, copper scrap and ferro-niobium. Do not aggregate these into one quantity total.

## 5. HS8 commodity map — India exports to Brazil
Top 10 HS8 items by Library USD value total USD2.108bn, 30.031% of the export value file:
| HS8 | Commodity | USD | Share of exports |
|---|---|---:|---:|
| 38089199 | Other insecticides | 462,720,601 | 6.589% |
| 27101944 | Automotive diesel fuel | 423,168,103 | 6.026% |
| 30049099 | Other retail medicines | 200,114,826 | 2.850% |
| 38089299 | Other fungicides | 198,723,351 | 2.830% |
| 27101939 | Aviation turbine fuel | 174,884,353 | 2.490% |
| 87089900 | Motor-vehicle parts/accessories | 171,850,772 | 2.447% |
| 87141090 | Motorcycle parts/accessories | 163,380,111 | 2.327% |
| 29302010 | Dithiocarbamate agrochemical products | 112,308,819 | 1.599% |
| 76012020 | Alloyed aluminium billets | 110,669,419 | 1.576% |
| 38089141 | Insecticide goods under supplementary note | 90,999,500 | 1.296% |

Other export exposures include additional pharma formulations, agrochemicals, vehicle/motorcycle components, tyres, engineering goods, aluminium and fertilizer products.

## 6. Conditional India-listed sector transmission map
| Brazil → India imports | Potential Indian sector transmission | India → Brazil exports | Potential Indian sector transmission |
|---|---|---|---|
| Crude oil, base oil, petroleum coke | Refining, OMCs, petrochemicals, fuel logistics; feedstock/margin sensitivity | Diesel, ATF, other petroleum products | Refiners/OMCs; export realization and refinery-margin channel |
| Cane sugar, soybean oil, sesame, mung beans | Sugar, edible-oil processors, food/FMCG, agri-processing | Insecticides, fungicides and other agrochemicals | Crop protection and specialty chemicals |
| Iron ore, copper ore/scrap, ferro-niobium | Steel, copper, non-ferrous metals, cables/electrical equipment | Aluminium billets, steel/engineering products | Aluminium, metals, capital goods and industrial engineering |
| Cotton, wood pulp, teak | Textiles, paper/packaging, wood products | Textiles, yarn and made-ups | Textile exporters and machinery suppliers |
| Gold | Bullion, jewellery, precious-metals trading | Medicines and pharma products | Pharma formulations, APIs and healthcare exports |
| — | — | Vehicle and motorcycle parts | Auto OEMs, auto components and two-wheelers |

Official Embassy of India, Brasília identifies Indian corporate presence/investment in Brazil across oil & gas (BPRL/OVL), automotive (Bajaj, Tata Motors, Mahindra Tractors, Royal Enfield, Hero Motors, TVS), IT services, pharmaceuticals (Glenmark, Zydus, Sun Pharma, Dr Reddy's) and aluminium (Novelis/Aditya Birla Group).
Source: https://eoibrasilia.gov.in/india-brazil-relations.php

This is presence evidence only. It does not prove Brazil-specific listed-issuer revenue, sourcing, earnings sensitivity or a short-term catalyst. No named company is promoted to a stock candidate without issuer filings and synchronized NSE evidence.

## 7. GCR priority-policy application — research-only 40/25/20/10/5
| Component | Brazil evidence | State |
|---|---|---|
| 40% bilateral trade scale | Library FY2025-26 USD15.073bn; official PIB headline USD15.07bn | Strong scale evidence; not normalized against all candidate countries here |
| 25% strategic commodity/input criticality | Import top-10 concentration 80.645%; crude, sugar, soybean oil, iron ore, cotton, copper ore and gold | Material multi-sector commodity channels documented |
| 20% listed-sector transmission | Multiple NSE-relevant sectors and Embassy-named Indian corporate presence | Issuer-level revenue/materiality NOT_VALIDATED |
| 10% shock/policy/logistics relevance | PIB/MDIC report active India–Brazil TMM, MERCOSUR PTA expansion discussions, critical minerals/market-access cooperation | Discussion and policy channel documented; no implemented tariff/contract catalyst established by this task |
| 5% timeliness/source quality/vintage | Four raw Library payloads hashed and paired; official PIB aggregate corroboration | Structural QA PASS; source URL/filter/extraction timestamp/mapping vintage incomplete |

No composite numeric score is calculated: cohort-wide comparable normalization and issuer-level materiality/catalyst evidence are unavailable. This is not a production weight change or country-impact ranking.

## 8. India market confirmation and 1–5 session gate
- No synchronized NSE stock/sector price-volume, sector-relative strength, India VIX, USD/INR, commodity futures or timestamped FPI/DII confirmation was captured in this Library HS8 audit.
- No Brazil-specific listed-issuer filing, dated implemented catalyst or current order/revenue proof was established.
- No stock pick, BUY/SELL instruction or +2% to +20% prediction is authorized. Brazil-linked 1–5 session predictive edge remains UNKNOWN.
- Historical trade impact/event-study work requires timestamp alignment, domestic confounder controls and matured observations; H+3 behavioural State calibration remains subject to at least 50 matured observations per State.

## 9. Acceptance
| Gate | Status |
|---|---|
| BRA in fixed 63-country Q2-2026 cohort | PASS (existing cohort reused) |
| New Library FY25-26 HS8 Value/Quantity payloads found | PASS |
| Import Value/Quantity pair alignment | PASS |
| Export Value/Quantity pair alignment | PASS |
| HS8 width / duplicate-key structural QA | PASS |
| Library value totals and bilateral sum | PASS (arithmetic) |
| FY25-26 aggregate cross-check to official PIB rounded headline | PASS at USD0.01bn presentation |
| Source URL / extraction timestamp / mapping vintage | PARTIAL / NOT_CAPTURED |
| Commodity-to-sector hypotheses | DOCUMENTED |
| Issuer-specific materiality | NOT_VALIDATED |
| Synchronized NSE/FPI/DII market confirmation | NOT_CAPTURED |
| Brazil 1–5 session predictive edge | UNKNOWN |
| Brazil Q2-2026 national BOP | BLOCKED / NOT PASS — unchanged |
| 63-country aggregate admission | NOT_AUTHORIZED |

## 10. Exact next action
- Preserve the four Library files and their hashes; do not duplicate or re-upload.
- Obtain the original TIA/DGCIS export filter receipt, source URL, extraction timestamp, publication/mapping vintage and any country-specific report manifest. Do not infer missing provenance from filenames.
- For a bounded next issuer pass, test only Brazil-linked issuer exposure from official annual reports/quarterly filings, beginning with the sectors that dominate the HS8 basket. Keep corporate presence separate from revenue materiality.
- If no issuer-specific exposure or synchronized market event is found, close the trade overlay as documented but not signal-qualified and select the next unfinished country using the same 40/25/20/10/5 framework and the actual Library country folders.
- Do not reopen Brazil BOP/BCB PA/Dataflow or repeat closed IMF routes unless new official identity/history evidence arrives.

## 11. Invariants
₹0; official/free sources only; no synthetic data, fabricated timestamps, silent FX conversion, mixed-unit quantity summation, netting, forward-fill or unsupported causal claim. Fixed 63-country cohort unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No production integration, workflow dispatch, factor admission or trading-rule change. UNKNOWN is neither PASS nor FAIL.


## Continuation 333 Part-3 issuer evidence update (2026-12-01)
- New issuer-level follow-up report: `docs/GCR_CONTINUATION333_PART3_BRAZIL_ISSUER_EXPOSURE_AND_DATED_CATALYST_VERIFICATION_20261201.md` (commit `057d6329cdc5c2d3ff43b3b83c4833ddcb5ffa65`).
- Bajaj Auto FY2025-26 MD&A confirms wholly owned Bajaj Do Brasil, nearly 32,000 CY2025 unit sales, Manaus manufacturing, 50,000 annual capacity and >60 dealerships across 24 states; Brazil subsidiary revenue/profit share not separately established. HS8 motorcycle-parts line not attributable to Bajaj without shipment IDs.
- Sun Pharma's 29-Jul-2026 SEBI Regulation 30 disclosure confirms ANVISA semaglutide approval in Brazil and planned launch with Hypera Pharma; Brazil market estimate USD413m is total addressable market, not company revenue. Brazil sales/distribution operations confirmed; actual launch status/revenue not captured.
- Issuer operational exposure confirmed, but materiality, HS8 attribution and current synchronized NSE/FPI/DII response remain open. 1–5 session edge UNKNOWN; no stock signal or BOP gate promotion.
