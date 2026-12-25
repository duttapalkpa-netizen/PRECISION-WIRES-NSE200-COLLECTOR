# GCR Continuation 459 — Research Verification 83 Part 3: Peru standardized country-product-issuer bridge and first 63-country copper cluster
Date: 2026-12-06 (Asia/Kolkata)
Scope: Fixed-63 standardized comparison work; active upstream PER country gate. FY2025-26 Library India-side trade datasets, existing accepted QA, official company disclosures and public trade corroboration. Research-only, ₹0.

## Executive decision
This continuation completes a bounded standardized Peru country-product profile and adds Peru to the first comparable cross-country copper-concentrate cluster. It does NOT complete the 63-country matrix. The fixed-63 inventory still has 63 countries, with 23 PATH_CHECKED only, 35 FILES_FOUND statuses and 5 exception-audited statuses. Only a subset has accepted comparable value/quantity/mapping/issuer evidence. No country ranking, composite score or stock signal is authorized.

**Peru's most important bilateral import product by value is unwrought gold (HS71081290), USD7,920.946m / 89.30% of Peru-origin import basket. Copper ores/concentrates HS26030000 are USD720.593m / 8.12%.** For strategic Indian industrial supply-chain relevance, copper is the key product-issuer channel, while gold is the dominant bilateral-value exposure but has no named listed Indian importer/issuer attribution in the inspected evidence.

## 1. Mandatory continuity preflight
Re-read current:
- Master Continuity & Acceptance Ledger (pre-update blob 96f325bddae590255752e421e7ff1508f71a12fe)
- GCR Master Priority Queue (pre-update blob 5e6d02dd4b562975c6aa7da5344bea4cc9c1d286)
- Historical Task Registry (pre-update blob a532e4fec01402a7019e5782f6df810156c2c943)
- Fixed-63 inventory (pre-update blob 4a4794ec2c36a0d26fd37d7b1671b37445c5ab52)
- C425/C457/C458 Chile reports and Peru C353/C363/C434/C435/C437/C438/C444/V3 artifacts.
- PASS work reused: Peru FY25-26 raw value/quantity row-sequence QA and C363 existing pair QA; Chile C425 pair QA and C457/C458 issuer work; no reruns.
- Upstream priority remains PER. No country switch.

## 2. Fixed-63 inventory snapshot
Current inventory has 63 country rows:
- 23 PATH_CHECKED only
- 35 FILES_FOUND* status rows (various pairing/coverage/materiality/provenance states)
- 5 exception-audited states (partial/value/version/coverage blockers)
These are inventory states, not acceptance counts. Do not interpret FILES_FOUND or PATH_CHECKED as PASS. Fixed cohort and denominator remain 63.

## 3. Peru bilateral trade profile — Library India-side data, FY2025-26
Source workbook: PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx.
- Imports from Peru: USD 8,870,464,667 (INR 790,622,741,238).
- Exports to Peru: USD 1,149,132,060 (INR 101,597,214,429).
- Derived bilateral deficit: USD 7,721,332,607.
- India-side source Value/Quantity row sequence exact: Import 154/154; Export 2,646/2,646. No duplicate HS keys in either Value or Quantity source.
- Import mapping: 154 joins; 140 original strict 8-digit codes + 14 verified leading-zero restorations; 17 description mismatches; 1 unit mismatch; 1 mapping unit missing. Status PARTIAL_PASS.
- Export mapping: 2,645 joins; 2,623 original strict 8-digit codes + 22 verified leading-zero restorations; 1 unresolved 7-digit code; 265 description mismatches; 28 unit mismatches; 3 mapping units missing. Status PARTIAL_PASS.
- Quantity values remain row-level by native units; no KGS/NOS/SQM aggregation.
- The FY25-26 mapping workbook is identified and hashed in the Library evidence. Authenticated original TIA/DGCIS user filter receipt, extraction timestamp/timezone and effective mapping vintage are still missing.
- FY26-27 April–September Peru files exist (C353/C363/C435 series) but only 6/12 months; mapping/effective vintage and source descriptions for 14 affected exception rows remain blocked. Do not mix FY26-27 partial values with FY25-26 full-year values.

### 3.1 Peru import leaders
| Product | HS8 | USD | Share |
|---|---:|---:|---:|
| Unwrought gold | 71081290 | 7,920,945,963 | 89.2957% |
| Copper ores & concentrates | 26030000 | 720,592,696 | 8.1235% |
| Primary tin forms | 80011090 | 64,784,327 | 0.7303% |
| Semi-manufactured silver, other | 71069229 | 37,617,773 | 0.4241% |
| Silver ≥99.9% | 71069221 | 34,127,715 | 0.3847% |
| Fresh cranberries/bilberries/Vaccinium | 08104000 source row | 14,633,292 | 0.1650% |
| Aluminium scrap | 76020010 | 12,548,586 | 0.1415% |
| Copper scrap | 74040012 | 8,406,696 | 0.0948% |
HS literal source values and leading-zero normalization rules are preserved in the V3 workbook; the above table displays the mapped/normalized code where verified.

### 3.2 Peru export leaders
| Product | HS8 | USD | Share |
|---|---:|---:|---:|
| Passenger cars 1000–1500cc | 87032291 | 125,395,675 | 10.9122% |
| Motorcycles 75–250cc | 87112029 | 69,730,502 | 6.0681% |
| Cotton yarn (grey) | 52052310 | 66,859,199 | 5.8182% |
| Three-wheelers ≤1000cc | 87032120 | 59,761,418 | 5.2006% |
| Cotton yarn (grey) | 52052210 | 51,657,126 | 4.4953% |
| Coir pith | 53050040 | 48,191,507 | 4.1937% |
| Passenger cars ≤1000cc | 87032191 | 43,308,843 | 3.7688% |
| Retail medicines | 30049099 | 43,041,082 | 3.7455% |
| Passenger cars 1500–3000cc | 87032391 | 22,214,775 | 1.9332% |
| Cotton yarn (other) | 52052690 | 21,016,038 | 1.8289% |

## 4. Standardized Peru country-product-to-issuer bridge
### A. Import-side materiality
| Product | Indian listed issuer / sector | Evidence grade | Decision |
|---|---|---|---|
| Gold HS71081290 | Titan, Kalyan Jewellers, Senco Gold | INDIRECT / LOW | Large origin flow; no Peru-specific supplier, importer, procurement share or company revenue exposure established. Sector watch only; no stock assignment. |
| Copper HS26030000 | Hindalco Industries (NSE HINDALCO) | DIRECT COUNTRY-ORIGIN / MEDIUM | Hindalco Copper Supply Chain Due Diligence Report (Aug 2024–Sep 2025) explicitly lists Peru among copper sourcing countries. It does not publish Peru tonnes, supplier, purchase value or issuer share. |
| Copper HS26030000 | Adani Enterprises / Kutch Copper (NSE ADANIENT) | STRATEGIC / EARLY-STAGE; not shipment-attributed | Reuters 1-Mar-2024 reported KCL planned to source concentrate from Peru, Chile, Australia and other suppliers. Reuters 5-Dec-2025 reported Adani and Hindalco were at an early stage exploring Peru copper investments. These do not establish Peru-origin current KCL shipments, executed mine assets or contract allocation. |
| Copper HS26030000 | Hindustan Copper (NSE HINDCOPPER) | SECTOR BENCHMARK / NOT DIRECT | No Peru-specific shipment, contract or procurement evidence found in this bounded review. |
| Tin, silver, scrap, zinc/lead/cadmium | Unassigned listed end-users | UNKNOWN / LOW | Product flows exist; no named Indian listed importer and materiality verified. |

### B. Export-side opportunity
- India exports to Peru include passenger vehicles, motorcycles/three-wheelers, cotton/polyester yarn, medicines, tyres, pipes and engineering goods. The Embassy of India, Lima, independently lists these as main export groups.
- HS8 leaders identify automotive and textiles as meaningful export baskets. Bajaj Auto, TVS Motor and other vehicle makers may be sector candidates, but the country-level bilateral dataset does not identify exporter names or issuer allocation. Do not claim direct Peru revenue exposure.
- Pharma and tyre/industrial issuers similarly remain sector candidates until company filings, distributor disclosures or shipment-level evidence identify Peru-specific sales.

## 5. First common cross-country copper-concentrate cluster (CY2025, WITS/UN Comtrade)
For a consistent HS6 comparison (HS260300; CY2025; India reporter imports), WITS reports India's total copper ores/concentrates imports at USD5,264.643m and 1,435.56m kg. Major origins:
| Origin country | India imports USD m | Share of world value |
|---|---:|---:|
| Chile | 1,749.085 | 33.23% |
| Australia | 928.547 | 17.64% |
| Peru | 668.599 | 12.70% |
| Indonesia | 399.085 | 7.58% |
| Canada | 242.925 | 4.61% |
| Tanzania | 228.656 | 4.34% |
| Mexico | 227.827 | 4.33% |
| Papua New Guinea | 198.340 | 3.77% |
| Brazil | 189.228 | 3.59% |
| DR Congo | 152.102 | 2.89% |
| Philippines | 110.054 | 2.09% |
| Panama | 90.568 | 1.72% |
| Namibia | 37.792 | 0.72% |
This is a first common-product cluster, not a complete 63-country matrix. Values are CY2025 HS6 and must not be mixed with FY2025-26 HS8 country workbooks. WITS partner-reported Peru exports to India HS260300 are USD677.119m / 238.973m kg; India reporter mirror import values are USD668.599m / 230.612m kg. The discrepancy is retained as mirror-trade/reporter/valuation variance, not silently reconciled.

### 5.1 Strategic interpretation
- Chile is the largest listed origin in this CY2025 Indian copper-concentrate import comparison; Peru is third and accounts for 12.70% by value / 16.06% by quantity.
- Hindalco's official sourcing disclosure names Peru and Chile as sourcing countries. Its public disclosure does not give country-level tonnes/value.
- Codelco→Kutch Copper direct Chile supply is established in C425/C457/C458. KCL planned Peru sourcing was reported in 2024 press, but no Peru-specific actual contract or import allocation is established.
- Peru and Chile are therefore strategically important copper-origin countries, but issuer-specific procurement shares and earnings sensitivities remain UNKNOWN.
- This is a supply-chain resilience and strategic-input signal, not evidence of near-term equity outperformance.

## 6. Peru classification and provenance blockers
- India-side ITCHS HS8 and Peru national 10-digit NANDINA are different classification structures. Existing prefix intersections are diagnostic only; they are NOT a certified concordance.
- Peru 2022 tariff crosswalk: 8,017 valid 10-digit codes; 7,672 unique 8-digit parents; 206 parents have multiple children; maximum 22 children under one parent. This describes Peru tariff structure, not an India ITCHS↔Peru NANDINA certified concordance.
- C438 reviewed 14 FY26-27 exception rows (5 import, 9 export); all 14 source descriptions blank; 0/14 item identities certified; parent PER remains BLOCKED / NOT_ACCEPTED.
- No source receipt, filter capture, authenticated timestamp/timezone or current FY26-27 mapping vintage was recovered in this continuation.
- Official TIA normal interactive extraction requires user-side CAPTCHA/manual action. No bypass, scraping or automation attempted.
- FY25-26 annual value/quantity data can support a descriptive Peru profile, but the source-provenance and mapping gates prevent FULL_PASS or aggregate scoring.

## 7. Fixed-63 matrix acceptance status
Inventory correction: before C459 the Peru row was stale as PATH_CHECKED despite the four FY25-26 and four FY26-27 files being present and accepted pair QA already recorded. It is now FILES_FOUND_PAIRING_PASS_MATERIALITY_PARTIAL_PROVENANCE_OPEN. Post-update inventory: 22 PATH_CHECKED, 36 FILES_FOUND* rows, 5 exception-audited rows (63 total). This is an inventory classification correction only, not country acceptance.

This Part 3 contributes:
- Peru FY25-26 country-product profile: descriptive / PARTIAL_PASS.
- Peru copper issuer bridge: HINDALCO country-of-origin sourcing VERIFIED; materiality UNKNOWN. ADANIENT planned sourcing/early-stage exploration only; actual Peru shipment UNKNOWN.
- Peru gold issuer bridge: sector watch only; direct issuer link UNKNOWN.
- Cross-country copper HS6 cluster: 12 major partner origins ranked descriptively for CY2025.
- Full 63-country comparable Top-HS8 matrix: NOT_CERTIFIED.
- Full 63-country 40/25/20/10/5 composite and rank: NOT_COMPUTED.
- Synchronized macro/sector/stock market response and matured outcomes: NOT_CAPTURED.
- No GCR country score, stock selection, buy/sell recommendation or forecast.

## 8. Next unfinished actions
1. Keep PER active priority. Obtain user-side official TIA FY25-26 query/filter receipts, export timestamps/timezone, monthly Value/Quantity extracts (Import and Export separately) and mapping workbook version; no CAPTCHA bypass.
2. Recover missing FY25-26 March Export and complete monthly Import Value/Quantity payloads if not already present in the official raw source history; reconcile against current annual workbook only after same-period provenance is established.
3. Recover official FY26-27 mapping effective date/version and resolve the 14 blank-description exceptions only from product specifications/invoices or authoritative classification evidence.
4. Obtain issuer-level Peru-origin copper procurement tonnes/value/supplier share from Hindalco, Adani/KCL public filings; keep media-reported exploration separate from executed supply.
5. Continue fixed-63 standardized product-cluster work using common HS vintage and period, prioritizing copper, gold, crude/energy, fertilizers, critical minerals and industrial inputs; no rank until denominator and acceptance criteria comparable.
6. After trade + issuer gates, collect synchronized market outcomes and matured windows; no current trade signal.

## 9. Sources
- User Library: PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx (raw files, V3 mapping QA, top products, issuer bridge).
- User Library: PERU_NANDINA_10D_TO_8D_CROSSWALK_AND_FY2025-26_MAPPING_QA.xlsx.
- User Library: PERU_C438_OFFICIAL_EVIDENCE_GAP_AND_PRODUCT_LEVEL_RECOVERY_AUDIT.xlsx.
- User Library: Peru_India_Stock_Market_Impact_Matrix_FY2025-26.xlsx.
- Embassy of India, Lima — India–Peru trade profile: https://eoilima.gov.in/page/india-peru/
- DGCIS/TIA official portal: https://trade-analytics.commerce.gov.in/public/
- WITS/UN Comtrade India imports HS260300 by partner, CY2025: https://wits.worldbank.org/trade/comtrade/en/country/IND/year/2025/tradeflow/Imports/partner/ALL/product/260300
- WITS/UN Comtrade Peru exports HS260300 by partner, CY2025: https://wits.worldbank.org/trade/comtrade/en/country/PER/year/2025/tradeflow/Exports/partner/ALL/product/260300
- Hindalco Supply Chain Due Diligence Report (Aug 2024–Sep 2025): https://www.hindalco.com/Upload/PDF/supply-due-diligence-report-hindalco-copper-operations-2025.pdf
- Reuters, 1-Mar-2024 KCL sourcing plans: https://www.reuters.com/markets/commodities/adanis-12-billion-copper-smelter-import-concentrates-peru-chile-australia-2024-03-01/
- Reuters, 5-Dec-2025 Adani/Hindalco early-stage Peru copper investment: https://www.reuters.com/world/india/indias-adani-hindalco-seek-peru-copper-assets-demand-surges-2025-12-05/
- DGCI&S Peru country profile FY2024-25: https://www.itj.dgciskol.gov.in/vpGx15PUrQZxxsdK7MSxIDA53XIGVOOPQv179T99.pdf

## 10. Invariants
₹0; official/free sources only; no external contact or paid source. Fixed 63-country cohort unchanged. PER remains active highest-priority country; no unsupported country switch. UNKNOWN neither PASS nor FAIL. V11.3 Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, code change, PR merge, production integration or stock signal.
