# Research Verification 82 — Part 1 / GCR Continuation 452
Date: 2026-12-05 (Asia/Kolkata)
Country: South Africa (ZAF) | Fixed cohort: 63 | FY2025-26 | Research-only | Spend: ₹0
Status: EXISTING COMBINED-WORKBOOK PAIR QA REUSED; STRICT-HS8 PARTIAL; PRODUCT LEADERS VERIFIED FROM VALUE TABS; LISTED ISSUER/COUNTRY CHANNELS VERIFIED AT STATED EVIDENCE LEVELS; EXACT HS8 ALLOCATION UNKNOWN

## 1. Continuity preflight and duplicate prevention
- Re-read current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 inventory, India Trade Exposure overlay, Library Archive 1–81, C374 combined-workbook audit and C449–C451 reports.
- South Africa is a fixed-63 member with existing combined Import and Export Value/Quantity workbooks. C374 already audited the paired workbook structures and found no unmatched rows; this accepted pair QA is reused, not rerun.
- Existing C374 strict-HS8 coverage: Import 1,176/1,216 (40 non8); Export 5,141/5,335 (194 non8). No HS padding or correction.
- Current workbooks were read only for the Value tabs and official company/market evidence. No BOP/FX source route or previous South Africa national validation task was repeated.

## 2. Current Library workbook identity and raw integrity
| Direction | Workbook | Bytes | SHA-256 |
|---|---|---:|---|
| Import (combined Value/Quantity) | SOUTH_AFRICA_IMPORT_HS8_VALUE_QUANTITY_2025-26.xlsx | 231,064 | 9546555128356de36940d6cea24709b911254a27f4e96db0432b614dac481bce |
| Export (combined Value/Quantity) | SOUTH_AFRICA_EXPORT_HS8_VALUE_QUANTITY_2025-26.xlsx | 1,115,512 | 7f3ba717ba31f53284c455ab8626d9c84c54a5f64531eabe1da85d61a133e258 |

- Import workbook contains IMPORT_HS8 and AUDIT sheets; Export contains EXPORT_HS8 and AUDIT sheets.
- Existing audit tabs confirm Import 1,216 Value rows / 1,216 Quantity rows / 1,216 paired rows / zero unmatched; Export 5,335 / 5,335 / 5,335 / zero unmatched. These are read as existing workbook audit evidence, not a new pair run.
- Source query/filter receipt, authenticated extraction timestamp/timezone and effective FY2025-26 mapping vintage remain UNKNOWN.

## 3. FY2025-26 bilateral trade values from Library Value tabs
- India imports from South Africa: USD8,560,175,663 (USD8.560bn).
- India exports to South Africa: USD7,008,414,812 (USD7.008bn).
- Combined: USD15,568,590,475 (USD15.569bn); India trade deficit in this workbook snapshot USD1.552bn.
- These values are a current Library workbook screen. No separate full-year official DGCIS query receipt or mapping-vintage reconciliation is captured; do not treat aggregate alignment as full provenance acceptance.

## 4. South Africa import product leaders
| Rank | HS code | Product | USD value | Share of import value |
|---:|---|---|---:|---:|
| 1 | 71081210 | Gold, 99.5% or more by weight | 3,083,216,872 | 36.02% |
| 2 | 27011920 | Steam coal | 2,818,890,049 | 32.93% |
| 3 | 71023100 | Non-industrial diamonds, unworked/simply sawn/cleaved/bruted | 425,181,807 | 4.97% |
| 4 | 47020000 | Chemical wood pulp, dissolving grades | 403,932,386 | 4.72% |
| 5 | 26020040 | Manganese ore, <40% but >=35% Mn | 230,192,406 | 2.69% |
| 6 | 25292200 | Fluorspar, >97% calcium fluoride | 120,542,360 | 1.41% |
| 7 | 74031100 | Refined copper cathodes | 106,755,186 | 1.25% |
| 8 | 26020070 | Manganese ore sinters/agglomerates | 79,739,243 | 0.93% |
| 9 | 26020030 | Manganese ore, 40–44% Mn band | 78,270,050 | 0.91% |
| 10 | 26020050 | Manganese ore, 30–35% Mn band | 65,049,935 | 0.76% |

Other relevant lines include blister copper HS74020010 USD62.266m, chrome ore HS26100020 USD49.021m, nickel HS75021000 USD31.535m, and lead-acid battery scrap HS85491100 USD25.746m. Apple source string 8081000 remains 7 digits and unpadded.

## 5. South Africa export product leaders
| Rank | HS code | Product | USD value | Share of export value |
|---:|---|---|---:|---:|
| 1 | 87032291 | Motor cars, 1,000cc to below 1,500cc | 1,047,311,954 | 14.94% |
| 2 | 27101944 | Automotive diesel fuel | 955,396,434 | 13.63% |
| 3 | 27101241 | Motor gasoline | 642,531,241 | 9.17% |
| 4 | 30049099 | Other retail medicines | 388,441,518 | 5.54% |
| 5 | 87032191 | Motor cars, <=1,000cc | 336,941,933 | 4.81% |
| 6 | 27101949 | High-flash/high-speed diesel | 208,143,730 | 2.97% |
| 7 | 87041010 | Off-highway dumpers | 85,984,563 | 1.23% |
| 8 | 84295900 | Other mechanical shovels/excavators/loaders | 85,635,163 | 1.22% |
| 9 | 87089900 | Other vehicle parts/accessories | 67,780,432 | 0.97% |
| 10 | 10063019 | Other parboiled rice | 55,060,461 | 0.79% |

Other vehicle exports include goods vehicles HS87042100 USD51.372m, passenger cars >1,500cc HS87032391 USD44.349m, tractors HS87019300 USD39.526m and excavators HS84295200 USD35.849m.

## 6. Listed Indian issuer / product-country evidence bridge
### A. Adani Enterprises (NSE: ADANIENT) — imported coal sourcing
- Its official NSE-filed prospectus states that the integrated resource management business sources coal from Indonesia, South Africa and Australia (also the United States) and sells to power, steel and cement customers.
- FY2024 handled coal volume was 82.1 MMT across all origins; no South Africa-only volume or national HS8 line allocation is disclosed.
- This is a direct company-country-product sourcing channel corresponding to South Africa steam-coal imports HS27011920 USD2.819bn. Status: COUNTRY/PRODUCT SOURCING VERIFIED; COMPANY-SPECIFIC SA VOLUME/HS8 ALLOCATION UNKNOWN.

### B. Maruti Suzuki (NSE: MARUTI) — passenger-vehicle exports
- Maruti Suzuki FY2024-25 Annual Integrated Report identifies South Africa as a top-five export destination and reports 95,597 vehicles exported there.
- South Africa FY2025-26 Library export line HS87032291 is USD1.047bn; another passenger-car line HS87032191 is USD336.942m. This is a strong product/country market channel, but Maruti's FY2024-25 volume is not a FY2025-26 customs value allocation.
- FY2025-26 NSE filing also lists Suzuki Auto South Africa (Pty) Ltd as a fellow subsidiary and records sale-of-goods/services related-party activity; this corroborates a commercial group channel, not a customs HS8 mapping.
- Status: COUNTRY EXPORT CHANNEL VERIFIED; FY2025-26 HS8 COMPANY VALUE UNKNOWN.

### C. MOIL (NSE: MOIL) — manganese price/import-parity transmission
- MOIL's 26-Nov-2026 investor presentation identifies South Africa as 38% of estimated world manganese mine output in 2025 (7.6 Mt) and India's 2024 manganese ore imports at 6.9 Mt.
- MOIL management's November-2026 investor call says India imports roughly 65% of manganese ore and international prices, especially supply from South Africa and other few major producers, influence domestic manganese prices and MOIL realizations.
- South Africa Library manganese-ore lines HS26020040, HS26020070, HS26020030 and HS26020050 together are a material input basket. This is a domestic price/import-parity transmission channel for MOIL, not proof that MOIL imports South African ore.
- Status: PRICE-BENCHMARK / IMPORT-PARITY EXPOSURE VERIFIED; DIRECT SA PROCUREMENT NOT_ESTABLISHED.

### D. Other South Africa flows
- Gold and diamonds are major import lines; no reviewed public filing links a named listed Indian buyer to the specific South Africa HS8 values.
- Chemical wood pulp, fluorspar and copper are material industrial inputs; no company-country shipment allocation was established in this bounded pass.
- Diesel, gasoline, retail medicines, dumpers, excavators and other vehicle parts are major export lines. Do not allocate them to IOC/BPCL/HPCL, pharma or auto issuers without shipment/company-specific evidence.

## 7. GCR commercial interpretation — no stock signal
1. Gold and steam coal together represent about 68.95% of the current South Africa import Value workbook. These are distinct channels: precious-metal/working-capital exposure and thermal/industrial fuel exposure.
2. Adani Enterprises has a direct South Africa coal-sourcing channel, but its country-specific tonnage and HS8 value remain unknown.
3. Maruti has a verified South Africa passenger-vehicle export market; exact FY2025-26 customs allocation remains unknown.
4. MOIL's domestic manganese price realization is sensitive to global import-parity conditions where South Africa is a major producer; this is a price benchmark channel, not direct bilateral procurement.
5. The country also has significant exports of petroleum fuels and medicines, but issuer allocation remains unknown.

- South Africa is a targeted Tier-2 country within the fixed cohort. Research-only 40/25/20/10/5 score NOT_COMPUTED because the full 63-country issuer and market panels are not complete/comparable.
- No normalized country rank, GCR composite, synchronized market event panel, H+1/H+3/H+5 predictive edge or stock signal is produced.

## 8. South Africa acceptance matrix
| Gate | Result |
|---|---|
| Existing combined workbook audit | PASS (reused) |
| Import paired rows | PASS 1,216/1,216; zero unmatched |
| Export paired rows | PASS 5,335/5,335; zero unmatched |
| Strict numeric HS8 | PARTIAL: 1,176/1,216 Import; 5,141/5,335 Export |
| Current raw workbook hashes | CAPTURED |
| FY2025-26 value totals | CAPTURED; provenance/vintage not independently accepted |
| DGCIS query/filter receipt | UNKNOWN |
| Authenticated extraction timestamp/timezone | UNKNOWN |
| Effective FY2025-26 mapping vintage | UNKNOWN |
| Issuer-country/product channels | VERIFIED: ADANIENT coal; MARUTI vehicles; MOIL manganese price channel |
| Exact issuer-to-HS8 shipment/value allocation | UNKNOWN |
| South Africa FULL_PASS / normalized GCR score | NOT_AUTHORIZED |
| Synchronized market panel / stock signal | NOT_PRODUCED |

## 9. Next priority
- Do not repeat South Africa pair QA or accepted national BOP/FX work. Reopen only on new raw files, source receipt/vintage, or company shipment/counterparty evidence.
- Next candidate: Thailand (THA), a fixed-63 member with existing C373 exception audit. Reuse that audit and do not rerun unchanged pair QA; proceed with a bounded value-side product screen and public listed-issuer bridge, preserving all existing quantity-only/description exceptions.
- If the next Library raw Value files conflict with C373 row counts, record the conflict and keep pair status open; do not promote to PASS.

## 10. Sources
- C374 fixed-63 combined workbook and country gate audit: docs/GCR_CONTINUATION374_RESEARCH_VERIFICATION75_PART1_FIXED63_COMBINED_WORKBOOK_AND_COUNTRY_GATE_AUDIT_20261203.md
- Adani Enterprises official NSE-filed prospectus: https://nsearchives.nseindia.com/content/equities/PD_ADANIENT_251124.pdf
- Maruti Suzuki FY2024-25 Annual Integrated Report: https://nsearchives.nseindia.com/corporate/MARUTIASHISH_05082025205113_STxIntimation_Notice_AR_05Aug2025.pdf
- Maruti Suzuki FY2025-26 NSE related-party filing: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_153870_28042026212750_iXBRL_WEB.html
- MOIL 26-Nov-2026 investor presentation: https://nsearchives.nseindia.com/corporate/MOIL_26112026121026_Letter_to_SE_Investor_meet_Presentation.pdf
- MOIL 26-Nov-2026 investor-call transcript: https://nsearchives.nseindia.com/corporate/MOIL_30112026153659_Letter_SE_Investor_meet_Transript.pdf

## 11. Protected invariants
₹0; official/free sources only; no paid APIs, external contact, confidential customs data, access-control bypass, fabricated values, timestamps, HS mappings or issuer allocation. Fixed 63-country cohort unchanged. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.
