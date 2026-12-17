# Research Verification 106 Part-52
Date: 17-Dec-2026

## Continuity preflight
Re-read Master Continuity Ledger through Part-51 (blob 062519c240552fb1a8c299bdde4f0ad9e5fd4c57), Part-51 report, QA and corrected manifest. Reused Run #498 / artifact #17017842403, 3,027-row ranked universe, canonical 200-session panel ending 16-Dec, Part-47 22-row cohort and Part-48 risk gate. No history rebuild, CORE-672 or Engines A-E rerun, or repeated candidate selection.

## Full Bhavcopy and MTO reconciliation
Parsed MTO_17122026.DAT and joined 17-Dec Full Bhavcopy by SYMBOL+SERIES. All 2,808 EQ rows joined. Traded quantity exact: 2,808/2,808. Deliverable quantity exact after numeric normalization: 2,808/2,808. Delivery percentage within 0.01 percentage point: 2,808/2,808. All 22 Part-47 candidates match all three fields. This is internal cross-report consistency PASS only; original NSE URL/retrieval receipt remains absent, so official provenance UNKNOWN.

## Market surveillance cross-check
Bulk report: XPROINDIA only overlap. MICROCURVES TRADING PRIVATE LIMITED BUY 136,687 @ 1,378.94 and SELL 136,687 @ 1,380.20; EQUITY INTELLIGENCE INDIA PRIVATE LIMITED SELL 143,535 @ 1,364.25. No intent/net accumulation inferred. Existing XPROINDIA REJECT_DELIVERY_FADE retained.
Block report: zero overlap.
Short-selling report is dated 16-Dec, not 17-Dec. Five cohort overlaps: BLS 10, XPROINDIA 10, BELRISE 1, SAMHI 1, MOTHERSON 2 shares. Low-weight prior-day context only.
Security list: 15/22 in 20% price band; 7/22 marked No Band. A band is a trading constraint, not bullish evidence.

## Limitations
52-week high/low file is corporate-action-adjusted; it cannot be directly compared with unadjusted Bhavcopy close without adjusted prices. AIRPRO is SM in 18-Dec band-change file but ST in 17-Dec 52-week file; series mismatch remains UNKNOWN. Circuit file is aggregate-only; no symbol mapping.

## Decision
60-100 remains ACTIVE priority; 41-59 DEFERRED; 1-40 PARKED. Hard gates override score. SAMHI and TARC remain observation-only; target-qualified candidates 0; actionable finalists 0. No candidate promoted. 18-Dec Full Bhavcopy remains missing.
Decision: PART52_MTO_FULL_EQ_CROSSCHECK_PASS_2808_OF_2808__22_CANDIDATE_CROSSCHECK_PASS__XPROINDIA_EXISTING_REJECT_RETAINED__BLOCK_ZERO__SHORTSELLING_PRIOR_DAY_LOW_WEIGHT__NO_PROMOTION__18DEC_EOD_BHAVCOPY_MISSING.
Next input: original sec_bhavdata_full_18122026.csv or archive containing it, with source URL/retrieval receipt if available. INR 0; no paid API, external contact, synthetic data, fabricated timestamps, automated NSE collection, workflow dispatch or production changes. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A-E and IPO-PLX V2.0 unchanged.
