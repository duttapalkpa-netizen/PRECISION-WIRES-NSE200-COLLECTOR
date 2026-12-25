# GCR C506 — Chile Copper → Kutch Copper → ADANIENT Event-Window Market-Impact Audit
**Review date:** 2026-12-09 (Asia/Kolkata)  
**Lane:** Trade → Commodity → Indian Listed Company → Stock Market Impact  
**Scope:** Event-time and preliminary price-response audit for the 11–12 Nov 2026 Codelco–Kutch Copper Kaburkaala exploration MoU. Reuses C425/C457 accepted trade and issuer work; no repeated HS8 QA or financial-materiality extraction.

## 1. Preflight and duplicate prevention
Re-read current Master Continuity Ledger, GCR Priority Queue and Historical Task Registry through C505. Reused unchanged:
- C425 Chile FY25-26 four-file HS8 pair QA and Chile–Codelco–KCL supply-chain bridge.
- C457 Adani Enterprises Copper segment financial materiality and Codelco–KCL exploration disclosure.
- C422 cross-country issuer evidence bridge and existing C495 event-return framework.
No Chile BOP/IMF rerun, no HS8 re-summing, no new company revenue allocation, no event-study production integration.

## 2. Accepted trade → commodity → issuer chain
- Current Chile FY25-26 Library trade snapshot from C425: imports from Chile USD5.034866bn; copper-product basket USD2.382752bn (47.33% of that Library import value); HS26030000 copper ores/concentrates USD2.199478bn. Original TIA filter receipt, authenticated extraction timestamp/timezone and effective mapping vintage remain UNKNOWN; do not upgrade the national trade snapshot to fully source-certified.
- Codelco's official 1-Apr-2025 announcement established copper-concentrate supply to Kutch Copper Ltd (KCL); C425 records this as a direct supply-chain relationship. Contract tonnes/value and KCL-specific customs allocation remain undisclosed.
- Codelco's 11-Nov-2026 official release and Adani's 12-Nov-2026 exchange-filed media release establish an MoU for a strategic exploration alliance at Kaburkaala in Chile. The project remains at exploration stage; the MoU is not a producing mine, committed output, new contracted offtake volume or near-term earnings event.
- KCL is an Adani Enterprises subsidiary. C457 reused official AEL Q2/H1 FY27 Copper segment results: Q2 revenue ₹14,843 crore, EBITDA ₹1,283 crore, sales 80.6 KT; H1 Copper EBITDA ₹2,033 crore versus AEL consolidated EBITDA ₹11,958 crore (~17.0%). This establishes parent-level copper-business materiality, not Chile/Kaburkaala-specific earnings exposure.

Sources:
- Codelco official, 11-Nov-2026: https://www.codelco.com/en/prensa/2026/codelco-y-grupo-adani-firman-mou-para-avanzar-en-una-alianza
- Adani official, 12-Nov-2026: https://www.adani.com/newsroom/media-releases/adanis-kutch-copper-and-chiles-codelco-sign-strategic-mou-for-exploration-of-kaburkaala-project
- NSE archive filing, ADANIENT media release, 12-Nov-2026: https://nsearchives.nseindia.com/corporate/nishant_joshi_adani_com_12112026082223_AELIntimationMediaRelease12112026.pdf

## 3. Event clock and look-ahead risk
- Codelco public release date: 11-Nov-2026 (exact publication time/timezone not established in the reviewed page).
- Adani Enterprises NSE filing: 12-Nov-2026, filename/exchange record timestamp 08:22:23 IST; before the regular equity session.
- Event-day anchor for a preliminary India trading response: 12-Nov-2026.
- Because Codelco's dated release is 11-Nov and exact intraday timestamp is not available, the 11-Nov close may already include partial information leakage/anticipation. Treat 10-Nov close as an alternative pre-event baseline only after official timestamp/market data verification. Do not describe 11-Nov as a clean uncontaminated baseline.

## 4. Preliminary ADANIENT price response — secondary source only
The following OHLCV observations are transcribed from public secondary pages that identify their data as NSE CM UDiFF daily final bhavcopy or NSE historical price data. They are not raw NSE files captured and hashed in this task. They are a diagnostic cross-check, not accepted primary data.

| Date | Close (₹) | Volume (shares) | Close-to-close return |
|---|---:|---:|---:|
| 11-Nov-2026 | 2,714.50 | 1,443,111 | +0.30% |
| 12-Nov-2026 | 2,741.50 | 1,003,572 | +0.995% |
| 13-Nov-2026 | 2,688.00 | 940,356 | -1.951% |
| 16-Nov-2026 | 2,659.00 | 810,174 | -1.079% |
| 17-Nov-2026 | 2,745.10 | 2,015,270 | +3.238% |
| 18-Nov-2026 | 2,684.20 | 1,394,678 | -2.219% |
| 19-Nov-2026 | 2,703.10 | 700,085 | +0.704% |

Using 11-Nov close (₹2,714.50) as provisional baseline:
- Event day 12-Nov: +0.995%.
- H+1 13-Nov cumulative: -0.976%.
- H+3 17-Nov cumulative: +1.127%.
- H+5 19-Nov cumulative: -0.420%.
- 12-Nov volume was 30.46% below 11-Nov volume; this is a two-session comparison only, not a 20-day abnormal-volume test.

Using 12-Nov close (₹2,741.50) as the post-announcement close:
- Next-session 13-Nov: -1.951%.
- H+3 17-Nov: +0.131%.
- H+5 19-Nov: -1.401%.

Calculations are simple close-to-close arithmetic from the displayed secondary prices; they are not market-adjusted returns, not total returns and not causal estimates.

Secondary data references:
- https://marketscreen.in/data/ohlcv/ADANIENT/
- https://stockanalysis.com/quote/nse/ADANIENT/history/
- Cross-check: https://www.equitypandit.com/historical-data/adanient

## 5. Sector context and confounders
A public secondary historical page for Nifty Metal reports daily changes of -0.11% on 12-Nov, -0.98% on 13-Nov, -1.50% on 16-Nov, +0.58% on 17-Nov, -2.46% on 18-Nov and +0.63% on 19-Nov. These figures suggest the metal sector itself was volatile across the window, but they are not official Nifty Indices daily snapshots captured and hashed here.
Source: https://www.investing.com/indices/cnx-metal-historical-data

- No accepted official NIFTY METAL / NIFTY 50 daily raw index files were attached to this C506 package.
- No accepted daily copper benchmark price series (LME/COMEX) with event-time source timestamp and raw payload/hash was captured for the event window.
- No accepted RBI/FBIL USD/INR raw reference-rate payload was captured for all event dates; do not use interbank mirror data.
- No synchronized FPI/DII event-window panel was accepted for C506.
- Adani Enterprises is a diversified conglomerate; parent-share response cannot be assigned to the copper segment without segment/issuer event exposure and confounder controls.
- The Codelco release date 11-Nov may precede the NSE filing date; event leakage/timestamp uncertainty remains.
- No abnormal-volume baseline, 20-session ADV comparison, beta-adjusted return, market-adjusted return or multi-event placebo test has been performed.

## 6. Interpretation — do not overstate
The preliminary observations show ADANIENT +0.995% on 12-Nov, followed by a -1.951% next-session move; by H+5 from the 11-Nov close the cumulative move was -0.420%. This does not establish a sustained positive market response to the Kaburkaala MoU. The exploration-stage nature of the MoU, possible prior information on 11-Nov, diversified parent structure, sector volatility and lack of accepted benchmark/commodity/FX raw data prevent causal attribution.

## 7. Acceptance gates
| Gate | Status |
|---|---|
| Chile HS8 trade baseline and Codelco–KCL supply chain | PASS_WITH_LIMITS (C425 reused) |
| AEL Copper business financial materiality | PASS_WITH_LIMITS (C457 reused) |
| 11–12 Nov 2026 official catalyst identity | PASS |
| NSE filing timestamp 12-Nov-2026 08:22:23 IST | PASS_WITH_LIMITS |
| Kaburkaala exploration-stage classification | PASS |
| Secondary ADANIENT OHLCV diagnostic | PASS_WITH_LIMITS / NOT_PRIMARY |
| Official NSE raw OHLCV bytes/hash and read-back | NOT_CAPTURED |
| Official Nifty Metal/Nifty 50 raw index series | NOT_CAPTURED |
| Copper benchmark raw series / event-date join | NOT_CAPTURED |
| RBI/FBIL FX raw series and event-time join | NOT_CAPTURED |
| Abnormal volume / beta / market-adjusted event study | NOT_TESTED |
| Chile/Kaburkaala-specific KCL volume, value, earnings share | UNKNOWN |
| Causal stock-market impact | NOT_AUTHORIZED |
| C506 bounded catalyst/event-response audit | COMPLETE |
| C506 overall acceptance | PARTIAL |

## 8. Next action
Do not repeat C425/C457 issuer or HS8 work. Reopen the market-impact gate only when official NSE CM UDiFF raw files for ADANIENT and official Nifty Indices daily snapshots (NIFTY METAL, NIFTY 50), copper benchmark daily observations, and official RBI/FBIL reference-rate payloads covering at least the pre-event and H+1/H+3/H+5 windows are retrieved with source URLs, retrieval timestamps, raw bytes and SHA-256 hashes. Include both 10-Nov and 11-Nov pre-event baselines because the Codelco release's exact publication time is unknown. Then calculate beta/market/sector-adjusted returns and compare volume against a pre-registered 20-session baseline. Keep the event as exploratory strategic optionality until a binding development/offtake/production milestone is disclosed.

## 9. Controls
₹0; free official sources only for accepted evidence; secondary market data explicitly segregated as diagnostic only. No paid API, external contact, synthetic data, invented timestamps, company-level trade allocation or causal overclaim. Chile remains inside the fixed-63 cohort; no denominator or BOP status change. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, code modification, PR merge or production integration. UNKNOWN is neither PASS nor FAIL.
