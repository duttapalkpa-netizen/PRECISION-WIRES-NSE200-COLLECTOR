# GCR C508 — Chile Copper / ADANIENT Official Raw Market Data Acquisition & Gap Audit
Date: 2026-12-09
Lane: Trade → Commodity → Indian Listed Company → Stock Market Impact
Status: PARTIAL — official raw payloads not captured; adjusted event study NOT RUN.

## Scope and preflight
Re-read the Master Continuity Ledger, GCR Master Priority Queue and Historical Task Registry. C507 confirms C508 is the unique next action. C425/C457/C506/C507 work was reused; no upstream HS8, issuer-materiality, catalyst or cross-market reconciliation repeated.

## Acquisition result
1. NSE CM-UDiFF: NSE All Reports confirms CM-UDiFF Common Bhavcopy Final (ZIP) is the current format; legacy CM Bhavcopy CSV is discontinued. The 10, 11, 12, 13, 16, 17, 18 and 19-Nov-2026 date-specific archive payloads were not downloaded/read back in this run. The archive page exposes a date selector but no directly retrievable payload link in the available page extraction. Direct archive download attempt failed in this runtime. No original bytes, schema, ADANIENT row QA or SHA-256 can therefore be claimed.
2. Nifty Indices: Official Historical Data page lists NIFTY 50 and NIFTY METAL and a CSV output workflow, but the date-selected CSV payload for 10–19 Nov was not obtained. No raw bytes/hash or daily index rows admitted.
3. FBIL USD/INR: NSE official Reference Rate Statistics page currently displays a date range ending 15-Nov-2026. Visible observations: 11-Nov 93.8075; 12-Nov 93.7650; 13-Nov 94.1997 INR/USD. The display is accepted only as page-visible reference-rate evidence; CSV bytes, download receipt and SHA-256 were not captured. 16–19-Nov values were not captured in this view. This is a reference fixing, not interbank OHLC.
4. LME Copper: LME identifies Official Prices as daily reference prices. Its market-data page states free current-year data is available next-day delayed, while historical-data reports can be purchased. The accessible official page did not yield a 10–19-Nov raw series/payload in this run. Do not use paid data; retain Westmetall as secondary diagnostic only, not as official LME evidence.

## Integrity and QA
- Raw source bytes captured: 0
- Source payload SHA-256 hashes: none (not applicable; no bytes captured)
- Original-source retrieval timestamps: not established for missing payloads
- Schema/row-level QA: BLOCKED pending raw payloads
- Beta/market/sector-adjusted event study: NOT_RUN
- 20-session abnormal-volume baseline: NOT_RUN
- Causal attribution: NOT_AUTHORIZED

## Exact blockers and next admissible action
Acquire the eight date-specific NSE CM-UDiFF ZIPs and Nifty Indices CSV exports using the official date selectors; export FBIL CSV for 10–19 Nov; capture only publicly accessible LME official daily data without payment. Preserve original bytes, URL, retrieval timestamp/timezone, SHA-256, schema and row-level QA. Then calculate ADANIENT returns against NIFTY50 and NIFTY METAL, estimate beta only with a sufficient pre-event estimation window, and compute abnormal volume against a documented 20-session baseline. Keep 10-Nov and 11-Nov alternative event baselines due to uncertain Codelco release time. No synthetic rows or substitute series.

## Acceptance
C508 task execution: PARTIAL (source discovery and access-gap audit complete; raw-data acquisition blocked).
C508 raw-data acceptance: NOT_ACCEPTED.
GCR: PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.
₹0; official/free sources only. Chile remains in fixed-63. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.

## Official source references
- NSE All Reports: https://www.nseindia.in/all-reports/
- NSE Historical Reports: https://www.nseindia.in/static/resources/historical-reports-capital-market-daily-monthly-archives
- Nifty Indices Historical Data: https://www.niftyindices.com/reports/historical-data
- NSE FBIL Reference Rate Statistics: https://www.nseindia.in/report-detail/rbi-reference-rate-statistics
- LME Copper: https://www.lme.com/metals/non-ferrous/lme-copper
- LME Historical Data access and pricing: https://www.lme.com/market-data/accessing-market-data/historical-data


## Follow-up Retrieval Attempt — Research Verification 105 (2026-12-10)
Purpose: retry only the C508 raw-payload blockers after C512-F closed without a reopening trigger. No event study or substitute-source promotion.

### Official-source access results
1. NSE CM-UDiFF — confirmed current ZIP report and date-specific naming pattern. Attempted direct retrieval of the 10–13 Nov 2026 official archive ZIP URLs through the available retrieval interface; all four returned inaccessible. No ZIP bytes were obtained, so no SHA-256, schema QA or ADANIENT row QA is claimed. Remaining dates 16–19 Nov were not downloaded.
2. Nifty Indices — official Historical Data page confirms the historical CSV workflow and exposes NIFTY 50 and NIFTY METAL index selections. Date-selected 10–19 Nov CSV exports could not be retrieved as raw payloads. No rows/hash admitted.
3. FBIL USD/INR — official NSE page displays 11-Nov 93.8075, 12-Nov 93.7650 and 13-Nov 94.1997 INR/USD. The official FBIL site search-visible result separately displays 19-Nov 93.3461. These are page-visible observations only; no CSV/original bytes, retrieval receipt or SHA-256 captured. 16–18 Nov values remain not admitted. Do not fill gaps using secondary aggregators.
4. LME Copper — official LME Copper page surfaced a daily view for 10-Nov-2026; the official Official Prices page describes the benchmark. The LME Copper page states historical prices require login/registration. No free, public, dated official raw series for all 10–19 Nov was obtained. No paid data used.

### C508 source matrix update
| Source | Official page-visible evidence | Original bytes | Hash / schema / row QA | Status |
|---|---|---:|---|---|
| NSE CM-UDiFF | Format and archive pattern confirmed; direct 10–13 Nov ZIP retrieval inaccessible | 0 | BLOCKED | NOT_CAPTURED |
| NIFTY 50 CSV | Official historical export workflow confirmed; no date-selected file | 0 | BLOCKED | NOT_CAPTURED |
| NIFTY METAL CSV | Official historical export workflow confirmed; no date-selected file | 0 | BLOCKED | NOT_CAPTURED |
| FBIL USD/INR | 11–13 Nov values on NSE page; 19-Nov value on FBIL site | 0 | Not applicable to page display; CSV QA BLOCKED | PARTIAL_DISPLAY_ONLY |
| LME Copper Official | Official product/price pages; historical raw series requires login/registration | 0 | BLOCKED | NOT_CAPTURED |
| Westmetall | Secondary diagnostic only | 0 | Not admitted | SECONDARY_ONLY |

### Decision
- This follow-up improves official source-page evidence but does not meet C508 raw-data acceptance.
- Raw payload bytes captured in this follow-up: 0.
- C508 raw-data acceptance remains NOT_ACCEPTED; beta adjustment, NIFTY50/NIFTY METAL control regression, 20-session abnormal-volume baseline and event study remain NOT_RUN.
- No synthetic rows, guessed values, secondary substitutions, paid data or causal claims.
- Exact next admissible action: retrieve official raw files via an accessible public export/download path or existing authorized repository collector; preserve original bytes, retrieval timestamp/timezone, URL, SHA-256, schema and row-level QA. Do not dispatch a GitHub workflow or change production without explicit approval.
