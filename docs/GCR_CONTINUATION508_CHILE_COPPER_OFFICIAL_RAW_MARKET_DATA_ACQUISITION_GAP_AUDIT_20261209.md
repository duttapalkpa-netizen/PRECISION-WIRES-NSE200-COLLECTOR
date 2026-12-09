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
