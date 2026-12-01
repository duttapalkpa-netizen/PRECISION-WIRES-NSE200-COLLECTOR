# GCR Continuation 344 — Israel FY2025-26 Library HS8 Trade-to-India-Equity Addendum

Date: 2026-12-01 (Asia/Kolkata)
Project: PRECISION-WIRES V11.3 / Global Capital Rotation & Relative-Attraction Overlay
Status: LIBRARY PAIR QA PASS; AGGREGATE RECONCILIATION REVIEW; INDIA EQUITY TRANSMISSION PARTIAL; 1–5 SESSION EDGE UNKNOWN

## 1. Continuity preflight and duplicate gate
Fetched the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and India Market Transmission Country Priority Layer. Re-read the Library Mother File (Continuation 1–53) and C343 Nepal HS8 addendum. Existing accepted IMF BOP/IMF cohort, Brazil/BCB and Morocco/Nepal country work was not repeated. Nepal C343 remains retained; no reopening of its BOP route. Israel (ISR) selected as the next bounded country trade-to-equity task because the Library contains all four FY2025-26 direction/value/quantity workbooks.

## 2. Library files and byte-level QA
Files:
- ISRAEL_IMPORT_HS8_VALUE_2026-12-01.xlsx — 223,882 bytes; SHA-256 2fdf7db9ef03afe9ccc219478bdc23c671569230eeeec670d3a1d662b1a20cbb.
- ISRAEL_IMPORT_HS8_QUANTITY_2026-12-01.xlsx — 139,234 bytes; SHA-256 eb2d795be2b64a23da74313361a950828ade3616c9bdaa3844b951da766ab788.
- ISRAEL_EXPORT_HS8_VALUE_2026-12-01.xlsx — 531,610 bytes; SHA-256 95eb37402cb3af2270ecb19141fe9d084840bae46d71d040c3f2d11bdd568b42.
- ISRAEL_EXPORT_HS8_QUANTITY_2026-12-01.xlsx — 328,608 bytes; SHA-256 188574361ff0ae37a7ee612935966ff142270afa2275ee4d54571489a52b8807.

All four contain one Data sheet, country field exclusively ISRAEL, and FY2025-26 monthly fields (April 2025–March 2026).
IMPORT: 1,522 value rows and 1,522 quantity rows; HS-code sets exactly match (0 value-only, 0 quantity-only); no duplicate/null HS codes; 1,505 exact 8-digit codes and 17 non-8-digit codes; descriptions match 100%.
EXPORT: 3,609 value rows and 3,609 quantity rows; HS-code sets exactly match (0 value-only, 0 quantity-only); no duplicate/null HS codes; 3,483 exact 8-digit codes and 126 non-8-digit codes; descriptions match 100%.
Quantity unit QA: IMPORT has one whitespace-only unit; EXPORT has two whitespace-only units. Units are heterogeneous (KGS, NOS, MTR, SQM, CTM, KG, PRS, CRT, TON, CBM, LTR, THD, etc.). Never add quantities across unlike units. Value/quantity pair alignment PASS; strict HS8 filter must exclude non-8-digit codes from HS8-only analyses without deleting the source rows.

## 3. FY2025-26 trade value arithmetic (Library-derived)
Monthly USD value columns summed across HS rows:
- India imports from Israel: USD 1,666,237,895.
- India exports to Israel: USD 2,235,175,800.
- Two-way sum: USD 3,901,413,695.
- Derived merchandise surplus for India: USD 568,937,905.
These are calculations from the uploaded monthly HS8 value files, not independently certified official totals. The sum includes all source HS-code rows, including non-8-digit exceptions; do not label it strict-HS8 total.

Top-10 annual value concentration:
- Imports: USD 880,521,080 / 52.845% of Library import total. Largest lines: non-industrial rough diamonds HS71023100 USD351.988m; potassium chloride HS31042000 USD112.523m; worked diamonds HS71023910 USD110.608m; aluminium scrap HS76020010 USD66.203m; digital ICs HS85423100 USD64.016m; telecom apparatus HS85176290 USD62.590m.
- Exports: USD936,415,706 / 41.894% of Library export total. Largest lines: worked diamonds HS71023910 USD550.712m; parts HS85299090 USD82.582m; ceramic tiles HS69072100 USD65.813m; non-industrial diamonds HS71049120 USD39.446m; electronics HS85437099 USD38.724m; telecom conductors HS85444299 USD36.994m; parboiled and basmati rice HS10063012/10063092 USD65.877m combined.
- Directional exposure: India's imports from Israel are led by diamonds, potash fertilizer, electronics/telecom, machinery and chemicals; India's exports to Israel are led by worked diamonds, electronics/parts, ceramics, telecom conductors, rice, apparel and chemicals. These are trade categories, not issuer revenue attribution.

## 4. External official cross-check and reconciliation
- PIB, Ministry of Commerce & Industry, 24-Jul-2026: FY2025-26 total India–Israel merchandise trade USD3.93bn; second FTA negotiation round held 20–23 July 2026. Source: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2288849
- IBEF October-2026 reports exports USD2.23bn across 3,609 commodities and imports USD1.68bn across 1,548 commodities; major export categories gems/jewellery, engineering and electronics; major imports pearls/stones, electronics, machinery, fertilizers and chemicals. Source: https://www.ibef.org/indian-exports/india-israel-trade
- Library totals (USD3.901414bn) are USD28.586m below PIB's rounded USD3.93bn headline. IBEF's rounded direction totals align approximately with Library totals. Difference remains REVIEW: no source extraction URL, filter receipt, retrieval timestamp, or source-vintage/mapping workbook hash was included with the Library workbooks. Do not overwrite source totals or force reconciliation.
- PIB first FTA round 23–26 February 2026 covered goods/services, rules of origin, SPS/TBT, customs, IP and digital trade: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2232335
- India–Israel joint statement 26-Feb-2026 elevated relationship to Special Strategic Partnership and identified AI, cyber, agriculture, water, health, entrepreneurship and defence cooperation: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2233228
- Embassy of India Tel Aviv reports revised agricultural cooperation agreement (April 2025), 43 Centres of Excellence approved and 35 functional; sixth work plan 2024–26: https://www.indembassyisrael.gov.in/pages?id=nel5a&subid=7ax9b

## 5. GCR 40/25/20/10/5 assessment (qualitative only)
- 40% trade scale: FY26 two-way merchandise trade ~USD3.90bn in Library; official PIB headline USD3.93bn. Significant but small relative to India's total trade; reconcile exact total before using as scale benchmark.
- 25% strategic importance: diamond supply/trading, potash/fertilizer, electronics/telecom, machinery, chemicals, medical/optical equipment and strategic technology/agriculture/cyber cooperation.
- 20% issuer-sector transmission: plausible Indian listed-sector channels include gems/jewellery and diamond processors/traders; electronics/telecom components and equipment; fertilizer/chemicals; engineering/machinery; ceramics/tiles; pharma/medical devices; rice/food; apparel/textiles. No issuer-level shipment counterparties or financial materiality established; do not assign a named NSE company exposure solely from HS code.
- 10% shock/policy: FTA negotiation progress and terms, rules of origin, tariff schedules, SPS/TBT, customs/IP/digital trade; regional security and freight/insurance disruptions; potash/fertilizer prices and diamond-cycle demand.
- 5% timeliness/source quality: new FY26 monthly paired value/quantity files and raw hashes; exact pair QA PASS, but 17/126 non8-digit rows, whitespace units, missing source URL/filter/extraction receipt/mapping vintage and USD28.586m headline discrepancy keep this PARTIAL.
No normalized composite score is calculated; country impact remains NOT_RANKED until comparable normalized cohort data and matched market response exist.

## 6. India equity transmission and acceptance boundary
No synchronized NSE daily stock/sector price-volume, sector relative strength, India VIX, USD/INR, FPI/DII final daily flows, diamond/potash/electronics benchmarks, event-time join, confounder controls, matured H+3 observations or cost-aware replay were captured in this bounded addendum. Issuer mapping from HS8 rows is not possible without shipment-level importer/exporter identifiers and audited annual-report materiality.
- Library pair QA: PASS.
- HS8-only dataset cleanliness: PARTIAL (non8 codes retained and explicitly excluded from strict HS8 calculations).
- FY26 aggregate reconciliation: REVIEW.
- Issuer-level transmission: PARTIAL / NOT_ESTABLISHED.
- Country-to-NSE event impact: UNKNOWN / NOT_RANKED.
- 1–5 trading-session edge and stock picks: UNKNOWN; no BUY/SELL/target or recommendation.
- Macro-Geo P0 remains 6/8; strict hard gate remains BLOCKED; candidate_release_allowed=false.

## 7. Next bounded actions
1. Recover original TIA/DGCIS source URL, selected period, country/direction filters, export timestamp, mapping workbook and hash.
2. Reconcile USD28.586m difference against PIB/DGCIS exact FY26 table without overwriting Library raw totals.
3. Obtain issuer/consignee-level evidence before assigning listed-company revenue exposure to HS8 categories.
4. Capture dated official FTA/tariff, rules-of-origin, SPS/TBT, freight/security and potash/diamond/electronics benchmark changes.
5. Build synchronized NSE/sector/FX/VIX/final FPI-DII event panel only after upstream data-rights and source-completeness gates pass.
6. Preserve the fixed 63-country cohort; no IMF cohort rebuild or country BOP promotion.
No workflow dispatch, NSE automated acquisition, production integration, selector/ranking/weight change or trade rule change. ₹0 spend; free official sources only.
