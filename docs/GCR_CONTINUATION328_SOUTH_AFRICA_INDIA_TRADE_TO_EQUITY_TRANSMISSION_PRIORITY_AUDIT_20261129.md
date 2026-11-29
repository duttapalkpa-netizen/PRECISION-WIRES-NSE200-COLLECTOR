# GCR Continuation 328 — South Africa India Trade-to-Equity Transmission Priority Audit
Date: 29-Nov-2026 (Asia/Kolkata)
Scope: Research-only India trade exposure and Indian listed-sector transmission overlay. Fixed Q2-2026 63-country cohort remains immutable.

## 1. Preflight and task selection
- Re-read the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, fixed 63-country matrix, India Trade Exposure Priority Overlay, Library Mother File 1–53 and controlling ZAF national BOP reports C215/C215A/C217–C219/C255/C298.
- C327 Thailand and C323–C326 China/Saudi Arabia/Indonesia/Malaysia overlays were reused; no repeated work.
- Tier-0/Tier-1 countries still absent from the fixed 63-country cohort remain separate watchlist entries. Matrix inspection found ZAF is in-cohort, Tier-2/targeted relevance, DATA_CAPTURED, asset REVIEW, liability PASS, vintage PENDING, FULL_PASS=NO, aggregate NOT_AUTHORIZED.
- Existing ZAF work: SARB EXCX135D route/coverage and BOP FX methodology boundary are already exhausted at the documented access boundary; no repeat API/date-format probes, no IMF GET, no repeated PDF extraction or quarterly FX arithmetic.
- Selected only a distinct unfinished workstream: India–South Africa bilateral trade-to-sector transmission overlay. No matrix status change.

## 2. Bilateral trade — source vintages kept separate
### Government of India High Commission, Pretoria (official)
The High Commission page attributes figures to Ministry of Commerce & Industry:
- FY2024-25: exports USD7,461.81m; imports USD10,548.61m; total USD18,010.42m.
- FY2025-26 April–January 2026: exports USD5,838.84m; imports USD7,184.63m; total USD13,023.40m.
- The April–January 2026 figure is a 10-month partial-year observation, not a full FY total and not comparable as a final annual value without a like-for-like period.
Official page: https://www.hcipretoria.gov.in/page.php?id=india-south-africa-relations

### IBEF secondary country profile
- IBEF's India–South Africa page (last updated April 2026) states approximate FY26 bilateral trade USD15.56bn, exports around USD7.00bn and imports around USD8.56bn.
- It also lists major commodity categories and values. However, the same page's text labels commodity counts as FY26 while specifying “till November 2025”; this timing ambiguity is retained. The IBEF values are not merged with the High Commission's April–January official table.
- Therefore, two different scope/vintage presentations coexist: High Commission 10-month official series USD13.0234bn; IBEF approximate FY26 profile USD15.56bn. No reconciliation or extrapolation is attempted.
IBEF: https://www.ibef.org/indian-exports/india-south-africa-trade

## 3. Main bilateral commodity channels — IBEF profile, timing caveat applies
### Indian exports to South Africa
- Engineering goods: USD2.90bn.
- Petroleum products: USD1.91bn.
- Drugs and pharmaceuticals: USD751.17m.
- Organic/inorganic chemicals: USD343.22m.
- Plastics/linoleum: USD171.30m.
- Readymade garments: USD93.15m; rice USD87.34m; electronic goods USD81.32m; cotton textiles USD79.53m.
### Indian imports from South Africa
- Gold: USD3.09bn.
- Coal, coke and briquettes: USD2.86bn.
- Metalliferous ores and other minerals: USD815.27m.
- Pearls/precious and semi-precious stones: USD443.00m.
- Pulp/wastepaper: USD415.48m.
- Non-ferrous metals: USD232.51m; iron/steel USD109.11m; organic/inorganic chemicals USD108.38m; fruits/vegetables USD101.51m.
These are the IBEF page's profile values, not a newly captured raw DGCIS HS8 export. Do not use them for point-in-time event studies until original monthly HS-level data and release vintage are obtained from the Department of Commerce TIA/DGCIS interface.

## 4. Indian listed-sector transmission hypotheses
| Trade channel | Potential Indian sector mapping | Transmission hypothesis |
|---|---|---|
| Gold / precious stones | Bullion, gems & jewellery, refiners, jewellery exporters | Import cost, inventory valuation, working capital and export demand; gold price can dominate bilateral volume |
| Coal / coke | Power, cement, steel, logistics, mining | Fuel availability, landed cost, freight and input-margin effects |
| Metalliferous ores / manganese / copper | Steel, ferro-alloys, copper, cables, mining and capital goods | Ore/metal supply, smelting cost and downstream metal margins |
| Engineering goods / vehicles & components | Capital goods, industrial engineering, auto OEMs/components | Export demand, order book and regional competition |
| Petroleum products | Refiners, OMCs, oil marketing, petrochemicals | Export realization, refining margins and crude/product spreads |
| Pharma / chemicals / plastics | Pharma exporters, specialty chemicals, polymers | Market access, regulatory approvals, demand and feedstock costs |
| Pulp / paper / agriculture | Paper & packaging, food processing, rice exporters | Input availability, commodity prices and export realization |

The mapping is conditional. A country's aggregate trade does not identify listed-company revenue exposure or direction of earnings.

## 5. Strategic and event context
- India–South Africa Critical Minerals Symposium was held 17-Mar-2026 at the University of Pretoria with mining companies, industry experts and Indian IIT participants. This is evidence of sectoral cooperation discussion, not proof of a signed offtake, supply contract, company order or near-term price catalyst.
- The RBI's 31-Jul-2026 Table 116 shows India's FY2025-26 total imports by commodity for broad categories: metalliferous ores and other minerals ₹124,986 crore; coal/coke/briquettes ₹246,304 crore; petroleum/crude/products ₹1,533,367 crore; fertilizers ₹145,237 crore; these are all-country totals, not South Africa-specific exposures. They establish macro input importance only, not country contribution or issuer impact.
- Department of Commerce TIA identifies DGCIS as the source and HS8 commodity coverage; its page describes YTD as April–September for FY and Jan–September for CY in the current data note. Use the extraction interface for exact country/HS/month rows before factor construction.

## 6. GCR decision and open evidence
- ZAF merits a targeted country-sector watch because of material gold, coal, mineral/metal and engineering channels.
- No original DGCIS raw country/HS8 monthly export, source bytes, byte count or SHA-256 were captured in this continuation. Trade commodity map remains secondary-profile evidence plus official bilateral aggregate snapshots.
- No named listed issuer has been linked to a verified South African revenue/sourcing share, dated company-specific catalyst, current NSE price-volume/sector relative-strength confirmation and FII/DII context.
- No 1–5 session stock pick, BUY/SELL call, factor admission or predictive edge is authorized.
- National BOP unchanged: asset REVIEW; liability PASS; vintage PENDING; FULL_PASS=NO; aggregate NOT_AUTHORIZED. C298/C255 boundaries remain closed unless a complete supported official Q2 daily FX payload and explicit SARB BOP conversion method become available.
- Next action: continue with the next in-cohort country only after a new matrix + priority overlay + route-history preflight. ZAF trade overlay reopens only on a new dated official DGCIS HS-level capture or issuer filing plus synchronized NSE evidence.

## 7. Sources
1. High Commission of India, Pretoria — India–South Africa Relations / Commercial & Economic Relations: https://www.hcipretoria.gov.in/page.php?id=india-south-africa-relations
2. IBEF — India South Africa Trade (last updated Apr-2026): https://www.ibef.org/indian-exports/india-south-africa-trade
3. Department of Commerce, Trade Intelligence and Analytics / DGCIS: https://trade-analytics.commerce.gov.in/public/indiaTrade
4. Economic Survey 2025-26 Statistical Appendix, Table 6.4(A), imports from regions/countries: https://www.indiabudget.gov.in/economicsurvey/doc/stat/tab6.4a.pdf
5. RBI Table 116, Imports of Major Commodities — Rupees, 31-Jul-2026: https://www.rbi.org.in/scripts/PublicationsView.aspx?id=23941
6. Library Mother File 1–53; ZAF C215/C215A/C217–C219/C255/C298; C323–C327 overlays.

## 8. Invariants
₹0; free official/public sources only; no paid API, external contact, synthetic data, inferred timestamps or proxy substitution. UNKNOWN is neither PASS nor FAIL. Fixed 63-country cohort/denominator unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56 Steps × 12 Filters), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, selector change or production integration.
