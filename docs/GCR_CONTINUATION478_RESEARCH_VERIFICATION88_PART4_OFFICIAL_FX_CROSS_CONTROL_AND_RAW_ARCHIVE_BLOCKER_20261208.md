# GCR Continuation 478 — Research Verification 88, Part 4
Date: 2026-12-08
Scope: Continue C477 by completing an aligned official FX cross-currency control calculation and rechecking whether official raw market archives are retrievable.
Status: PARTIAL — FX cross-controls calculated from official NSE-published Reference rate-FBIL rows; raw archive downloads remain blocked.

## Reused / skipped
- Reused C477 official NSE Reference rate-FBIL page values for 26-Oct to 02-Nov 2026; did not repeat page lookup, UAE HS8, 05–26 Oct price panel or Brent event window.
- H+0 26-Oct; H+1 27-Oct; H+2 28-Oct; H+3 29-Oct; H+4 30-Oct; H+5 02-Nov.

## 1. Official FX cross-currency control calculation
NSE India Reference Rates Statistics page labels the series “Reference rate-FBIL” and displays USD, GBP, EURO and 100 YEN. Percentage changes below are calculated from the displayed H+0 26-Oct level; they are derived calculations, not additional source observations.

| Date | Session | USD/INR | GBP/INR | EUR/INR | JPY100/INR |
|---|---|---:|---:|---:|---:|
| 26-Oct | H+0 | 95.1549 | 127.2269 | 106.7241 | 60.57 |
| 27-Oct | H+1 | 95.1623 | 126.8688 | 106.2668 | 60.33 |
| 28-Oct | H+2 | 95.2278 | 126.4657 | 105.8641 | 60.31 |
| 29-Oct | H+3 | 95.3688 | 126.9581 | 106.2145 | 60.42 |
| 30-Oct | H+4 | 95.2492 | 127.6015 | 106.5451 | 60.45 |
| 02-Nov | H+5 | 94.8755 | 127.1490 | 106.1163 | 60.10 |

| Currency pair | H+1 vs H+0 | H+3 vs H+0 | H+5 vs H+0 |
|---|---:|---:|---:|
| USD/INR | +0.0078% | +0.2248% | -0.2936% |
| GBP/INR | -0.2815% | -0.2113% | -0.0612% |
| EUR/INR | -0.4285% | -0.4775% | -0.5695% |
| JPY100/INR | -0.3962% | -0.2476% | -0.7760% |

Interpretation boundary: these are INR exchange-rate controls only. They do not establish refinery-specific crude procurement currency, hedge exposure, invoice currency, realized landed cost or causal stock-price impact.

Source: https://www.nseindia.in/report-detail/rbi-reference-rate-statistics
Source page displays “Download (.csv)” but no raw CSV bytes, extraction timestamp/timezone or SHA-256 were captured. FX raw custody remains NOT_CAPTURED.

## 2. Official raw market-file retry — outcome
- Re-opened official NSE All Reports and exact 29/30-Oct archive paths. All Reports confirms UDiFF ZIP and Full Bhavcopy categories and shows 29/30-Oct file names; the 27/28-Oct/02-Nov rows remain not exposed in the retrieved excerpt.
- Direct retrieval of official 30-Oct and 29-Oct UDiFF ZIP paths returned Internal Error. Direct 30-Oct index snapshot path also returned Internal Error. A direct container download of the official 30-Oct UDiFF ZIP failed. No file was created; no raw bytes or SHA-256 claimed.
- Official NSE page explicitly marks legacy CM Bhavcopy CSV/Common Bhavcopy CSV discontinued from 08-Jul-2024. Do not substitute.
- Current NSE Historical Index Data page confirms Index, From/To and View Data controls; historical page's visible sample is NIFTY 50 for 2019, not the requested 2026 NIFTY ENERGY/NIFTY50 event window. No raw event-window index data acquired.
- No attempt to bypass access controls, automate broad scraping, use paid data or replace official data with secondary data.

## 3. Acceptance
| Gate | Status |
|---|---|
| Six-session official NSE FBIL USD/GBP/EUR/JPY source rows | SOURCE-PAGE VERIFIED |
| H+1/H+3/H+5 FX percentage calculations | CALCULATED / REPRODUCIBLE FROM DISPLAYED ROWS |
| FX CSV raw bytes + timestamp/timezone + SHA-256 | NOT_CAPTURED |
| 29/30-Oct exact UDiFF inventory | SOURCE INVENTORY VERIFIED |
| 27/28-Oct/02-Nov exact UDiFF inventory | NOT_VISIBLE_IN_RETRIEVED_EXCERPT |
| UDiFF raw files + DATE1/symbol/series QA + SHA-256 | BLOCKED / NOT_CAPTURED |
| Full Bhavcopy raw files + SHA-256 | NOT_CAPTURED |
| NIFTY ENERGY/NIFTY50 event-window OHLC + SHA-256 | NOT_CAPTURED |
| DGCIS FY2025-26 mapping workbook + SHA-256 | NOT_CAPTURED |
| TIA CAPTCHA export receipt/timezone | NOT_CAPTURED |
| Official BPCL/IOC/HPCL H+1/H+3/H+5 market-adjusted returns | NOT_TESTED |
| Causal stock-market impact | UNKNOWN |

Overall Part 4: PARTIAL / NOT PASS. No causal attribution, no trading signal.

## Next single action
A user-authorized interactive browser session is required for the official NSE date-selector and index historical-data forms, and for any CAPTCHA-gated TIA export. In that session, download five dates (27, 28, 29, 30-Oct and 02-Nov) of CM-UDiFF plus Full Bhavcopy, the 26-Oct–02-Nov NIFTY ENERGY/NIFTY50 historical CSVs, and the FBIL CSV. Save original files with visible URLs, names, extraction timestamp/timezone and SHA-256. Then validate DATE1, symbol/series and date continuity before computing security and market-adjusted returns. Retrieve the DGCIS FY2025-26 mapping workbook and TIA receipt in the same controlled session. Do not mark acquisition complete until raw bytes are locally inspectable and hashes are computed.

## Constraints
₹0; official/free sources only; no paid APIs/subscriptions; no external contact; no automated broad crawling or rate-limit bypass; no synthetic data, fabricated timestamps, issuer HS8 imputation or proxy promotion; fixed-63 cohort unchanged; Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged; no PR merge or production integration. UNKNOWN is neither PASS nor FAIL.
