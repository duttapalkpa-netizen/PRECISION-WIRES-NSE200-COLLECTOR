# Research Verification 82 — Part 1 / GCR Continuation 456
Date: 2026-12-05 (Asia/Kolkata)
Country: Malaysia (MYS) | Fixed cohort: 63 | FY2025-26 | Research-only | Spend: ₹0
Status: VALUE FILES VERIFIED; C375 PAIR-QA PASS REUSED; STRICT-HS8 PARTIAL; AWL PALM-OIL COUNTRY/PRODUCT CHANNEL VERIFIED; OTHER ISSUER-HS8 ALLOCATION UNKNOWN

## 1. Continuity and duplicate-prevention preflight
- Re-read current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 inventory, India Trade Exposure overlay, C326 Malaysia trade-to-equity report, C375 Malaysia/Kazakhstan pair audit, and C449–C455 recent country reports.
- MYS is a fixed-63 cohort member and Tier-2 trade overlay country. C326 already documented FY2025-26 bilateral trade, Malaysian CY2025 separately, sector channels and national BOP vintage boundary. C375 completed exact Import/Export Value/Quantity pairing QA.
- C375 accepted pair QA is reused; no repeated pair audit: Import 3,224/3,224, Export 5,475/5,475; zero unmatched, duplicate, shared-code description mismatch or country-label mismatch. Strict HS8 remains partial: 3,200/3,224 Import (24 non8), 5,192/5,475 Export (283 non8). Existing source receipt/vintage unknown.
- The /MALAYSIA and /Malaysia folder paths still return empty; the four exact files are discoverable through semantic Library search. This is an alias/path-resolution issue, not evidence that the files are absent. No alternate-country file was substituted.
- No MYS BOP/IMF/BNM/FX route was reopened. C299 asset/liability numeric PASS and vintage PENDING remain unchanged. This report is a bounded HS8 product-value and issuer-materiality extension.

## 2. Current Library Value-file raw integrity
| Direction | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import Value | MALAYSIA_IMPORT_VALUE_INR_USD_FY2025-26.xlsx | 3,224 | 530,207 | 3247c63b1a24b4cc77479e068c0d17562daf43df50529321b5fc4f61bb108be8 |
| Export Value | MALAYSIA_EXPORT_VALUE_INR_USD_FY2025-26.xlsx | 5,475 | 857,403 | 7881c4958cf718954ded9f03c43039d5b6a0343fcbff0be8a17c5b4241da058e |
- All current Import Value rows carry Country Name=MALAYSIA; all Export Value rows carry MALAYSIA.
- No duplicate HS codes, blank HS codes or blank descriptions in either current Value file.
- Strict numeric HS8 counts: Import 3,200/3,224; Export 5,192/5,475. Preserve 24 and 283 non-8-digit source strings literally.
- C375 pair PASS is controlling; current value raw hashes confirm the same Library files by byte size and row counts. Do not recalculate or promote the pair gate based on this value-only pass.

## 3. FY2025-26 bilateral value baseline
- India imports from Malaysia: USD14,174,193,873 (USD14.174bn).
- India exports to Malaysia: USD6,825,552,969 (USD6.826bn).
- Combined: USD20,999,746,842 (USD21.000bn); India merchandise trade deficit in this Library snapshot: USD7.349bn.
- These sums reproduce the rounded Indian Department of Commerce / IBEF FY2025-26 series used in C326 (imports about USD14.17bn, exports about USD6.82bn, combined USD20.99bn). Aggregate-level cross-check only; it does not validate every HS8 line or source vintage.
- Malaysia's own CY2025 reported bilateral total USD18.59bn remains a separate calendar-year / Malaysian-reporter series; do not combine it with this Indian FY2025-26 series.

## 4. Malaysia import product leaders — India imports from Malaysia
| Rank | HS code | Product | USD value | Share |
|---:|---|---|---:|---:|
| 1 | 15111000 | Crude palm oil and fractions | 2,948,330,881 | 20.81% |
| 2 | 27090010 | Crude petroleum | 578,049,562 | 4.08% |
| 3 | 85423100 | Digital monolithic integrated circuits | 514,620,378 | 3.63% |
| 4 | 84715000 | Digital processing units | 387,890,780 | 2.74% |
| 5 | 70071900 | Other toughened/tempered safety glass | 332,893,980 | 2.35% |
| 6 | 40051000 | Rubber compounded with carbon black/silica | 317,453,790 | 2.24% |
| 7 | 76012010 | Alloyed aluminium ingots | 228,091,073 | 1.61% |
| 8 | 74081990 | Other copper wire, cross-section <=6mm | 227,443,768 | 1.61% |
| 9 | 84733010 | Parts/accessories of microprocessors | 205,695,792 | 1.45% |
| 10 | 84111200 | Turbo-jets, thrust >25kN | 203,314,440 | 1.43% |
Other relevant lines: solid-state storage devices HS85235100 USD178.268m; refined copper tubes HS74111000 USD174.872m; lauryl alcohol HS38237020 USD170.707m; wafer manufacturing machinery HS84861000 USD162.392m; fertilizer-grade urea HS31021010 USD155.386m; PV modules HS85414300 USD112.406m; other ICs HS85423900 USD111.793m; memories HS85423200 USD110.307m.

## 5. Malaysia export product leaders — India exports to Malaysia
| Rank | HS code (literal) | Product | USD value | Share |
|---:|---|---|---:|---:|
| 1 | 2023000 | Boneless frozen bovine meat — 7-digit source string; not padded | 631,699,612 | 9.25% |
| 2 | 84111200 | Turbo-jets, thrust >25kN | 444,367,740 | 6.51% |
| 3 | 27101961 | Distillate oil | 363,079,357 | 5.32% |
| 4 | 27101944 | Automotive diesel fuel | 315,422,362 | 4.62% |
| 5 | 27101920 | Aviation turbine fuel | 246,997,341 | 3.62% |
| 6 | 27101939 | Aviation turbine fuel, kerosene type | 229,180,902 | 3.36% |
| 7 | 76011010 | Unalloyed aluminium ingots | 197,635,535 | 2.90% |
| 8 | 27101959 | Grade HV petroleum oil | 155,131,105 | 2.27% |
| 9 | 71131911 | Gold jewellery parts | 143,873,487 | 2.11% |
| 10 | 29024300 | P-xylene | 142,133,104 | 2.08% |
Other export lines include motor gasoline HS27101241 USD130.269m; rice HS10063099 USD96.945m; HPS groundnut kernels HS12024210 USD86.415m; fresh onions source code 7031019 USD77.989m (7 digits, not padded); copper cathodes HS74031100 USD60.289m; maize starch HS11081200 USD58.034m; alloyed aluminium billets HS76012020 USD55.909m.

## 6. Listed Indian issuer / product-country bridge
### A. AWL Agri Business Limited (NSE: AWL) — palm oil / edible-oil feedstock
- AWL FY2024-25 official annual report states crude palm oil is sourced from Malaysia and Indonesia; palm and sunflower oils are almost entirely imported. It states over 70% of palm oil is procured from Wilmar International, its parent, and gives Malaysia/Indonesia as crude palm-oil source countries.
- Malaysia Library HS15111000 is USD2.948bn, 20.81% of all India imports from Malaysia in this workbook.
- This is a direct company-country-product raw-material channel and an operating input-cost/procurement-availability transmission path. AWL does not disclose Malaysia-only volume/value or the share of this national HS8 line procured by AWL. Do not allocate national USD2.948bn to AWL.
- AWL FY2025-26 annual report describes diversified supplier relationships, palm-oil traceability and sourcing governance, but the reviewed excerpt does not provide a Malaysia-only origin split. Retain FY24-25 origin statement as the explicit country-specific evidence vintage.

### B. Other Malaysia-linked sectors — national trade exposure only
- Digital ICs, processing units, microprocessor parts, storage devices, memories and wafer-manufacturing machinery are significant Malaysia import lines. No direct Malaysia-specific sourcing allocation was established in this bounded issuer search for Indian EMS/semiconductor companies. Do not infer exposure from sector membership alone.
- Crude petroleum, jet engines, fuel products, aluminium, copper wire and industrial rubber are also material. C326 maps conditional OMC/refining, aerospace, metals, auto-ancillary and engineering channels; no new named issuer-specific Malaysia HS8 shipment/value disclosure was established in this pass.
- Biocon's Malaysia manufacturing subsidiary is an operating-presence fact, not evidence that its operations explain a particular India-Malaysia customs HS8 trade line; no such allocation is made here.

## 7. GCR commercial interpretation — no stock signal
1. Palm oil: dominant Malaysia-to-India import product at USD2.948bn / 20.81%; AWL is the strongest verified Indian listed issuer link through disclosed Malaysia/Indonesia CPO sourcing. Price transmission depends on palm/soy/sunflower spreads, duties, inventory and retail pass-through.
2. Electronics / semiconductors: Malaysia supplies material digital IC, computer processing, microprocessor parts, storage and memory lines. Strategically relevant to India's electronics supply chain, but listed-company origin shares remain UNKNOWN.
3. Crude oil and petroleum products: crude imports from Malaysia USD578m; India exports significant distillates/diesel/ATF back to Malaysia. Two-way refining/product-trade channel; no specific Indian listed issuer allocation established.
4. Aerospace: turbojet engines appear on both import and export top lists; product codes and trade direction need product-level/counterparty checks before attribution to any airline, MRO or aerospace company.
5. Metals / rubber / glass: aluminium, copper wire, compounded rubber and safety glass matter for industrial and auto supply chains; issuer-specific exposure not established.
- MYS trade materiality is high within Tier-2. Research-only 40/25/20/10/5 score NOT_COMPUTED because issuer materiality and all-country normalization are incomplete.
- No normalized country rank, GCR composite, synchronized market panel, H+1/H+3/H+5 predictive edge or stock signal is produced.

## 8. Acceptance matrix
| Gate | Result |
|---|---|
| Current Value files located by semantic Library search | PASS |
| Current Import Value rows / raw hash | 3,224 / captured |
| Current Export Value rows / raw hash | 5,475 / captured |
| C375 exact Import Pair-QA | PASS 3,224/3,224 (reused) |
| C375 exact Export Pair-QA | PASS 5,475/5,475 (reused) |
| Strict numeric HS8 | PARTIAL: 3,200/3,224 Import; 5,192/5,475 Export |
| FY25-26 aggregate cross-check to C326/IBEF | PASS at rounded headline level |
| Exact DGCIS query/filter receipt | UNKNOWN |
| Authenticated extraction timestamp/timezone | UNKNOWN |
| Effective FY2025-26 mapping vintage | UNKNOWN |
| AWL Malaysia/Indonesia palm-oil sourcing | VERIFIED at company-country-product level |
| AWL Malaysia-specific HS8 shipment/value | UNKNOWN |
| Other issuer-specific Malaysia HS8 allocation | UNKNOWN |
| MYS FULL_PASS / normalized GCR score | NOT_AUTHORIZED |
| Synchronized market panel / stock signal | NOT_PRODUCED |

## 9. Next priority
- Do not rerun MYS pair QA, C326 trade overlay, or C299 BOP/FX/IMF work. Reopen only on new raw version, official DGCIS receipt/vintage, or AWL/other issuer Malaysia-specific procurement volume/counterparty evidence.
- Next fixed-63 country selection must follow fresh preflight. Peru remains an independent source-vintage/monthly payload blocker; do not switch into its already audited PASS work. For the product/issuer overlay queue, use latest India Trade Exposure tier and choose only an unfinished in-cohort country with new evidence; skip accepted country QA.
- Preserve MYS BOP asset/liability PASS, vintage PENDING, FULL_PASS=NO and aggregate NOT_AUTHORIZED. This trade overlay does not alter national BOP status.

## 10. Sources
- C326 Malaysia India trade-to-equity audit: docs/GCR_CONTINUATION326_MALAYSIA_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md
- C375 Malaysia/Kazakhstan HS8 pair audit: docs/GCR_CONTINUATION375_RESEARCH_VERIFICATION75_PART2_MALAYSIA_KAZAKHSTAN_TRADE_PAIR_AUDIT_20261203.md
- AWL Agri Business FY2024-25 Annual Report (official NSE archive): https://nsearchives.nseindia.com/corporate/AWL_03062025193145_SEARLETTER.pdf
- AWL Agri Business FY2025-26 Annual Report (official NSE archive): https://nsearchives.nseindia.com/annual_reports/AR_29388_AWL_2025_2026_A_19656253_13062026144340.pdf
- Department of Commerce / IBEF Malaysia trade profile (C326 source): https://www.ibef.org/indian-exports/india-malaysia-trade
- Malaysia MFA CY2025 trade series (C326 source): https://www.kln.gov.my/web/guest/post/official-visit-of-the-prime-minister-of-the-republic-of-india-to-malays-1
- TIA portal mapping/vintage notes: https://trade-analytics.commerce.gov.in/public/de

## 11. Protected invariants
₹0; official/free sources only; no paid APIs, external contact, confidential customs data, access-control bypass, fabricated values, timestamps, HS mappings or issuer allocation. Fixed 63-country cohort unchanged. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.
