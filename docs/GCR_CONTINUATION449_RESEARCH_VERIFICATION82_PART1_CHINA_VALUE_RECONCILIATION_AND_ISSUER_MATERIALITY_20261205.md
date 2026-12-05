# Research Verification 82 — Part 1 / GCR Continuation 449
Date: 2026-12-05 (Asia/Kolkata)
Country: China (CHN) | Fixed cohort: 63 | FY2025-26 | Research-only | Spend: ₹0
Status: CURRENT LIBRARY VALUE/QUANTITY PAIRS PASS; STRICT-HS8 PARTIAL; ISSUER PRODUCT CHANNELS VERIFIED AT DIFFERENT EVIDENCE LEVELS; EXACT HS8 COMPANY ALLOCATION UNKNOWN

## 1. Mandatory preflight and duplicate prevention
- Re-read Library Master Research Archive 1–81, pre-82 continuity recovery audit, current GitHub Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, India Trade Exposure / Equity-Market Country Priority Overlay, fixed-63 inventory and prior C372/C373/C264/C447/C448 records.
- China is Tier-0 in the user-directed India trade exposure overlay and the highest-priority fixed-cohort country with a material unfinished product/issuer bridge.
- Existing C373 report recorded China Value/Quantity counts of 701/997 Import and 813/997 Export with quantity-only exceptions. Do not erase that historical record.
- Current Library folders /Trade_Data/CHINA/IMPORT_HS8 and /Trade_Data/CHINA/EXPORT_HS8 were inspected directly. All four exact named files were materialized and current raw bytes re-read. The current snapshot row counts and exact key sets materially differ from C373; the reason for the discrepancy (historical extraction version, replacement, or prior audit count error) is NOT_ESTABLISHED. C449 reports the current bytes only and preserves C373 history.
- No China BOP/IMF/SAFE route, prior C264 work, or any accepted unrelated country task was repeated. Fixed 63-country cohort and denominator unchanged.

## 2. Current Library raw-file integrity and exact pairing
| Direction / layer | File | Rows | Size (bytes) | SHA-256 |
|---|---|---:|---:|---|
| Import Value | CHINA_IMPORT_HS8_VALUE_INR_USD_FY2025-26.xlsx | 7,912 | 1,514,820 | 9173ef2cd49045b13d93ac1ac8325e383db380217ce2894f350793fae0dceb42 |
| Import Quantity | CHINA_IMPORT_HS8_QUANTITY_FY2025-26.xlsx | 7,912 | 851,570 | 59156081314282333189736a4e8db3d8b410e0ac0e5c0b8bba0a8d32d3cab344 |
| Export Value | CHINA_EXPORT_HS8_VALUE_INR_USD_FY2025-26.xlsx | 5,104 | 816,541 | 5417ba85ad51fe46e43bf396cecbe2b73a4442e223402209a4ba12711416fed9 |
| Export Quantity | CHINA_EXPORT_HS8_QUANTITY_FY2025-26.xlsx | 5,104 | 486,362 | c53ccbb6f54bbf8518f2e0dd62fc85a5fdc2a22b72743b036d780ffd36ddeffa |

### Current exact-pair result
- Import Value/Quantity exact HS-string join: 7,912/7,912; zero unmatched either direction; zero duplicate HS codes; zero shared-code description mismatches; zero country-label mismatches. All current rows carry country label CHINA P RP.
- Export Value/Quantity exact HS-string join: 5,104/5,104; zero unmatched either direction; zero duplicate HS codes; zero shared-code description mismatches; zero country-label mismatches. All current rows carry country label CHINA P RP.
- This current snapshot supersedes the C373 row-count/pair status for the current four Library files only. C373 remains a historical audit record; the discrepancy cause is unresolved and no claim is made that its raw files were identical to the present bytes.

### Strict HS8 and exceptions
| Direction | Strict numeric HS8 | Non-8-digit source strings | Blank description | Blank quantity unit |
|---|---:|---:|---:|---:|
| Import | 7,809/7,912 | 103 | 7 in both paired files | 3 |
| Export | 4,947/5,104 | 157 | 0 | 2 |

- Source code strings are retained literally; no leading-zero padding, truncation, fuzzy matching, parent substitution or description-based correction.
- Quantity units are heterogeneous. Import units include CBM, CRT, CTM, KG, KGS, LTR, MTR, MTS, NOS, PRS, SQM, THD, TON and lowercase kg; export units include the same except THD. No cross-unit total or conversion is calculated.
- Pair PASS does not mean strict-HS8 FULL_PASS, source-vintage PASS, or issuer shipment attribution.

## 3. FY2025-26 bilateral value baseline from current Library Value workbooks
- India imports from China: USD131,620,285,524 (USD131.620bn).
- India exports to China: USD19,471,079,976 (USD19.471bn).
- Combined bilateral trade: USD151,091,365,500 (USD151.091bn); India merchandise trade deficit in this workbook snapshot: USD112.149bn.
- Department of Commerce TIA partner snapshot displays approximately USD131.63bn imports and USD19.47bn exports (combined USD151.10bn). This is a rounded aggregate cross-check only, not proof of every HS8 line, source query receipt or vintage. TIA portal notes that current dashboard data uses latest DGCIS 2026-27 mapping and that its visualizations are derived data; the FY2025-26 mapping/vintage for these Library files remains unverified.

## 4. China import product leaders — value-file ranking
| Rank | HS code (literal) | Product description | USD value | Share of China import workbook |
|---:|---|---|---:|---:|
| 1 | 85177990 | Other telecom/equipment parts (source description: OTHER) | 10,341,788,414 | 7.86% |
| 2 | 84713010 | Personal computers / laptops | 4,574,967,014 | 3.48% |
| 3 | 85423100 | Monolithic integrated circuits — digital | 4,022,064,354 | 3.06% |
| 4 | 85076000 | Lithium-ion accumulators | 3,927,696,229 | 2.98% |
| 5 | 85423200 | Memories | 2,303,088,138 | 1.75% |
| 6 | 85423900 | Other integrated circuits | 2,257,704,491 | 1.72% |
| 7 | 85414200 | Photovoltaic cells, not assembled into modules/panels | 1,862,800,352 | 1.42% |
| 8 | 85241220 | OLED display panels for specified telecom devices | 1,153,845,097 | 0.88% |
| 9 | 85030090 | Parts of other rotating electric plants | 1,042,521,486 | 0.79% |
| 10 | 85299090 | Other parts for other uses | 1,013,258,589 | 0.77% |

Other commercially material lines include HS39041020 suspension-grade PVC resin USD735.361m and HS85044090 other static converters USD843.619m. The earlier C372 China product shortlist was not an exhaustive full-workbook ranking; this current raw-file ranking is the value-based top-product screen.

## 5. China export product leaders — value-file ranking
| Rank | HS code (literal) | Product description | USD value | Share of China export workbook |
|---:|---|---|---:|---:|
| 1 | 27101221 | Light naphtha | 1,872,996,512 | 9.62% |
| 2 | 85177910 | Populated/loaded/stuffed printed circuit boards | 1,506,697,016 | 7.74% |
| 3 | 26011142 | Iron ore, Fe 55% or more but below 58% | 910,993,796 | 4.68% |
| 4 | 85177990 | Other telecom/equipment parts | 820,771,642 | 4.22% |
| 5 | 3061720 | Vannamei shrimp — source string is 7 digits; not padded | 712,235,533 | 3.66% |
| 6 | 27101229 | Full-range naphtha | 551,960,664 | 2.83% |
| 7 | 15153090 | Castor oil and fractions, other than edible grade | 516,146,637 | 2.65% |
| 8 | 67030010 | Human hair, dressed or otherwise worked | 493,773,136 | 2.54% |
| 9 | 76011010 | Aluminium ingots, not alloyed | 378,826,256 | 1.95% |
| 10 | 9042110 | Capsicum of genus Capsicum — source string is 7 digits; not padded | 360,807,853 | 1.85% |

Further iron-ore exports: HS26011210 agglomerated iron-ore pellets USD352.079m and HS26011141 below 55% Fe USD305.695m. Do not assign these lines to a listed miner without shipment/exporter evidence.

## 6. Listed Indian issuer / product-country evidence bridge
Evidence levels are kept distinct: direct issuer-country import disclosure, issuer product-market presence, sector-level source concentration, and exact customs HS8 attribution are not interchangeable.

### A. Waaree Energies Limited (NSE: WAAREEENER) — solar PV cells/components
- Waaree's official NSE-filed IPO risk disclosure says a significant part of materials used in module production, particularly solar cells, is imported from China and other Southeast Asian jurisdictions.
- The disclosed China-origin cost of imported materials was ₹42,225.22 million in FY2024, equal to 54.08% of total imported-material cost; the corresponding shares were 80.23% in FY2022 and 34.46% in FY2023.
- FY2024-25 annual report identifies heavy reliance on Chinese imports for PV modules/components as a threat, while also reporting commencement of a 5.4 GWp solar-cell manufacturing facility. This creates both supply-chain sensitivity and a possible localisation/import-substitution channel; current China-specific sourcing share after capacity expansion is not disclosed.
- China Library line HS85414200 (PV cells) is USD1.863bn, but no company-specific customs shipment value is assigned to Waaree. Status: COUNTRY/PRODUCT CHANNEL VERIFIED; COMPANY-SPECIFIC HS8 ALLOCATION UNKNOWN.

### B. Mangal Electrical Industries Limited (NSE: MEIL) — transformer/CRGO raw materials
- Its official 2025 Red Herring Prospectus states that primary raw materials include aluminium, copper, MS steel, insulation, CRGO, oil and amorphous materials, imported from countries including China.
- China imports were ₹6,223.76 lakh in FY2025 (57.04% of company imports), ₹6,673.21 lakh in FY2024 (50.31%), and ₹3,295.07 lakh in FY2023 (43.71%).
- The prospectus also records that non-renewal of a Chinese supplier's BIS certificate led to a CRGO supply shortage and price escalation, with inventory days reaching 102 in FY2025.
- NSE records MEIL as listed from 28-Aug-2025. This is a strong direct company-country supply-chain and cost-risk link. However, the company's China purchases are not mapped to the national China HS85030090 or any other single Library HS8 line. Status: DIRECT CHINA RAW-MATERIAL EXPOSURE VERIFIED; EXACT HS8 CUSTOMS ALLOCATION UNKNOWN.

### C. Apex Frozen Foods Limited (NSE: APEX) — Vannamei shrimp
- FY2025-26 annual report identifies China among the company's key international markets and describes its integrated Vannamei shrimp export business. FY2026 shrimp export sales were ₹86,933.03 lakh in total, not split by destination.
- The same annual report reports China as the second-largest destination for India's shrimp exports in FY2025-26: 169,505 MT, around 21% of India's total shrimp exports. This is an industry total, not Apex's own China volume.
- China Library export line HS3061720 is USD712.236m, but it is a 7-digit source string and remains unpadded. Company-country product channel is verified; Apex-specific China revenue/volume and HS8 allocation remain UNKNOWN.

### D. Lithium-ion batteries and electronics — sector evidence only
- China imports under HS85076000 total USD3.928bn in the current workbook. An official NSE-filed industry prospectus reports China supplied 75% of India's lithium-ion battery imports in FY2024; it identifies Exide and Amara Raja as major storage-battery industry participants and describes the sector's cell-import/battery-pack assembly model.
- Exide's November-2026 filing states its subsidiary commissioned a 6 GWh lithium-ion cell facility on 23-Sep-2026. This is an import-substitution capability, not proof of Exide's own China import share or China-origin customs allocation.
- Digital ICs, memories, laptops, PCBs and telecom parts are large China trade lines. No issuer-specific China sourcing/exporter allocation for Dixon, Kaynes or other listed electronics manufacturers was established in this bounded check. Do not infer direct exposure from sector membership alone.

## 7. GCR commercial interpretation — no stock signal
1. Electronics/semiconductors/telecom components: largest broad import cluster by value; high supply-chain criticality, but exact listed-issuer sourcing is mostly UNKNOWN.
2. Lithium-ion cells: material China dependence at national level; cell manufacturing/localisation by Indian players is a structural opportunity, not an issuer-level trade allocation.
3. Solar PV cells: direct Waaree China sourcing disclosure plus large China PV-cell import line; strongest verified solar issuer/product-country channel, but company-specific HS8 amount UNKNOWN.
4. Transformer/CRGO materials: Mangal Electrical has direct China raw-material import and disruption disclosure; strong operating transmission, but no exact customs HS8 match.
5. Shrimp: China is a major Indian export market and Apex identifies China among its key markets; company-specific China sales remain undisclosed.
6. Iron ore and naphtha exports: material national flows; no listed issuer-to-shipment allocation established.

- Country trade materiality is Tier-0/high priority. The 40/25/20/10/5 research-only score is NOT_COMPUTED because the full fixed-63 evidence matrix is not yet comparable and issuer materiality is incomplete.
- No country normalized rank, GCR composite, market event panel or H+1/H+3/H+5 predictive edge is produced.
- No stock signal or buy/sell recommendation is produced.

## 8. Current China acceptance matrix
| Gate | Result |
|---|---|
| Current four Library files located | PASS |
| Current Import exact pair | PASS 7,912/7,912 |
| Current Export exact pair | PASS 5,104/5,104 |
| Strict numeric HS8 coverage | PARTIAL: 7,809/7,912 Import; 4,947/5,104 Export |
| Current raw SHA-256 recorded | PASS |
| FY2025-26 aggregate TIA cross-check | PASS at rounded aggregate level only |
| Exact DGCIS query/filter receipt | UNKNOWN |
| Authenticated extraction timestamp/timezone | UNKNOWN |
| Effective FY2025-26 mapping vintage | UNKNOWN |
| Listed issuer-country channels | VERIFIED for Waaree, Mangal Electrical and Apex at the stated evidence levels |
| Exact issuer-to-HS8 shipment/value allocation | UNKNOWN |
| China FULL_PASS / normalized GCR score | NOT_AUTHORIZED |
| Synchronized market panel / stock signal | NOT_PRODUCED |

## 9. Next priority
- Preserve current China pair PASS and exception register; do not repeat unchanged pair QA unless a new raw file/version or official source receipt arrives.
- Reopen only for the unresolved provenance/vintage gate or new company shipment/counterparty evidence.
- Next fixed-63 Tier-0 country candidate: Saudi Arabia (SAU), because the current inventory records a path-checked combined-workbook structure requiring tab/key review and the India trade overlay places Saudi Arabia in Tier-0. Inspect its existing Library files and old reports before selecting any work; do not repeat accepted BOP/FX tasks.
- Keep United States, UAE, Russia and Iraq outside the fixed-63 denominator if they are not cohort members; track separately under the India Trade & Equity Transmission watchlist.

## 10. Sources
- India Department of Commerce TIA portal and data notes: https://trade-analytics.commerce.gov.in/public/de
- TIA data disclaimer: https://trade-analytics.commerce.gov.in/public/de/quickfiles/Data_Disclaimer_Public_Page.pdf
- Mangal Electrical Industries RHP, 13-Aug-2025: https://www.bseindia.com/corporates/download/333180/IPO%20Open/RedHerringProspectus_20250819161506.pdf
- NSE Mangal Electrical listing/profile: https://www.nseindia.in/get-quote/equity/MEIL/Mangal-Electrical-Industries-Limited
- Waaree Energies NSE-filed IPO risk disclosure: https://nsearchives.nseindia.com/corporate/ADV_INE377N01017_25OCT2024.pdf
- Waaree Energies FY2024-25 Annual Report: https://nsearchives.nseindia.com/annual_reports/AR_28233_WAAREEENER_2024_2025_A_9050351_02092025215954.pdf
- Apex Frozen Foods FY2025-26 Annual Report: https://nsearchives.nseindia.com/annual_reports/AR_30680_APEX_2025_2026_A_8030531_26082026185302.pdf
- ATC Energies industry prospectus — lithium-ion import source shares and Indian battery industry: https://nsearchives.nseindia.com/emerge/corporates/content/ATCEnergiesSystemLimited_PROSP.pdf
- Exide Industries 04-Nov-2026 filing on 6 GWh cell facility commissioning: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_209365_04112026160546_iXBRL_WEB.html
- Adani Enterprises FY2025-26 annual report — PVC import substitution context: https://nsearchives.nseindia.com/annual_reports/AR_29299_ADANIENT_2025_2026_A_17942605_29052026223750.pdf
- Historical China exception audit: C373; current raw snapshot result supersedes its pair counts only for the current four Library files.

## 11. Protected invariants
₹0; free official/public sources only; no paid APIs, external contact, confidential customs data, CAPTCHA/login bypass, fabricated values, timestamps, HS mappings, or issuer allocation. Fixed 63-country cohort unchanged. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.
