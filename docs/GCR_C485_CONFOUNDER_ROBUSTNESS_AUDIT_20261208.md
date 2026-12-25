# GCR C485 — Independent Confounder & Robustness Audit
Date: 2026-12-08 (Asia/Kolkata)
Scope: Three existing UAE crude event windows; BPCL, IOC, HINDPETRO; H+1/H+3/H+5 retained C485 outputs.
Status: PARTIAL / NOT_CAUSAL / NOT_ACCEPTED

## 1. Preflight and reuse
- Re-read the Master Continuity Ledger through C490 and reused C485's 9-row market/sector-relative return panel without changing its values.
- Reused the existing Library `/NSE/NSE_master_bhavcopy_merged_full-1.csv` (666,867 rows; 208 distinct sessions, 2025-12-01 through 2026-10-05), SHA-256 `e65146b4d466eec988d0d3b92a31d6f3b7acd316c45535ef283eafa2183781ce`.
- The retained panel contains all 3 symbols on all 3 event dates and 20 prior EQ observations per symbol/event (9/9 event-symbol rows complete for this bounded pre-event diagnostic).
- No raw NSE files were downloaded; no completed C485/C487 calculations were repeated.

## 2. Pre-event confounder diagnostics
Pre-event return is close-to-close ending on the last session before H0 (excludes H0); pre-5 uses the preceding 5 sessions and pre-20 uses the preceding 20 sessions. H0 volume is compared with the arithmetic mean of those 20 prior sessions. Delivery change is H0 delivery percentage minus the 20-session mean, in percentage points.

| Event | Mean pre-5 return | Mean pre-20 return | Mean H0 volume / pre-20 mean | Mean H0 return | Mean delivery change |
|---|---:|---:|---:|---:|---:|
| HPCL Murban 11-Jun | -2.3894% | -3.4941% | 1.1646x | -1.6084% | +5.9590 pp |
| IOC Upper Zakum 29-Jul | +0.8753% | +2.7583% | 0.7012x | -1.1603% | +7.5492 pp |
| HPCL Murban tender 13-Aug | -1.5932% | -0.5324% | 0.9291x | +0.2509% | +7.5898 pp |

Interpretation:
- 11-Jun cohort entered H0 after a broad negative pre-trend; its later positive benchmark-relative returns may include reversal/mean-reversion effects. The event cannot be isolated from that pre-trend with this design.
- 29-Jul cohort had positive average pre-event trend and H0 was negative on average; H0 volume averaged only 0.70x the preceding 20-session mean, not a broad volume-confirmation signature.
- 13-Aug cohort had a negative 5-session pre-trend; H0 average return was near flat and H0 volume averaged below its 20-session mean. The later negative relative returns are not a clean event-only effect.
- Delivery percentage was above the preceding 20-session mean in all three event cohorts on average. This is descriptive delivery-mix context, not proof of accumulation or informed buying.

## 3. Benchmark robustness of existing C485 returns
The C485 fields are simple stock return minus same-window NIFTY 50 return and stock return minus same-window NIFTY Energy return. They are descriptive differences, not regression-adjusted abnormal returns or causal estimates.

| Event | Horizon | Mean vs NIFTY 50 | Mean vs NIFTY Energy | Cross-benchmark direction |
|---|---|---:|---:|---|
| 11-Jun | H+1 | +3.6492% | +4.1183% | Positive / positive |
| 11-Jun | H+3 | +5.4143% | +5.7287% | Positive / positive |
| 11-Jun | H+5 | +5.3610% | +5.0460% | Positive / positive |
| 29-Jul | H+1 | -0.8495% | -0.9221% | Negative / negative |
| 29-Jul | H+3 | +0.2020% | +0.3821% | Positive / positive, mixed across issuers |
| 29-Jul | H+5 | +0.4974% | +0.3405% | Positive / positive, mixed across issuers |
| 13-Aug | H+1 | -1.5473% | -1.3184% | Negative / negative on average |
| 13-Aug | H+3 | -2.6634% | -3.3630% | Negative / negative |
| 13-Aug | H+5 | -3.8333% | -3.1144% | Negative / negative |

The sign of the cohort mean is unchanged when switching between the two available benchmarks for all nine event-horizon combinations. This is a limited benchmark-choice sensitivity check only. It does not control for oil-price shocks, FX, company-specific news, refining margins, market beta, overlapping announcements, or selection/publication timing. At issuer level, the 29-Jul and 13-Aug cohorts are mixed at H+1; cohort means must not conceal that dispersion.

## 4. Robustness verdict / unsupported gates
- Retained-panel coverage for 9 event-symbol rows and 20 pre-event sessions each: PASS for this bounded diagnostic.
- H0 price/volume/delivery pre-trend diagnostics: PARTIAL; retained merged panel has no row-level source URL or retrieval timestamp, so provenance is not complete.
- Alternative benchmark direction check (NIFTY 50 vs NIFTY Energy): PASS as a descriptive sign-sensitivity check only.
- Matched non-event control group / estimation of expected returns: NOT_TESTED; no frozen matched-control design or beta estimation is present in retained evidence.
- Oil benchmark (Dubai/Murban/Brent), USD/INR event-window controls, crack spreads/refining margins, company announcements and overlapping-news controls: NOT_CAPTURED / NOT_TESTED in this retained panel.
- IOC 29-Jul publication timezone remains unresolved per C490; date-anchored event timing is PARTIAL.
- Small design: 3 events × 3 issuers. No inferential significance, causal identification, or generalized UAE-procurement stock-impact claim is supported.

## 5. Acceptance
C485 numeric outputs are preserved unchanged. This audit adds pre-event price/volume/delivery context and confirms that the direction of cohort-average relative returns is stable across the two existing benchmarks, but it does not eliminate confounding. No causal stock-impact claim is accepted.

Overall GCR remains PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE. TIA receipt and June/July/Aug FX raw payload remain NOT_CAPTURED; issuer-primary UAE-specific procurement quantity remains UNKNOWN; causal issuer-specific stock impact remains UNKNOWN.

## 6. Reproducibility
- New diagnostic CSV: `data/gcr/GCR_C485_CONFOUNDER_ROBUSTNESS_AUDIT_20261208.csv`
- CSV SHA-256: `185c35b2ac3f69d7b7a8e54b0d533653ff09501ab7985a7191c50c59b4dafed3`
- Input merged panel SHA-256: `e65146b4d466eec988d0d3b92a31d6f3b7acd316c45535ef283eafa2183781ce`
- Existing C485 output reused: `data/gcr/GCR_UAE_EVENT_MARKET_ADJUSTED_RETURNS_20261208.csv` (not modified).
- No workflow dispatch, PR, merge, or production integration. ₹0 spend; free/public evidence only. No synthetic rows, inferred timestamps, source promotion, HS8 issuer imputation, or changes to Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, or IPO-PLX V2.0. UNKNOWN remains neither PASS nor FAIL.