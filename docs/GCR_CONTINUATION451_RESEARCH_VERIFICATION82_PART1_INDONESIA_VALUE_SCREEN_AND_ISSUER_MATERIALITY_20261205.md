# Research Verification 82 — Part 1 / GCR Continuation 451
Date: 2026-12-05 (Asia/Kolkata)
Country: Indonesia (IDN) | Fixed cohort: 63 | FY2025-26 | Research-only | Spend: ₹0
Status: VALUE-SIDE SCREEN COMPLETE FOR CURRENT LIBRARY FILES; C373 PAIR EXCEPTIONS RETAINED; CURRENT VALUE ROW COUNTS CONFLICT WITH C373; COMPANY PRODUCT-COUNTRY CHANNELS VERIFIED; NO COMPARABLE COUNTRY ACCEPTANCE

## 1. Continuity preflight and duplicate prevention
- Re-read current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 inventory, India Trade Exposure / Equity-Market Country Priority Overlay, Library Archive 1–81, C373 exception audit and C449/C450 reports.
- Indonesia is a Tier-1 member of the fixed 63-country cohort and the next unfinished product/issuer bridge after China and Saudi Arabia.
- Reuse C373's existing Indonesia exception audit. Do not rerun Value/Quantity pairing QA: C373 records Import 876/997 with 121 quantity-only; Export 831/997 with 166 quantity-only and an export country-label variant. Those exception statuses remain open.
- Current Library Value files were read for a provisional product-value screen only. Current value row counts (Import 2,381; Export 4,434) conflict with C373's prior Value row counts (876; 831). Cause is NOT_ESTABLISHED. No pair PASS is inferred and no quantity workbook was re-audited.
- Official source comparison: Department of Commerce Annual Report 2025-26 records Indonesia trade for April-December 2025 (provisional) at exports USD3.32191bn and imports USD15.14576bn. This is a nine-month official comparison only; it does not reconcile the Library full-FY totals or identify the cause of the row-count conflict.

## 2. Current Library Value-file identity and raw integrity
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import Value | INDONESIA_IMPORT_HS8_VALUE.xlsx | 2,381 | 379,022 | d2a193f83635b6635a661b2c0a4febb63f7841690675985e99f063a81c1d9a78 |
| Export Value | INDONESIA_EXPORT_HS8_VALUE.xlsx | 4,434 | 696,617 | 8b6dda8e711dd0df2651dfa5e9951bd0bfb05d08abde78a406a9bc9fdaeb8033 |

- All current Import Value rows carry country label INDONESIA; all Export Value rows carry INDONESIA.
- Current value files have 2,310/2,381 strict numeric HS8 Import codes and 4,339/4,434 strict numeric HS8 Export codes. Non8 source strings: 71 Import and 95 Export.
- These current Value-file counts do not replace C373 pair exceptions. Keep C373 pair status FAIL/PARTIAL until a new raw source version or auditable correction justifies a new pairing run.
- No HS padding, fuzzy mapping, parent substitution, or description-based code correction.

## 3. Provisional FY2025-26 value screen from current Library Value workbooks
- India imports from Indonesia: USD20,291,676,726 (USD20.292bn).
- India exports to Indonesia: USD4,491,358,010 (USD4.491bn).
- Combined current Library value: USD24,783,034,736 (USD24.783bn); workbook trade deficit USD15.800bn.
- The Department of Commerce Annual Report 2025-26 shows April-December 2025 provisional exports USD3.32191bn and imports USD15.14576bn (total USD18.46767bn). The Library values cover the full FY2025-26 label and are larger than the nine-month totals, directionally plausible, but no exact period/vintage/query receipt has been captured. Do not call this a full-year official reconciliation.

## 4. Indonesia import product leaders — provisional value ranking
| Rank | HS code | Product | USD value | Share of current import Value file |
|---:|---|---|---:|---:|
| 1 | 27011920 | Steam coal | 5,839,667,623 | 28.78% |
| 2 | 15111000 | Crude palm oil and fractions | 3,480,942,902 | 17.15% |
| 3 | 72189100 | Semi-finished stainless steel, rectangular cross-section | 1,174,793,307 | 5.79% |
| 4 | 85414200 | Photovoltaic cells, not assembled into modules/panels | 460,066,533 | 2.27% |
| 5 | 26030000 | Copper ores and concentrates | 434,241,492 | 2.14% |
| 6 | 27040090 | Other cokes of coal | 416,465,889 | 2.05% |
| 7 | 18040000 | Cocoa butter, fat and oil | 398,432,672 | 1.96% |
| 8 | 38231900 | Other industrial monocarboxylic fatty acids | 387,920,262 | 1.91% |
| 9 | 28182011 | Calcined alumina, metallurgical grade | 363,357,445 | 1.79% |
| 10 | 27011910 | Coking coal | 322,562,938 | 1.59% |

Other relevant lines: refined palmolein HS15119020 USD293.583m; cocoa powder HS18050000 USD271.917m; fertilizer-grade urea HS31021010 USD251.689m; ferro-nickel HS72026000 USD246.138m; technically specified natural rubber HS40012200 USD239.828m; gold compounds HS28433000 USD234.898m; terephthalic acid HS29173600 USD212.651m.

## 5. Indonesia export product leaders — provisional value ranking
| Rank | HS code (literal) | Product | USD value | Share of current export Value file |
|---:|---|---|---:|---:|
| 1 | 2023000 | Boneless frozen bovine meat — 7-digit source string; not padded | 300,610,921 | 6.69% |
| 2 | 12024210 | Groundnut kernels, HPS | 170,365,622 | 3.79% |
| 3 | 27101944 | Automotive diesel fuel | 87,934,571 | 1.96% |
| 4 | 84073410 | Spark-ignition engines for motor cars | 87,653,871 | 1.95% |
| 5 | 24012010 | Flue-cured Virginia tobacco, partly/wholly stemmed | 84,079,514 | 1.87% |
| 6 | 87041010 | Off-highway dumpers | 76,115,796 | 1.70% |
| 7 | 89059090 | Other vessels under heading 8905 | 64,297,980 | 1.43% |
| 8 | 89040000 | Tugs and pusher craft | 56,873,746 | 1.27% |
| 9 | 87089900 | Other vehicle parts/accessories | 56,694,485 | 1.26% |
| 10 | 87141090 | Motorcycle parts/accessories, excluding saddles | 56,404,547 | 1.26% |

Other lines include other vaccines HS30024129 USD54.259m; recovered sulphur HS25030010 USD52.728m; capsicum source string 9042110 USD49.307m (7 digits, not padded); aviation turbine fuel HS27101939 USD48.055m; full-range naphtha HS27101229 USD47.826m; calcined alumina HS28182011 USD42.983m; passenger cars HS87032291 USD36.051m.

## 6. Listed Indian issuer / product-country evidence bridge
### A. Tata Power (NSE: TATAPOWER) — Indonesian coal
- Tata Power FY2025-26 annual report states that Trombay and Mundra thermal plants import coal from Indonesia under long-term index-linked contracts.
- The FY26 commodity exposure disclosure lists imported coal of 2.24 million MT for Trombay and 3.92 million MT for Mundra; total company coal exposure was approximately ₹4,247.73 crore. The report separately notes 1.23 million MT domestic coal for Jojobera.
- Tata Power's annual report also records a 30% stake in PT Kaltim Prima Coal (KPC), Indonesia, and 26% stakes in PT Baramulti Suksessarana Tbk and PT Antang Gunung Meratus, strengthening its Indonesian upstream coal linkage.
- This is a strong direct listed-company/country/product exposure corresponding to Indonesia steam coal HS27011920 USD5.840bn and coking coal HS27011910 USD322.563m at the national trade-basket level. Exact Tata Power customs HS8 allocation and Indonesia share of the national line are not disclosed.

### B. Adani Enterprises (NSE: ADANIENT) — imported coal supply chain
- Its official NSE-filed prospectus states that the integrated resource management business sources coal from Indonesia, Australia, South Africa and the United States, and sells to downstream power, steel and cement customers.
- FY2024 coal handled was 82.1 MMT across all origins; no Indonesia-only volume or HS8 allocation is given. This is a direct country/product sourcing channel but not a country-specific shipment amount.

### C. AWL Agri Business (NSE: AWL) — crude palm oil
- AWL FY2024-25 annual report identifies Malaysia and Indonesia as sources for crude palm oil and states palm/sunflower oils are almost entirely imported; over 70% of palm oil is sourced through Wilmar International.
- The Indonesia Library line HS15111000 crude palm oil is USD3.481bn. AWL's company-specific Indonesia-origin quantity/value split is not disclosed; do not allocate the national total to AWL.
- Status: COUNTRY/PRODUCT RAW-MATERIAL CHANNEL VERIFIED; EXACT INDONESIA COMPANY SHARE UNKNOWN.

### D. TVS Motor (NSE: TVSMOTOR) — local Indonesian manufacturing and market presence
- TVS Motor's 04-Dec-2026 official media release says it has operated a manufacturing base in Indonesia for over 20 years, built relationships with 60+ local suppliers, achieved over 45% local content and is doubling capacity to 500,000 units.
- The facility serves Indonesian domestic demand and exports to ASEAN, Africa and other markets. This is a direct listed-company Indonesia operating/product-market channel, not proof that India-origin HS84073410 engines or HS87141090 motorcycle parts were exported to Indonesia by TVS.

### E. Indonesia export-side issuer attribution
- India exports to Indonesia include frozen bovine meat, groundnuts, diesel, automotive engines, dumpers, vessels, vehicle parts and motorcycle parts.
- The MEA bilateral brief confirms India exports refined petroleum products, commercial vehicles, telecommunications equipment, agricultural commodities and bovine meat to Indonesia.
- No reviewed official issuer filing in this bounded pass allocates the leading Indonesia export HS8 values to a named Indian listed exporter. Do not infer Hind Agro, TVS, Bajaj, Mahindra, IOC or any other issuer without shipment/company disclosure.

## 7. GCR commercial interpretation — provisional, no stock signal
1. Coal: largest Indonesia import line (28.78%); Tata Power's direct Indonesia import contracts and coal-asset stakes make this a high-confidence issuer transmission channel. Adani Enterprises adds an importer/trader supply-chain channel.
2. Crude palm oil: second-largest import line (17.15%); AWL discloses Indonesia among CPO source countries, but company-specific origin share is unknown.
3. Stainless steel semi-finished products, copper ore, coke, alumina and ferro-nickel: material industrial input channels; no specific listed-issuer HS8 allocation is established here.
4. PV cells: USD460m import line; no Indonesia-specific Indian listed issuer sourcing share established.
5. Indonesia local auto ecosystem: TVS Motor's manufacturing capacity and supplier network are a direct local-market channel, but not India-to-Indonesia HS8 export attribution.
6. Export products such as bovine meat, groundnuts, engines, vehicle/motorcycle parts and diesel remain national product flows without exact listed-issuer allocation.

- Indonesia remains a Tier-1 research priority in the overlay, but current value-file screen is provisional because current value row counts conflict with C373 pair audit and the pair exception state remains open.
- Research-only 40/25/20/10/5 score NOT_COMPUTED; no comparable 63-country ranking, GCR composite, market event panel, H+1/H+3/H+5 predictive edge or stock signal.
- No production or trade alert change.

## 8. Indonesia acceptance matrix
| Gate | Result |
|---|---|
| Existing C373 Import/Export exception audit | REUSED; not rerun |
| Current Library Value files located | PASS |
| Current Import/Export Value row counts | 2,381 / 4,434 |
| C373 prior Value row counts | 876 / 831 — conflict unresolved |
| Existing Value/Quantity pair status | FAIL/PARTIAL retained; 121 Import and 166 Export quantity-only; Export country-label variant |
| Current Value strict HS8 | PARTIAL: 2,310/2,381 Import; 4,339/4,434 Export |
| FY25-26 value totals | PROVISIONAL; aggregate full-year receipt/vintage not verified |
| Official Apr-Dec 2025 DGCIS cross-check | PASS at nine-month aggregate comparison only |
| Listed issuer-country/product channels | VERIFIED: Tata Power coal; Adani Enterprises coal sourcing; AWL crude palm oil; TVS local manufacturing |
| Exact issuer-to-HS8 shipment/value allocation | UNKNOWN |
| Indonesia FULL_PASS / normalized GCR score | NOT_AUTHORIZED |
| Synchronized market panel / stock signal | NOT_PRODUCED |

## 9. Next priority
- Do not repeat C373 pair QA. First resolve the current Value-file row-count conflict against the exact historical C373 raw snapshot and quantity workbooks, using file hashes/version history if available. Until then keep the pair exception gate open and do not use this screen in a certified 63-country comparison.
- After resolving that blocker, proceed to the next highest-priority unfinished fixed-63 country using the same framework; skip all accepted PASS tasks.
- Reopen Indonesia issuer mapping only if official shipment, importer/exporter, counterparty or company filing evidence provides a country-specific HS8 allocation.

## 10. Sources
- Department of Commerce Annual Report 2025-26, Indonesia ASEAN trade table (Apr-Dec 2025 provisional): https://www.commerce.gov.in/files/2026-04/Annual_0.pdf
- MEA India-Indonesia Bilateral Brief: https://www.mea.gov.in/Portal/ForeignRelation/India-Indonesia-_Bilateral.pdf
- Tata Power FY2025-26 Annual Report: https://nsearchives.nseindia.com/annual_reports/AR_29380_TATAPOWER_2025_2026_A_16197784_10062026203510.pdf
- Adani Enterprises official NSE-filed prospectus: https://nsearchives.nseindia.com/content/equities/PD_ADANIENT_251124.pdf
- AWL Agri Business FY2024-25 Annual Report: https://nsearchives.nseindia.com/corporate/AWL_03062025193145_SEARLETTER.pdf
- TVS Motor media release, 04-Dec-2026: https://nsearchives.nseindia.com/corporate/TVSMOTOR_04122026123513_TVSMediaReleaseBSENSESGD.pdf
- C373 fixed-63 five-country exception audit; current value row-count conflict is preserved and not treated as a pair PASS.

## 11. Protected invariants
₹0; official/free sources only; no paid APIs, external contact, confidential customs data, access-control bypass, fabricated values, timestamps, HS mappings or issuer allocation. Fixed 63-country cohort unchanged. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.
