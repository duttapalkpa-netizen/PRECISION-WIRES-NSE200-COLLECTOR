# GCR — India Trade Exposure & Indian Equity Market Country Priority Overlay
Date: 29-Nov-2026 (Asia/Kolkata)
Decision: USER-DIRECTED HIGHEST RESEARCH PRIORITY — India trade-linked countries and channels
Scope: Research-priority overlay only; fixed Q2-2026 63-country national validation cohort remains immutable.

## 1. User directive
The user directs that countries with large India export/import relationships and material influence on Indian equities receive the highest research priority, rather than giving Georgia disproportionate attention solely because its Q3 release date is near. Treat India trade exposure and market transmission relevance as a first-class GCR research-priority lens.

Interpretation: "100% importance" means highest priority in the research queue and coverage effort. It does NOT mean assigning a 100% numeric weight to trade in the GCR model, nor does it authorize changing production selector/ranking/engine weights.

## 2. Official baseline evidence — FY 2025-26
The Government of India's Department of Commerce Trade Intelligence and Analytics portal displays FY 2025-26 partner-country export/import values sourced to DGCIS. The portal currently labels the country figures as FY 2025-26 YTD in its note; the displayed values are recorded here as the portal snapshot, not silently treated as final audited full-year totals.

| Country | India exports (US$bn) | India imports (US$bn) | Combined trade (US$bn) |
|---|---:|---:|---:|
| China | 19.47 | 131.63 | 151.10 |
| United States | 87.32 | 53.49 | 140.81 |
| United Arab Emirates | 37.36 | 63.89 | 101.25 |
| Russia | 4.49 | 55.37 | 59.86 |
| Saudi Arabia | 10.28 | 30.79 | 41.07 |
| Singapore | 11.86 | 24.24 | 36.10 |
| Hong Kong | 8.08 | 24.33 | 32.41 |
| Germany | 11.53 | 19.51 | 31.04 |
| Iraq | 2.96 | 24.56 | 27.52 |
| Japan | 6.04 | 21.44 | 27.48 |
| South Korea | 6.01 | 21.35 | 27.36 |
| Switzerland | 1.21 | 24.28 | 25.49 |

Source: Department of Commerce, Trade Intelligence and Analytics portal, FY 2025-26 partner snapshot, DGCIS source. Official portal: https://trade-analytics.commerce.gov.in/public
The portal also identifies top export destinations (USA, UAE, China, Netherlands, UK) and top import sources (China, UAE, Russia, USA, Saudi Arabia); top import commodities include petroleum/crude/products, gold and electronic goods. Values and growth rates are vintage-sensitive and must be refreshed from the portal before any dated signal calculation.

RBI Annual Report 2025-26 separately states petroleum, crude and products represented 22.4% of merchandise imports; it reports a major trade reconfiguration with China becoming India's largest trading partner in 2025-26, and notes the increased shares of Saudi Arabia, UAE and US in crude imports as Russia and Iraq shares declined. This is a macro/commodity channel, not a direct equity-return claim.

## 3. Priority tiers for GCR research queue
### Tier 0 — immediate highest priority
1. China — largest combined trade exposure in the current portal snapshot; electronics, machinery and industrial input supply-chain transmission; import dependence and trade deficit channel.
2. United States — largest export market; tariff/access risk, pharmaceuticals, engineering/electronics, IT/services and global risk-appetite transmission.
3. United Arab Emirates — very large two-way trade; energy, gold, logistics, gems/jewellery, trade finance and Gulf demand channels.
4. Russia — high import exposure; crude/energy, fertilizer and commodity pricing/payment/logistics channels.
5. Saudi Arabia — crude/energy and Gulf demand/financial conditions; material bilateral trade.
6. Iraq — highly import-weighted energy exposure; crude price/volume and supply disruption channel.

### Tier 1 — high priority
7. Singapore — regional finance, trade/logistics, electronics and capital-market hub; material two-way trade.
8. Hong Kong — electronics/financial intermediation and China-linked supply chain; material import exposure.
9. Germany — engineering, machinery, chemicals, autos and export demand.
10. Japan — machinery, electronics, autos, capital goods and supply chains.
11. South Korea — electronics, semiconductors, machinery, steel and industrial inputs.
12. Switzerland — high import value, including precious metals and other high-value goods; distinguish gold/commodity effects from productive supply-chain effects.
13. Indonesia — coal, palm oil and industrial commodity inputs.
14. Netherlands — major export destination and European distribution/re-export hub.
15. United Kingdom — export market, financial conditions, services and trade-policy channel.
16. Qatar and Kuwait — energy/LNG and Gulf risk/price transmission.
17. Taiwan — semiconductor/electronics supply-chain relevance; trade amount is not the only priority criterion.

### Tier 2 — targeted sector / regional relevance
Bangladesh, Nepal, Australia, Vietnam, Malaysia, Thailand, Oman, South Africa, Brazil, and other fixed-cohort countries should be prioritized when their commodity, export-sector, logistics, regional-demand or supply-chain link is evidenced. Do not rank them solely by headline trade total.

## 4. Market transmission framework — keep channels separate
For every country and each material update, capture:
- Bilateral exports and imports (USD value, quantity where available, product/HS code, month/FY, source vintage).
- Commodity exposure: crude, petroleum products, LNG/gas, coal, gold, fertilizers, metals, electronics and other critical inputs.
- Indian sector mapping: upstream oil & gas, OMCs, paints/chemicals, aviation, tyres, logistics, metals, gems/jewellery, electronics/EMS, auto/auto-components, capital goods, pharma, textiles, IT/services and exporters.
- Transmission direction and lag: input-cost/margin, export-demand/revenue, supply disruption/inventory, INR/current-account/inflation, tariffs/sanctions/freight/insurance, and global risk appetite.
- Market confirmation: sector relative strength, stock earnings/order-book exposure, price/volume and FII/DII flows; trade data alone never generates a buy/sell signal.
- Event time and information vintage: publication timestamp vs observation period must remain distinct; avoid look-ahead bias.

Do not conflate goods trade with services trade, portfolio flows, FDI, BOP portfolio assets/liabilities, IIP stocks or national dual-leg validation. Trade exposure is an independent macro/sector transmission overlay and cannot substitute for GCR's separate portfolio asset/liability evidence.

## 5. Scoring / priority policy (research-only proposal)
Use a transparent country research-priority score, not a production signal:
- 40% bilateral trade scale (exports + imports; normalized within the selected comparison universe).
- 25% strategic commodity/input criticality (crude/energy, electronics, gold, fertilizers, metals, etc.).
- 20% Indian listed-sector earnings/supply-chain transmission evidence.
- 10% volatility/geopolitical/tariff/logistics shock relevance.
- 5% data timeliness, source quality and usable vintage.
Publish raw component values and UNKNOWN when unavailable. These are proposed research-queue weights only; do not write them into Production Selector, RANKING_SCORE, CORE-672 filters or Engine A–E weights without separate validation and explicit approval.

## 6. Interaction with existing fixed 63-country GCR cohort
- The immutable 63-country Q2-2026 cohort, its denominator, membership and archived IMF rows do not change.
- Add this India Trade Exposure overlay as a separate priority lens. Where a Tier 0/Tier 1 country is in the fixed cohort, advance its unfinished eligible national-source validation ahead of low-exposure countries, subject to prior PASS/route-history checks.
- Where a Tier 0/Tier 1 country is outside the fixed cohort, track it in a separate India Trade & Equity Transmission watchlist; do not insert it into the 63-country cohort or alter the cohort denominator.
- Keep the scheduled GEO 30-Nov-2026 publication trigger as a time-bound pending check, but do not let it outrank a newly available, high-impact India trade-country task merely because of calendar proximity. Revisit GEO only when the official release is actually published and accessible; do not repeat C261/C294 pre-release work.
- Existing accepted country PASS results remain closed; no duplicate source routes, IMF re-query or cohort rebuild.

## 7. Acceptance and guardrails
Status: USER PRIORITY DIRECTIVE RECORDED; official baseline country ranking sourced; implementation in production NOT_AUTHORIZED / NOT_DONE.
No claim that trade ranking predicts next-day NIFTY/SENSEX direction. Validate each transmission against timestamped market/sector/stock evidence and matured outcomes.
₹0; official/free sources only; no paid APIs; no synthetic data; no external contact.
Preserve Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0. UNKNOWN is neither PASS nor FAIL.
