# PRECISION-WIRES Research Verification 106 — Part-75
Date: 19-Dec-2026 (Asia/Kolkata)
Scope: bounded high-impact validation of the 18-Dec session already present in Library and Run #614. No Engine A–E / CORE-672 rebuild.

## Continuity / reuse
- Re-read current Master Continuity Ledger (Part-74 correction commit `f49db0adb13437fbf429238e7bfa8ad2cbc190e8`) and Part-73 report/manifest/QA from commit `b7aab5fd103bc774d450e935b0ada78d5aa37792`.
- Reused Run #614 (`50448839432`), artifact `17294002956`, ZIP SHA-256 `c8e632e4c816b9d48696cf8300d0341942e93c94749be8b3be61013a8a287722`. The artifact contains the existing 200-session panel; no new workflow or engine run was started.
- Reused Library file `2026-12-18_Full_Bhavcopy.csv`, 405,026 bytes, SHA-256 `f483a67f0bff49c691be457e2910642993dd1d942a0584563191ac7b1f146ed2`.

## High-impact validation: 18-Dec exact EQ parity
- Library full bhavcopy: 3,582 rows, 15 columns, all dates `18-Dec-2026`; EQ rows = 2,803.
- Run #614 200-session panel rows on `2026-12-18` with EQ series = 2,803.
- Join on exact `SYMBOL + SERIES`: matched 2,803/2,803 (100.00%); Library-only = 0; panel-only = 0; duplicate EQ keys in either file = 0.
- Exact numeric parity checked across 11 fields: `OPEN_PRICE, HIGH_PRICE, LOW_PRICE, CLOSE_PRICE, LAST_PRICE, PREV_CLOSE, TTL_TRD_QNTY, TURNOVER_LACS, NO_OF_TRADES, DELIV_QTY, DELIV_PER`. Mismatches by field = 0 for all 11.
- Result: **PASS — 100% internal 18-Dec EQ row parity** between the user-saved Library bhavcopy and the existing Run #614 processed panel.

## High-impact identity audit: ISIN coverage gap
- Joined all 2,803 18-Dec EQ symbols to Run #614 `data/reference/security_master.csv` and the symbol-session coverage table.
- ISIN present: 2,438; ISIN missing/blank: 365 (13.02% of EQ-series symbols); coverage = 86.98%.
- The same 365 symbols are blank in both security master and symbol-session coverage. They are not silently inferred or assigned ISINs. Exception list: `research/results/part75_18dec_eq_missing_isin_symbols_20261219.json`.
- Many exceptions appear to be ETF/index/fund-like instruments by symbol naming, so this is explicitly an **EQ-series identity coverage gap**, not a claim that 365 ordinary operating-company shares are missing. Classification must be verified from official security master; no assumptions made.
- This gap is material for symbol/ISIN-safe candidate admission and point-in-time joins. Price/delivery parity PASS does not cure missing ISIN mapping.

## Official source provenance boundary
- Official NSE All Reports listing for 18-Dec-2026 shows `sec_bhavdata_full_18122026.csv` (395.53 KB), `BhavCopy_NSE_CM_0_0_0_20261218_F_0000.csv.zip` (204.86 KB), and `MTO_18122026.DAT` (129.21 KB): https://www.nseindia.in/all-reports
- The Library full bhavcopy is byte-hashed and structurally QA-checked, and now exactly reconciles to all 2,803 EQ rows/11 numeric fields in Run #614. However, raw official UDiFF ZIP bytes and separate MTO bytes were not acquired; official byte-identity, original retrieval receipt/time and MTO cross-file reconciliation remain UNKNOWN/PENDING.
- Official report page exposes the file listing, but raw `nsearchives.nseindia.com` payload access failed from this runtime due DNS resolution failure; no proxy source or guessed data was substituted.

## Production / maturity guard
- 11-Dec-2026 remains the latest fully matured H+5 cutoff evidenced in Part-73. 18-Dec is a market data session, not a matured H+5 outcome cutoff. No new matured return/precision claim is made.
- Run #614 final-selection state remains `PROVISIONAL_ONLY_FINAL_SELECTION_BLOCKED` because `RISK_GEO_NOT_AVAILABLE` and `LIVE_INTRADAY_1M_FEED_MISSING` (HTTP 403, zero rows). Prospective release remains blocked.
- Production Top-30 unchanged; Rank 31–50 shadow-only. No selector, RANKING_SCORE, +1 PRESSURE_FADE, Engine A–E or CORE-672 changes. ₹0 spend; free official sources only; no synthetic data or fabricated timestamps.

## Part-75 decision
`PASS_INTERNAL_18DEC_EQ_PANEL_PARITY__BLOCKED_365_EQ_SERIES_ISIN_MAPPINGS_AND_OFFICIAL_UDIFF_MTO_RAW_PROVENANCE__NO_PRODUCTION_RELEASE`

## Next bounded high-impact task
Resolve the 365 missing EQ-series ISIN mappings against the official NSE CM-MII Security File and acquire the official 18-Dec UDiFF ZIP plus `MTO_18122026.DAT`; hash/receipt/row QA and cross-reconcile without re-running historical engines. Keep candidate release fail-closed until identity and risk/live-data gates pass.
