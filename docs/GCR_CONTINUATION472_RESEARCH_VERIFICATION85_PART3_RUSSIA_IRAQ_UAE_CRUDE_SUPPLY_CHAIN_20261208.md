# Research Verification 85 — Part 3 / GCR Continuation 472
Date: 2026-12-08 (Asia/Kolkata)
Scope: Russia, Iraq and UAE — Trade → Commodity → Indian Listed Company → Stock Market Impact.
Status: COUNTRY TRADE AND PRODUCT CHANNELS VERIFIED AT HS4/HS8-CODE LEVEL; LISTED-ISSUER PROCUREMENT CHANNELS VERIFIED WITH DIFFERENT EVIDENCE STRENGTH; HS8 COUNTRY VALUE ALLOCATION NOT_CAPTURED; STOCK SNAPSHOT CAPTURED; EVENT CAUSALITY NOT_ESTABLISHED.
Spend: ₹0 | Research-only | No production integration.

## 1. Continuity and scope
- Reused current Master Continuity Ledger through C471, GCR Priority Queue, Historical Task Registry, India Trade Exposure overlay and India Market Transmission Priority Layer.
- Russia, Iraq and UAE are outside the immutable fixed-63 Q2-2026 BOP cohort in the recovered priority-layer record; they remain a separate India Trade & Equity Transmission watchlist. No country is inserted into the 63 denominator.
- The user’s current GCR completion scope is only Trade → Commodity → Indian Listed Company → Stock Market Impact. No BOP/IMF/vintage work, cohort rebuild, pair-QA rerun or production change.
- Commodity code used: Indian HS8 27090010 (crude petroleum); international WITS/UN Comtrade result is HS4 2709. Do not treat HS4 value as an HS8 country value.

## 2. Trade evidence — FY2025-26 crude import quantities
Ministry of Commerce trade-data-based country chart (secondary presentation of official trade data):
| Supplier | India crude imports | Share of India's crude imports |
|---|---:|---:|
| Russia | 81.0 million tonnes | 31.2% |
| Iraq | 47.1 million tonnes | 18.1% |
| United Arab Emirates | 27.3 million tonnes | 10.5% |
Combined: 155.4 million tonnes / 59.8% of India's total crude imports (sum of displayed rounded values).

Cross-check only, calendar-year 2025 WITS/UN Comtrade HS4 2709:
- Russia: USD45.383bn; 88.723m tonnes.
- Iraq: USD25.334bn; 50.135m tonnes.
- UAE: USD14.973bn; 26.655m tonnes.
These calendar-year values are not FY2025-26 totals and are HS4, not HS8. Keep the two periods and code granularities separate.
DGCIS 2025 report historic context: Russia was 35.8% of India's crude-import quantity in FY2024-25; the top five suppliers (Russia, Iraq, Saudi Arabia, UAE, USA) were 82.57% combined.

## 3. Commodity evidence — HS8
- Indian tariff-line product: HS 27090010 — crude petroleum.
- The three country channels above are crude petroleum, not refined petroleum products or LPG.
- HS4 2709 WITS country totals corroborate the partner/product relationship, but the retrieved public result does not expose the Indian HS8 27090010 country-level value/quantity rows.
Decision: HS8 product identity VERIFIED; per-country HS8 value/quantity NOT_CAPTURED / UNKNOWN. No HS4-to-HS8 allocation or estimate is invented.

## 4. Listed-company procurement evidence

### A. Russia → crude → IOC / BPCL
- BPCL executive disclosure reported Russian grades at approximately 37% of BPCL total crude procurement in Q2 FY2026-27 (July–September 2026). BPCL expected November Russian purchases to decline because freight costs and supplier premiums made West Asian grades more commercially viable.
- Reuters (Dec-2025) reported IOC and BPCL placed January-loading orders from non-sanctioned Russian suppliers. This is earlier procurement evidence, not a claim of current December-2026 cargo allocation.
- Kpler-based November-2026 reporting says India’s Russian crude imports fell 15% month-on-month to around 1.7m bpd from 2.0m bpd in October; Russia remained India's largest supplier.
Decision: BPCL Russian crude sourcing share for Q2 FY27 VERIFIED at company-wide procurement-mix level; IOC Russian purchases VERIFIED for the reported Jan-2026 cargo cycle; exact current country/grade/company HS8 allocation UNKNOWN.

### B. Iraq → crude → BPCL / IOC / HPCL
- BPCL and Trafigura announced a term supply agreement for Iraqi Basrah and Oman crude, with delivery beginning April 2026. This is a direct listed-company procurement channel for Iraqi Basrah crude.
- Reuters (Nov-2024) reported IOC would retain its annual Iraq crude import agreement at 21m tonnes for 2025 (12m firm plus 9m optional). This is a historical contract quantity, not proof of FY2026-27 actual liftings.
- Consulate General of India, Erbil says Iraq's SOMO is closely engaged with Indian public-sector oil companies IOCL, HPCL and BPCL.
- November-2026 Kpler-based reports put Iraq's India supply at approximately 0.776–0.82m bpd, up sharply from October's 0.42m bpd. The two media estimates differ slightly; retain as a range, not a false exact reconciliation.
Decision: BPCL Basrah term channel VERIFIED; IOC Iraq annual agreement VERIFIED for 2025; HPCL/SOMO engagement VERIFIED at institutional level. FY2026-27 exact company-level liftings and HS8 allocations UNKNOWN.

### C. UAE → crude → HPCL / IOC
- Reuters (11-Jun-2026) reported HPCL bought 4m barrels of UAE Murban crude for August delivery from Totsa and Mercuria.
- Reuters (29-Jul-2026) reported Indian Oil bought 2m barrels of Abu Dhabi Upper Zakum crude in an ADNOC tender. This is direct IOC/UAE crude purchase evidence.
- Department of Economic Affairs May-2026 report records strategic collaboration between ISPRL and ADNOC that could enable storage of up to 30m barrels of ADNOC crude in India's strategic petroleum reserves. This is a storage/collaboration pathway, not a claim that 30m barrels were already purchased.
- November-2026 Kpler-based reporting estimates UAE supply to India at 0.5m bpd, versus 0.44m bpd in October and 0.25m bpd in November 2025.
Decision: HPCL UAE Murban and IOC Upper Zakum procurement channels VERIFIED for their stated cargoes; UAE current company-level HS8 allocation UNKNOWN.

## 5. Dated trade/supply event context — November 2026
- Russia: India imports down 15% MoM to 1.7m bpd; Russia still largest supplier.
- Iraq: India imports rose to about 0.776–0.82m bpd from 0.42m bpd in October; became second-largest supplier.
- UAE: India imports estimated at 0.5m bpd, above October and November-2025 levels.
- Kpler-derived media estimates are third-party shipment intelligence, not final DGCIS customs totals. Monthly observations can be revised.
- Mechanism: higher freight/supplier premiums reduce Russian crude's relative economics; discounted/available Basrah and Murban can substitute at suitable refinery configurations. This is a plausible sourcing/margin mechanism, not a confirmed profit effect for any named refiner.

## 6. Stock-market impact snapshot — NSE session 07-Dec-2026
Secondary market-data cross-check; common same-session Nifty 50 return +0.87%.
| Listed refiner | NSE symbol | 07-Dec close | Day return | Volume | Relative to Nifty |
|---|---|---:|---:|---:|---:|
| Indian Oil | IOC | ₹145.00 | +0.48% | 1.40 crore | -0.39 pp |
| Bharat Petroleum | BPCL | ₹293.60 | +0.41% | 21.93 lakh | -0.46 pp |
| Hindustan Petroleum | HINDPETRO | ₹381.50 | +0.49% | 16.33 lakh | -0.38 pp |
| Mangalore Refinery | MRPL | ₹163.86–₹164.10 (vendor conflict) | +1.52% to +1.67% | approx. 30.27 lakh | +0.65 to +0.80 pp |
Interpretation:
- IOC, BPCL and HPCL underperformed Nifty on this single session; MRPL outperformed.
- MRPL is shown as a listed-refiner sector comparator only; no direct Russia/Iraq/UAE HS8 procurement attribution is asserted for MRPL in this report. Price feeds conflict: Investing.com and Upstox report ₹163.86 (+1.52%), while StockAnalysis reports ₹164.10 (+1.67%); retain a range pending official NSE bhavcopy reconciliation.
- This 07-Dec snapshot is not a clean event study for the late-November supplier-mix change. No matched pre-event close, multi-session abnormal-return model, crude benchmark control, INR control, refinery peer control or official NSE event-window extraction was completed.
Decision: one-session price/volume and relative-return snapshot CAPTURED (secondary data); event-caused stock impact UNKNOWN; H+1/H+3/H+5 event-study attribution NOT_ESTABLISHED.

## 7. Four-link evidence matrix
| Country | Trade | HS8 commodity | Listed company | Stock market impact |
|---|---|---|---|---|
| Russia | VERIFIED: 81.0 MT / 31.2% FY26 | HS27090010 identity VERIFIED; country HS8 value UNKNOWN | BPCL Q2 FY27 mix 37%; IOC reported Jan-2026 cargo purchases | IOC/BPCL/HPCL/MRPL 07-Dec snapshot; causal impact UNKNOWN |
| Iraq | VERIFIED: 47.1 MT / 18.1% FY26 | HS27090010 identity VERIFIED; country HS8 value UNKNOWN | BPCL Basrah term supply; IOC 2025 annual agreement; SOMO engagement with IOCL/HPCL/BPCL | same-session refiner snapshot; causal impact UNKNOWN |
| UAE | VERIFIED: 27.3 MT / 10.5% FY26 | HS27090010 identity VERIFIED; country HS8 value UNKNOWN | HPCL 4m Murban barrels; IOC 2m Upper Zakum barrels | same-session refiner snapshot; causal impact UNKNOWN |

## 8. Next bounded work
1. Capture the actual official TIA/DGCIS FY2025-26 country × HS8 27090010 Value and Quantity export for Russia, Iraq and UAE, with query receipt, date/time/timezone, schema, mapping vintage and hashes.
2. Reuse the company contracts/cargo evidence above; do not repeat source retrieval unless a new contract, filing or actual lifting record appears.
3. For market impact, align the first public timestamp of each supply event with NSE UDiFF bhavcopy for IOC/BPCL/HPCL and Nifty Energy/Nifty 50, then compute H+0/H+1/H+3/H+5. Include Brent/Dubai/Urals differential and INR controls. Until this is done, causal impact remains UNKNOWN.
4. Keep MRPL as comparator unless direct country-specific sourcing evidence is obtained.

## 9. Sources
- DGCIS, Insights into Import of Crude Oil and International Crude Oil Prices (FY22-23 to FY24-25): https://dgciskol.gov.in/writereaddata/Downloads/20251024153605Insights%20into%20Import%20of%20Crude%20Oil%20and%20International%20Crude%20Oil%20prices%20.pdf
- FY2025-26 country volume chart using Ministry of Commerce trade data: https://in-data.in/charts/india-crude-oil-imports-by-country
- WITS/UN Comtrade, India HS4 2709 imports by partner, 2025: https://wits.worldbank.org/trade/comtrade/en/country/IND/year/2025/tradeflow/Imports/partner/ALL/product/2709
- India–Iraq relations, Consulate General of India, Erbil: https://www.cgierbil.gov.in/page/india-iraq-relations/
- BPCL–Trafigura Basrah/Oman term agreement (30-Jan-2026): https://www.trafigura.com/news-and-insights/press-releases/2026/bpcl-and-trafigura-sign-landmark-crude-oil-supply-agreement/
- BPCL Russian crude procurement mix / expected November decline (26-Oct-2026): https://live.euronext.com/en/financial-news/indias-bpcl-expects-russian-crude-purchases-fall-november
- Reuters, IOC and BPCL Russian Jan-loading cargoes (Dec-2025): https://www.marketscreener.com/news/india-s-bpcl-buys-russian-urals-cpc-from-non-sanctioned-entities-sources-say-ce7d51dcd88bf026
- Reuters, IOC Iraq annual agreement (26-Nov-2024): https://www.reuters.com/business/energy/indias-ioc-keeps-iraq-oil-import-agreement-steady-eyes-more-russian-crude-2024-11-26/
- Reuters, HPCL 4m barrels UAE Murban (11-Jun-2026): https://www.reuters.com/business/energy/indian-refiners-bolster-crude-lpg-supplies-despite-iran-conflict-2026-06-11/
- Reuters, IOC 2m barrels Upper Zakum (29-Jul-2026): https://www.reuters.com/business/energy/uaes-adnoc-sells-crude-premiums-asian-refiners-seventh-tender-sources-say-2026-07-29/
- Department of Economic Affairs, Monthly Economic Report May-2026: https://www.dea.gov.in/files/monthly_economic_report_documents/MER%20May%202026.pdf
- November-2026 supplier mix estimates: https://energy.economictimes.indiatimes.com/news/oil-and-gas/iraq-overtakes-saudi-as-indias-second-largest-crude-supplier/136236740
- 07-Dec-2026 price/volume cross-check: https://oicharts.com/stocks/IOC ; https://oicharts.com/stocks/BPCL ; https://cssm.etimg.com/hindustan-petroleum-corporation-ltd/stocks/companyid-12078.cms ; https://stockanalysis.com/quote/nse/MRPL/history/
- Nifty 50 historical close: https://finance.yahoo.com/quote/%5ENSEI/history/

## 10. Invariants
₹0; free/public sources only; no synthetic data, HS8 value imputation, shipment attribution, fabricated timestamps, paid APIs or external contact. Russia/Iraq/UAE remain outside fixed-63 denominator. Peru remains paused. UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge, production integration, composite GCR score or stock signal.
