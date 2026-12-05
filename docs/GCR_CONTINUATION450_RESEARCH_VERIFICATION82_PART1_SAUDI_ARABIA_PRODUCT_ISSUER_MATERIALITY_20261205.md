# Research Verification 82 — Part 1 / GCR Continuation 450
Date: 2026-12-05 (Asia/Kolkata)
Country: Saudi Arabia (SAU) | Fixed cohort: 63 | FY2025-26 | Research-only | Spend: ₹0
Status: EXISTING PAIR QA PASS REUSED; STRICT-HS8 PARTIAL; MULTIPLE LISTED ISSUER/PRODUCT-COUNTRY CHANNELS VERIFIED; EXACT HS8 COMPANY ALLOCATION UNKNOWN

## 1. Continuity preflight and duplicate prevention
- Re-read current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 inventory, India Trade Exposure / Equity-Market Country Priority Overlay, Library Archive 1–81, C374 report, and Saudi Library workbooks/audit files.
- China C449 was completed as the current Tier-0 fixed-cohort task. Saudi Arabia is the next Tier-0 fixed-cohort country in the overlay.
- C374 already audited Saudi combined workbooks and accepted Value/Quantity exact pairing: Import 1,067/1,067; Export 5,808/5,808; zero unmatched, duplicate, description or country mismatches. This accepted Pair-QA was reused, not rerun.
- Existing Saudi strict-HS8 coverage: Import 1,050/1,067 (17 non8); Export 5,540/5,808 (268 non8). Existing exception-mapping register retained; no padding or correction.
- The current Library import/export workbooks were read for Value sheets only to rank product leaders. No duplicate pairing audit, BOP/IMF route, or source re-acquisition was performed.

## 2. Current Saudi Library workbook identity and raw integrity
| Direction | Workbook | Bytes | SHA-256 |
|---|---|---:|---|
| Import (Value + Quantity + Audit tabs) | SAUDI_ARAB_IMPORT_HS8_FY2025-26.xlsx | 260,896 | 327052d858d553113bdb7f7702c89d07143954b6be592c504e3b5a8fdbcd0f95 |
| Export (Value + Quantity + Audit tabs) | SAUDI_ARAB_EXPORT_HS8_FY2025-26.xlsx | 1,557,172 | 3c2f8f443b9f19ac9a3bc30f9404f9eaebe6e948cff8fe87df44b98146f8a052 |

- Both workbooks contain Value_INR_USD, Quantity and Audit tabs.
- Existing C374 acceptance remains the controlling pair-QA evidence. No new pairing result is claimed.
- Source query/filter receipt, authenticated extraction timestamp/timezone and effective FY2025-26 HS mapping vintage remain UNKNOWN.

## 3. FY2025-26 bilateral trade values from Library
- India imports from Saudi Arabia: USD30,790,219,857 (USD30.790bn).
- India exports to Saudi Arabia: USD10,281,125,693 (USD10.281bn).
- Combined: USD41,071,345,550 (USD41.071bn); India trade deficit in this workbook snapshot: USD20.509bn.
- Rounded totals reconcile with the official Department of Commerce TIA overlay baseline (Saudi imports about USD30.79bn; exports about USD10.28bn; total about USD41.07bn). This is aggregate-level corroboration only, not a line-level provenance/vintage acceptance.

## 4. Saudi import product leaders
| Rank | HS code | Product | USD value | Share of import value |
|---:|---|---|---:|---:|
| 1 | 27090010 | Crude petroleum | 19,524,376,281 | 63.41% |
| 2 | 31053000 | Diammonium hydrogenorthophosphate (DAP) | 1,976,159,888 | 6.42% |
| 3 | 71081290 | Other unwrought gold | 989,666,549 | 3.21% |
| 4 | 27111300 | Liquefied butanes | 926,683,811 | 3.01% |
| 5 | 27111200 | Liquefied propane | 785,470,768 | 2.55% |
| 6 | 88024000 | Aircraft, unladen weight over 15,000 kg | 702,091,659 | 2.28% |
| 7 | 74040012 | Copper scrap | 503,895,895 | 1.64% |
| 8 | 29025000 | Styrene | 488,726,230 | 1.59% |
| 9 | 76020010 | Aluminium scrap | 421,629,779 | 1.37% |
| 10 | 28141000 | Anhydrous ammonia | 333,688,458 | 1.08% |

Additional input lines: petroleum coke HS27131190 USD316.249m; polypropylene HS39021000 USD300.665m; methanol HS29051100 USD274.133m; linear alkylbenzene HS38170011 USD271.927m; base oil HS27101971 USD139.868m.

## 5. Saudi export product leaders
| Rank | HS code (literal) | Product | USD value | Share of export value |
|---:|---|---|---:|---:|
| 1 | 87032291 | Motor cars, 1,000cc to below 1,500cc | 1,193,483,704 | 11.61% |
| 2 | 74081190 | Other copper wire, max cross-section over 6mm | 877,812,599 | 8.54% |
| 3 | 10063012 | Parboiled Basmati rice | 598,871,487 | 5.82% |
| 4 | 29022000 | Benzene | 517,291,471 | 5.03% |
| 5 | 10063092 | Basmati rice | 344,122,756 | 3.35% |
| 6 | 2023000 | Boneless frozen bovine meat — source string is 7 digits; not padded | 327,664,587 | 3.19% |
| 7 | 87042100 | Goods vehicles, GVW not exceeding 5 tonnes | 201,048,878 | 1.96% |
| 8 | 84818030 | Industrial valves | 163,545,767 | 1.59% |
| 9 | 71131913 | Gold jewellery, studded with diamonds | 161,030,742 | 1.57% |
| 10 | 79011100 | Zinc, not alloyed, >=99.99% | 128,520,550 | 1.25% |

The two leading Basmati rice lines total USD942.994m. The original seven-digit meat code remains unchanged; no padding or parent-code substitution.

## 6. Listed Indian issuer / product-country evidence bridge
### A. IndianOil Corporation (NSE: IOC) — crude oil and LPG
- IndianOil's official India Energy Week page records discussions with Saudi Aramco on existing term contracts for crude oil and LPG, including potential enhancement of volumes over longer periods.
- This is direct issuer-country/product procurement-channel evidence matching Saudi's largest import line, crude petroleum HS27090010 USD19.524bn, and LPG butane/propane lines HS27111300 + HS27111200 USD1.712bn combined.
- Exact IOC cargo nominations, annual Saudi-origin volumes, price share and customs HS8 allocation are not published in the reviewed evidence. Status: COUNTRY/PRODUCT PROCUREMENT CHANNEL VERIFIED; COMPANY-SPECIFIC HS8 VALUE UNKNOWN.

### B. Coromandel International (NSE: COROMANDEL) — DAP fertilizer
- Coromandel's official NSE-filed 24-Jul-2025 announcement says it signed a long-term agreement with Ma'aden, a Saudi Arabia-based fertilizer producer, to secure DAP shipments to India.
- Saudi HS31053000 DAP imports total USD1.976bn in the Library FY2025-26 workbook. This is a direct listed-issuer/product/country procurement channel.
- Contract volume, shipment-level HS8 allocation and Coromandel's share of the national DAP total are not disclosed in the reviewed source. Status: CHANNEL VERIFIED; EXACT CUSTOMS ALLOCATION UNKNOWN.

### C. Sunlite Recycling Industries (NSE SME: SUNLITE) — copper scrap
- Sunlite's official NSE-filed investor presentation says it sources copper scrap from domestic markets and imports, including from Saudi Arabia, UAE and USA; it manufactures copper rods, wires, strips and profiles.
- Saudi HS74040012 copper scrap imports total USD503.896m. This creates a direct country/product input link to a listed copper recycler.
- Saudi-specific company volume/value and exact shipment allocation are not disclosed. Status: DIRECT COUNTRY/PRODUCT SOURCING VERIFIED; EXACT HS8 COMPANY SHARE UNKNOWN.

### D. LT Foods (NSE: LTFOODS) — Basmati rice
- LT Foods FY2025-26 investor presentation reports ₹53 crore revenue from Saudi Arabia for 12M FY26. Its FY2025-26 annual report also says it expanded in Saudi Arabia and launched Mazza Basmati rice there.
- Saudi imports from India include parboiled Basmati HS10063012 USD598.871m and Basmati HS10063092 USD344.123m; combined USD942.994m.
- This verifies a country and product-market channel. The company does not disclose how much of its Saudi revenue maps to either HS8 customs line. Status: COUNTRY REVENUE + BASMATI CHANNEL VERIFIED; EXACT HS8 VALUE UNKNOWN.

### E. Maruti Suzuki India (NSE: MARUTI) — passenger vehicles
- Maruti Suzuki FY2024-25 Annual Integrated Report identifies Saudi Arabia among its top five export destinations and reports 33,348 vehicles exported there.
- Saudi HS87032291 passenger-car imports total USD1.193bn in the FY2025-26 workbook. This is a relevant product/country channel; the reported Maruti volume is FY2024-25 and the model-level/HS8 mapping is not established for FY2025-26.
- Status: COUNTRY EXPORT CHANNEL VERIFIED (FY2024-25); FY2025-26 HS8 COMPANY ALLOCATION UNKNOWN.

### Other Saudi flows
- Gold, styrene, aluminium scrap, ammonia, benzene, copper wire, industrial valves and frozen meat are material trade lines. No additional listed issuer is assigned without a company filing, counterparty, or shipment/origin source linking that issuer to the specific Saudi HS8 line.

## 7. GCR commercial interpretation — no stock signal
1. Energy: crude oil dominates Saudi-origin imports (63.41% of total); IOC has a documented Saudi Aramco term-contract channel. This is the strongest macro-to-listed-company supply-cost / refinery-feedstock pathway.
2. Fertilizer security: DAP is 6.42% of Saudi import value; Coromandel's Ma'aden long-term supply agreement is a direct company-product-country bridge.
3. Non-ferrous metals: Saudi copper scrap imports are USD503.896m; SUNLITE discloses Saudi sourcing. This is a direct input-cost/recycling margin channel.
4. Food exports: Basmati lines total USD942.994m; LT Foods reports ₹53 crore Saudi revenue and local brand expansion.
5. Passenger vehicles: Saudi is a major export destination for Maruti; national HS87032291 value is USD1.193bn, but current FY26 company allocation is unknown.

- Saudi is Tier-0/high country materiality. Research-only 40/25/20/10/5 score NOT_COMPUTED because the 63-country issuer/materiality and market panels are not yet complete/comparable.
- No country rank, GCR composite, market event panel, H+1/H+3/H+5 predictive edge, or stock signal is produced.
- Aggregate trade value or issuer-country channel does not imply a buy/sell recommendation.

## 8. Saudi acceptance matrix
| Gate | Result |
|---|---|
| Existing C374 Import Pair-QA | PASS 1,067/1,067 (reused) |
| Existing C374 Export Pair-QA | PASS 5,808/5,808 (reused) |
| Strict numeric HS8 | PARTIAL: 1,050/1,067 Import; 5,540/5,808 Export |
| Current raw workbook hashes | CAPTURED |
| FY2025-26 aggregate TIA cross-check | PASS at rounded aggregate level only |
| DGCIS query/filter receipt | UNKNOWN |
| Authenticated extraction timestamp/timezone | UNKNOWN |
| Effective FY2025-26 mapping vintage | UNKNOWN |
| Listed issuer-country/product channels | VERIFIED: IOC, Coromandel, SUNLITE, LT Foods, Maruti at stated evidence levels |
| Exact issuer-to-HS8 shipment/value allocation | UNKNOWN |
| Saudi FULL_PASS / normalized GCR score | NOT_AUTHORIZED |
| Synchronized market panel / stock signal | NOT_PRODUCED |

## 9. Next priority
- Do not repeat Saudi pair QA or accepted BOP/FX work. Reopen only for new raw files, official source receipt/vintage, or company shipment/counterparty evidence.
- Next fixed-63 candidate: Indonesia (IDN), a Tier-1 country in the India Trade Exposure overlay. Reuse C373's existing exception audit; do not rerun unchanged pair QA. The next eligible task is value-side product materiality and public listed-issuer bridge, while retaining the existing Import/Export quantity-only exceptions and source-label issue.
- Do not promote Indonesia to PASS or assign any company HS8 value until those exceptions and provenance gates are independently resolved.

## 10. Sources
- Department of Commerce TIA portal: https://trade-analytics.commerce.gov.in/public/de
- C374 Saudi combined workbook and country gate audit: docs/GCR_CONTINUATION374_RESEARCH_VERIFICATION75_PART1_FIXED63_COMBINED_WORKBOOK_AND_COUNTRY_GATE_AUDIT_20261203.md
- IndianOil / Saudi Aramco term-contract discussions: https://iocl.com/pages/IEW
- Coromandel NSE-filed update and Ma'aden DAP long-term agreement, 24-Jul-2025: https://nsearchives.nseindia.com/corporate/COROMANDELINT_24072025173655_SEletter_SD.pdf
- Sunlite Recycling Industries NSE investor presentation: https://nsearchives.nseindia.com/corporate/SUNLITE_04112026122104_Investor_Presentation.pdf
- Sunlite FY2025-26 Annual Report: https://nsearchives.nseindia.com/annual_reports/SME_AR_31794_SUNLITE_2025_2026_A_4187544_07092026205754.pdf
- LT Foods FY2025-26 investor presentation: https://nsearchives.nseindia.com/corporate/532783_14052026220043_IR_presentation.pdf
- LT Foods FY2025-26 Annual Report: https://nsearchives.nseindia.com/annual_reports/AR_31819_LTFOODS_2025_2026_A_23957481_07092026230355.pdf
- Maruti Suzuki FY2024-25 Annual Integrated Report: https://nsearchives.nseindia.com/corporate/MARUTIASHISH_05082025205113_STxIntimation_Notice_AR_05Aug2025.pdf
- Indian fertilizer sector Saudi DAP long-term supply agreement context: https://nsearchives.nseindia.com/corporate/KHAICHEM_24042026104157_INVESTORPRESENTATION_TOBEUPLOAD.pdf

## 11. Protected invariants
₹0; official/free sources only; no paid APIs, external contact, confidential customs data, access-control bypass, fabricated values, timestamps, HS mappings or issuer allocation. Fixed 63-country cohort unchanged. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.
