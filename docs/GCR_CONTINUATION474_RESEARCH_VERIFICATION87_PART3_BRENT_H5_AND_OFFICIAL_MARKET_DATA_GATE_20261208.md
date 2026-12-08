# GCR Continuation 474 — Research Verification 87, Part 3
Date: 2026-12-08
Scope: Complete the next event-window acquisition/validation step for the 26-Oct-2026 BPCL Russian-crude sourcing event. Reuse Part 1/2 evidence; do not repeat earlier trade, issuer or H+0 work.

## Event-window alignment
- Event H+0: Monday 26-Oct-2026; publication timestamp used in Part 2: 2:33 PM IST (secondary Reuters-syndicated report).
- Expected NSE sessions after H+0: H+1 Tue 27-Oct; H+2 Wed 28-Oct; H+3 Thu 29-Oct; H+4 Fri 30-Oct; H+5 Mon 02-Nov-2026.
- H+5 therefore maps to 02-Nov-2026, not 03-Nov. 03-Nov is an additional H+6 check only if needed.

## Commodity leg — EIA Brent daily spot
Official EIA daily table provides the complete Brent control sequence for the event window:
| Session | Date | Brent USD/bbl | Change vs H+0 (26-Oct: 128.12) |
|---|---|---:|---:|
| H+0 | 26-Oct | 128.12 | baseline |
| H+1 | 27-Oct | 123.10 | -3.9182% |
| H+2 | 28-Oct | 119.20 | -6.9622% |
| H+3 | 29-Oct | 115.28 | -10.0219% |
| H+4 | 30-Oct | 120.15 | -6.2232% |
| H+5 | 02-Nov | 107.39 | -16.1801% |
- These are EIA Brent spot observations, not Urals/Dubai/Oman differentials, refinery landed cost, or BPCL's realized crude acquisition price.
- The commodity leg is now captured through H+5. It shows a sharp Brent decline over the same window; it does not by itself establish why BPCL or peer shares moved.

## Official market-data acquisition attempts
- NSE official All Reports identifies CM-UDiFF Common Bhavcopy Final (ZIP) as the current cash-market report; legacy CM Bhavcopy CSV is discontinued from 08-Jul-2024.
- Exact official archive file pattern is `https://nsearchives.nseindia.com/content/cm/BhavCopy_NSE_CM_0_0_0_YYYYMMDD_F_0000.csv.zip`. The six event-window URLs for 27, 28, 29, 30 Oct and 02, 03 Nov 2026 were formed from this documented pattern. Direct ZIP retrieval through the available web reader failed (binary archive not accessible); no downloaded bytes, checksum or rows are claimed.
- NSE Indices official Historical Data page explicitly lists NIFTY ENERGY and offers date-range CSV output. The index selection/date query could not be submitted or exported in this session; NIFTY ENERGY/NIFTY 50 observations remain NOT_CAPTURED.
- RBI official Reference Rate Archive has USD selector, date-range controls and Excel export. No date-range export bytes were retrievable in this session; USD/INR reference-rate rows remain NOT_CAPTURED.
- RBI's 05-Nov-2026 foreign-exchange turnover release contains merchant/interbank turnover for 26–30 Oct, but it is turnover in USD millions, not a USD/INR exchange-rate series. It is not substituted for FX rate data.

## Library recheck
- Rechecked Library for the exact post-event BPCL/IOC/HPCL/MRPL bhavcopy rows, NIFTY ENERGY/NIFTY 50 event-window payload and RBI USD/INR event-window export. No exact post-event daily panel/export was returned.
- Existing NSE MASTER FILE 4 still ends 26-Oct-2026 and cannot supply H+1 onward. Existing FX evidence register correctly marks official source identity PASS but raw payload NOT_CAPTURED; experimental mirror data is excluded.

## Acceptance
- Event-session alignment H+1/H+3/H+5: VERIFIED as 27-Oct / 29-Oct / 02-Nov 2026.
- Brent H+0 through H+5: CAPTURED from official EIA; H+5 Brent change -16.1801% vs H+0.
- NSE UDiFF source route and filename pattern: VERIFIED; event-window archive bytes/rows/hash NOT_CAPTURED.
- NIFTY ENERGY/NIFTY 50: official portal/index identity VERIFIED; date-range payload NOT_CAPTURED.
- RBI USD/INR: official archive route VERIFIED; date-range payload NOT_CAPTURED. RBI FX turnover release is not an FX rate.
- Stock H+1/H+3/H+5 and market-adjusted abnormal returns: NOT_TESTED.
- Event-caused company/stock impact: UNKNOWN. No causal attribution or trading signal.
- Part 3 result: PARTIAL; the commodity leg is complete, synchronized stock/index/FX event study is blocked by missing official payload bytes.

## Next single action
Run the official NSE/RBI download from an environment that can retrieve their archive/export files (or ingest user-provided official ZIP/CSV/XLS exports): 27-Oct, 28-Oct, 29-Oct, 30-Oct and 02-Nov UDiFF CM bhavcopies; NIFTY ENERGY and NIFTY 50 daily OHLC for 26-Oct–02-Nov; RBI USD reference-rate observations for 26-Oct–02-Nov. Save raw bytes and source URLs, calculate SHA-256, validate trading dates/duplicates/symbol-series/units, then compute BPCL/IOC/HPCL/MRPL returns and market-adjusted H+1/H+3/H+5. Do not repeat 05–26 Oct retrieval.

## Constraints
₹0; official/free sources only; no paid API/subscription, no external contact, no synthetic data, no inferred issuer-level HS8 allocation, no fabricated timestamps. UNKNOWN neither PASS nor FAIL. Fixed 63-country cohort and V11.3 production invariants unchanged. No production integration, ranking change, PR merge or trade recommendation.