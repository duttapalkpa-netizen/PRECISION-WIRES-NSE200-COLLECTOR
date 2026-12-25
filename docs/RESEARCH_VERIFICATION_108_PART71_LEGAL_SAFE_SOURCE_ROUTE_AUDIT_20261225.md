# Research Verification 108 — Part-71 Legal-Safe Data Route Audit (25-Dec-2026)

## Decision
PART71_LEGAL_GATE_RECLASSIFIED__SEBI_PUBLIC_DISCLOSURE_DATA_VALUE_ADDITION_BASIS_IDENTIFIED__NSE_OFFLINE_BACKTEST_SCOPE_NOT_EXPLICITLY_RESOLVED__NO_NEW_DATA_ACQUISITION_OR_BACKTEST

This is a research-policy and source-route audit, not legal advice and not a legal clearance. No NSE/BSE data were downloaded, no endpoint was probed, no email/application was sent, and no backtest or workflow was run.

## Mandatory preflight
- Re-read Part-70 permission-scope report and Part-69 continuity ledger at Part-70 branch.
- Reused existing identity, MII, PIT and policy findings; PASS work was not repeated.
- Isolated branch: `research/part71-legal-safe-source-route-audit-20261225`, based on Part-70 commit `304cd6791c23fb36f395f5c9e7b247877f563e1e`.
- No main-branch change, merge, production change or spend.

## Material correction to Part-69
Part-69's statement that written permission/licence is categorically required before *all* public NSE data acquisition/use was too broad and is superseded by this narrower classification.

SEBI Circular SEBI/HO/DEPA-III/DEPA-III_SSU/P/CIR/2022/25 (25-Feb-2022), reproduced in SEBI's official material, says market data provided pursuant to regulatory reporting/disclosure mandates should be made available free for viewing and download in the prescribed format, and for users' value-addition purposes. This is a meaningful public-data-use basis; it does not by itself decide every dataset, every method of collection, or every downstream use.
Official source: https://www.sebi.gov.in/sebi_data/attachdocs/jun-2023/1686832133465.pdf

SEBI Circular SEBI/HO/DEPA-II/DEPA-II_SRG/P/CIR/2024/178 (20-Dec-2024) requires exchanges to classify research/analysis data baskets. NSE's published list places Historical Reports / All Reports and daily OHLC / price-volume reports in its First Basket of freely available research data.
Official source: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf

However, NSE Website Terms clause 8 contains separate language concerning use of website data for gaming, virtual trading or simulation; clause 9 addresses systematic/automated collection. The reviewed Terms do not clearly define whether an individual's private offline historical backtest, using manually downloaded public disclosure data, is "simulation activities". The SEBI public-disclosure/value-addition framework and NSE website terms must be read together; this audit cannot issue a binding legal interpretation or assume one overrides the other.
NSE Terms: https://www.nseindia.in/static/nse-terms-of-use

NSE's special Data for Research programme is expressly academic and non-commercial, with application via nseri@nse.co.in. That eligibility description should not automatically be applied to every public All Reports file, but neither does it establish that this speculative backtest qualifies for the programme.
Official source: https://www.nse.in/static/research/initiatives-data-for-research

NSE Data Sharing & Usage Policy states that licensed/subscribed market data use is governed by relevant agreements and describes restrictions on redistribution and research access. It is relevant to subscribed market-data products; do not treat it as a blanket substitute for the public-disclosure framework.
Official source: https://www.nseindia.in/static/market-data/nse-data-policy

## Legal-safety classification
| Activity | Part-71 status | Operational rule |
|---|---|---|
| View/download a report explicitly made publicly downloadable under a regulatory disclosure route | CONDITIONAL_PUBLIC_DISCLOSURE_BASIS | Preserve page-specific terms, exact URL, retrieval timestamp and original bytes; do not automate |
| Private local storage of such downloaded public disclosure files | CONDITIONAL / TERMS_DEPENDENT | Store privately; no public upload or redistribution; retain provenance and hash |
| Systematic scraping, automated harvesting, endpoint probing or bypass | AVOID / BLOCKED | Do not perform |
| Private offline historical rolling backtest using public disclosure data | LEGAL_SCOPE_UNRESOLVED | Do not label cleared; obtain qualified legal interpretation or a written NSE clarification before execution under the strict zero-risk policy |
| Licensed NSE historical/order/trade products | PAID / NOT_COMPATIBLE_WITH_₹0_UNLESS_CONFIRMED_FREE | Do not subscribe or incur cost |
| Third-party/vendor historical data | NOT_APPROVED | No use until licence expressly permits individual offline backtesting and redistribution limits are understood |

## Alternative-source audit
1. SEBI official equity cash-market curation page links to NSE and BSE sources for daily transaction data, security-wise price-volume/OHLC, and related reports. It is a source directory, not an independent licence grant.
   https://www.sebi.gov.in/curation/equity_cash_market.html
2. BSE's official tariff sheet advertises historical stock trading/corporate data for data analytics, back-testing and risk analysis as subscription products. This is not a verified ₹0 substitute.
   https://www.bseindia.com/downloads1/Information_Products_Pricing_Sheet.pdf
3. NSE's EOD/Historical Data page describes subscription products and directs enquiries to marketdata@nse.co.in. Not compatible with ₹0 unless NSE confirms a no-cost applicable route.
   https://www.nse.in/static/market-data/eod-historical-data-subscription
4. NSE Data for Analytics describes the NSE Data Room proposal route for researchers from academia and beyond, subject to proposal review and time-bound access. It is a possible enquiry route, not proof that this project's speculative trading/backtest objective will be accepted.
   https://www.nseindia.in/static/research/initiatives-data-for-analytics

No alternative source was found in this pass with sufficiently explicit terms proving that an individual may collect Indian equity historical OHLC data at ₹0, store it offline and use it for speculative swing-momentum backtesting. Therefore no alternative data source is promoted to PASS.

## Updated project gate matrix
- Public All Reports manual download basis: CONDITIONAL_PUBLIC_DISCLOSURE_BASIS; dataset/page-specific terms must be preserved.
- Automated collection: BLOCKED / AVOID.
- Private local retention: CONDITIONAL / TERMS_DEPENDENT.
- Offline backtesting/simulation: BLOCKED_PENDING_SCOPE_CLARIFICATION under the user's zero-legal-risk policy.
- Existing 145-date MII register: no retrospective PASS; prior BLOCKED_PERMISSION_NOT_ESTABLISHED states remain until each source/method/use gate is re-evaluated with evidence.
- New raw MII files / receipts / SHA-256 in Part-71: 0 / 0 / 0.
- PIT Active/Eligible accepted rows: 0.
- Historical session-wise ISIN continuity accepted rows: 0.
- Fixed Rolling Backtest: BLOCKED_NOT_RUN.
- Matured H+1/H+3/H+5 and 2%–20% capture: NOT_VALIDATED.

## Next permitted work
- Build a source-by-source legal/technical eligibility register from official policy documents and publicly published page terms, without downloading market data.
- Separate regulatory disclosure files from licensed/subscription data and special research-program data.
- If the user chooses, prepare a narrowly scoped clarification request asking whether private, non-commercial offline historical backtesting using manually downloaded regulatory disclosure data is covered by the simulation restriction. Do not send it without explicit user instruction.
- Do not change the ₹0 constraint, do not acquire data under an ambiguous licence, and do not run a backtest until the user's strict legal-safety gate is satisfied.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged. No synthetic data, guessed mapping, forward-fill, fabricated timestamps or look-ahead. No merge, production integration or spend. UNKNOWN is neither PASS nor FAIL.
