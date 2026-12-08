# Research Verification 85 — Part 2 / GCR Continuation 471
Date: 2026-12-08 (Asia/Kolkata)
Scope: Trade → Commodity → Indian Listed Company → Stock Market Impact; Saudi Arabia crude-oil channel.
Status: TRADE/HS8 PRODUCT IDENTIFIED; IOC COUNTRY/PRODUCT PROCUREMENT CHANNEL VERIFIED; 07-Dec-2026 MARKET REACTION OBSERVATION CAPTURED FROM SECONDARY PRICE DATA; CAUSAL MARKET IMPACT NOT_ESTABLISHED.
Spend: ₹0 | Research-only | No production integration.

## 1. Continuity and scope decision
- Reused the current Master Historical Audit 1–84, current Master Continuity Ledger through C470, India Trade Exposure Priority Overlay, C450 Saudi product/issuer report and C470 Research Verification 85 Part-1.
- User's latest scope directive supersedes BOP-vintage queue as the active GCR completion objective: only Trade → Commodity → Indian Listed Company → Stock Market Impact, with additional evidence only where needed to prove one of those links.
- Saudi C450's existing Import/Export Value–Quantity pair QA and strict-HS8 counts are reused; no rerun, no BOP/IMF work, no cohort rebuild.
- This is one bounded commodity/issuer/event cluster, not completion of all 63 countries.

## 2. India–Saudi crude trade / commodity evidence
Source: C450 report and its archived FY2025-26 Library workbook analysis.
- Product: crude petroleum, HS 27090010.
- India imports from Saudi Arabia: USD 19,524,376,281 (USD 19.524bn).
- Share of all Saudi-origin India import value in that workbook: 63.41%.
- Saudi bilateral FY2025-26 workbook totals: imports USD30.790bn; exports USD10.281bn; combined USD41.071bn.
- Existing pair QA reused from C374: Import 1,067/1,067 PASS; Export 5,808/5,808 PASS. Strict numeric HS8: Import 1,050/1,067; Export 5,540/5,808 (PARTIAL).
- Query/filter receipt, authenticated extraction timestamp/timezone and effective FY2025-26 HS mapping vintage remain UNKNOWN. Values are Library snapshot evidence, not a newly captured DGCIS receipt.

## 3. Indian listed issuer bridge
Issuer: Indian Oil Corporation Limited (NSE: IOC).
- IndianOil's official Indian Energy Week page records discussions with Saudi Aramco about existing term contracts for crude oil and LPG, including possible higher volumes over longer periods.
- This is direct issuer-country/product procurement-channel evidence and matches Saudi's largest recorded India import line (crude HS27090010).
- IndianOil FY2025-26 annual-report stakeholder-engagement disclosure says its refineries processed 275 crude grades sourced from 48 countries, supporting diversified sourcing capacity, but does not allocate Saudi-origin volume.
- Not established: IOC's exact Saudi cargo nominations, annual Saudi-origin tonnes/barrels, contract price, share of national HS27090010 imports, or exact customs HS8 company allocation.
Decision: IOC–Saudi crude procurement channel VERIFIED; IOC share of the USD19.524bn HS8 national import line UNKNOWN.

## 4. Dated commodity event
- Business Standard report dated 07-Dec-2026 12:25 IST says Saudi Aramco widened Arab Light discount to USD8/barrel for January 2027 loadings versus Dubai/Oman benchmark; Arab Heavy discount USD10.35/barrel. The report describes this as a response to competition from Russian crude and supply changes in West Asia.
- The same report says Saudi supply reached 780,000 bpd in November 2026 (>15% of India's crude basket) and 1.3m bpd in the first week of December (25% share), based on Kpler calculations. These are third-party shipment estimates, not official Indian customs final data.
- This is a dated pricing/sourcing event with a plausible refinery feedstock-cost and sourcing-substitution channel. It is not proof of an IOC-specific realized cost saving or profit impact.

## 5. Preliminary stock-market observation — not causal proof
Secondary market data cross-check for IOC on 07-Dec-2026:
- Close ₹145.00 versus prior close ₹144.31: +0.478% (reported +0.48%).
- Reported volume: 14,049,281 shares.
- Same source table reports Nifty 50 close 25,921.20 on 07-Dec versus 25,698.90 on 04-Dec: +0.865%.
- Simple same-period relative return: IOC minus Nifty ≈ -0.39 percentage points.
- A separate market-data page reports IOC volume at approximately 1.08× its 20-session average; this is a secondary-source statistic and not accepted as official NSE evidence.
- The event report was published during the 07-Dec session. The single-session IOC move and benchmark comparison do not establish causality: no event-window control for Brent/Dubai crude, INR, OMC peers, Nifty Energy, market beta, refinery margin, or simultaneous news was performed. Official NSE bhavcopy confirmation for this event window is not captured here.
Decision: 07-Dec price/volume observation CAPTURED (secondary source); abnormal return / causal event impact UNKNOWN; H+1/H+3/H+5 impact NOT_TESTED.

## 6. GCR transmission classification
| Link | Status | Evidence boundary |
|---|---|---|
| Saudi → India crude trade | VERIFIED | C450 FY25-26 HS8 Library row |
| Crude product identity | VERIFIED | HS27090010 |
| IOC → Saudi crude procurement | VERIFIED | IndianOil official IEW disclosure |
| IOC allocation of national HS8 value | UNKNOWN | No shipment-level allocation |
| 07-Dec Saudi pricing event | VERIFIED | Dated market report |
| IOC 07-Dec stock observation | CAPTURED / SECONDARY | Close, volume and Nifty cross-check |
| Event-caused IOC abnormal return | UNKNOWN | No controlled event study |
| H+1/H+3/H+5 predictive impact | NOT_TESTED | Requires matured official market panel |

## 7. Next efficient action
1. Reuse this Saudi crude/IOC cluster; do not repeat C450 product ranking or C374 pair QA.
2. Add one cross-country crude-source comparison only for fixed-63 countries with already verified India trade and issuer channels (e.g., Russia, Iraq, UAE); no BOP/IMF routes.
3. For each country, require named HS8 product + direct listed-issuer evidence before adding an issuer.
4. Validate event impact only when dated event, official NSE bhavcopy, sector benchmark and relevant crude benchmark are aligned. Until then mark market impact UNKNOWN.
5. Expand to the next commodity cluster only after recording its four-link evidence row.

## 8. Protected constraints
₹0; free official/public sources; no paid APIs, external contact, synthetic rows, guessed shipment attribution, fabricated timestamps or unsupported stock claims. Fixed 63-country cohort remains unchanged. Peru remains paused. UNKNOWN is neither PASS nor FAIL. Preserve Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0. No workflow dispatch, PR merge, production integration, GCR composite score or trade signal.

## 9. Sources
- Prior Saudi product/issuer audit C450: https://github.com/duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR/blob/main/docs/GCR_CONTINUATION450_RESEARCH_VERIFICATION82_PART1_SAUDI_ARABIA_PRODUCT_ISSUER_MATERIALITY_20261205.md
- IndianOil IEW official disclosure: https://iocl.com/pages/IEW
- IndianOil FY2025-26 annual report stakeholder engagement: https://iocl.com/uploads/Integrated-Annual-Report-2025-26-New/corporate-overview/stakeholder-engagement.html
- Saudi discount event, 07-Dec-2026: https://www.business-standard.com/amp/economy/news/saudi-arabia-crude-oil-discounts-india-imports-russia-west-asia-126120600383_1.html?isa=yes
- IOC price history / Nifty cross-check: https://www.cholasecurities.com/stock-market/indian-oil-corporation-ltd/12002
- IOC volume cross-check: https://oicharts.com/stocks/IOC
