# PRECISION-WIRES Research Verification 106 — Part-42
Date: 17-Dec-2026 (Asia/Kolkata)
Scope: direct 2%–20% swing-stock discovery; observation-only

## Mandatory continuity preflight
- Read current Master Continuity Ledger through Part-41 (blob `ce405b914da5974b4aa338b79aef21b5c4bf690e`).
- Read Part-41 report, QA and manifest; reused all completed PASS work.
- Read 16-Dec Nightly Review (run #498 / artifact 17017842403) and its ranked candidates, security master, market context, 672 diagnostics summary and walk-forward outputs.
- Skipped 200-session rebuild, symbol rename/ISIN investigation, Macro-Geo expansion, GCR, and any production/workflow changes.

## Why this Part-42 work is highest-value
The 16-Dec review showed low row recall and unreconciled JSON/CSV metrics; full-universe missed-winner attribution remains blocked. The immediate value is to produce a clean same-cutoff candidate shortlist from the existing 3,027-row ranked file, not spend another cycle on low-impact identity archaeology.

## Candidate construction (research-only; does not alter production ranking)
Source: retained GitHub Actions run #498, artifact #17017842403, ZIP `precision-wires-adaptive-498.zip`. Latest full EOD date in artifact: 2026-12-16. Applied: DATA_CONFIDENCE=HIGH; HISTORY_DEPTH>=150; STATE=EXPANSION_READY; EMA20>EMA50; RVOL20>=1.5; RS5>0; RET20_PCT<=12; DELIV20_AVG>=30; symbol must match the artifact's retained security_master ISIN. Result before manual review: 22 symbols. Excluded MTNL from the top list because latest delivery was reported far below its 20-session average despite a volume surge. Removed known invalid/unverified top-rank cases ONIXSOLAR and NIRAJISPAT per the 16-Dec review.

## Provisional top-five watchlist
| Rank | Symbol | 16-Dec close ₹ | Risk-adjusted score | RVOL20 | 20D return | 20D avg delivery | RS5 | Expansion score |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | PATELRMART | 253.49 | 78.06 | 2.69x | 6.99% | 37.29% | 9.62 | 85.71 |
| 2 | KOLTEPATIL | 500.25 | 75.96 | 4.14x | 8.74% | 43.14% | 7.83 | 77.67 |
| 3 | BLS | 248.37 | 75.12 | 41.55x | 9.05% | 44.44% | 7.17 | 76.41 |
| 4 | MARATHON | 429.80 | 71.95 | 5.79x | -1.41% | 59.99% | 2.23 | 74.44 |
| 5 | CENTUM | 4738.90 | 70.76 | 2.00x | 5.48% | 35.91% | 8.95 | 75.64 |

### Interpretation
- PATELRMART: strongest composite; first +2% scenario, but near its 52-week high; fresh breakout confirmation required.
- KOLTEPATIL: strong trend/volume, but already +7.20% on 16-Dec; do not chase, wait for a hold/retest.
- BLS (BLS International Services; not BLSE): volume shock and +5.21% on 16-Dec; continuation possible but exhaustion risk is high.
- MARATHON: less extended on 20D basis, elevated relative volume and strong delivery context; needs fresh resistance confirmation.
- CENTUM: strong trend and relative strength; valuation warning (NSE quote page flags trailing PE >50) and prior large move require caution.

The target scenarios are conditional observation labels, not calibrated probabilities. This run does not support a defensible per-stock +10%, +15% or +20% probability. Treat +2% as the first scenario; +5% as conditional extension; +10%–20% as low-frequency tail outcomes only after new confirmation.

## Hard blockers retained
- `live_1m_status.json` reports `BLOCKED_SOURCE_ACCESS_403`, zero rows and zero symbols. Therefore no fresh intraday quote, order-book confirmation, live 1% confirmation/invalidation or current-session price is accepted.
- Run #498 ZIP has no per-file original NSE URL/retrieval receipt/source timestamp manifest; usage/provenance boundary remains unresolved. Candidate panel is exploratory, not source-provenance accepted.
- 16-Dec market context: NIFTY 50 -0.90%, NIFTY BANK -1.30%, INDIA VIX +2.33%; adverse risk backdrop.
- 16-Dec walk-forward metrics JSON/CSV mismatch and H+1 missing-label rows remain open. No calibrated probability claims.
- Active/eligible PIT membership and per-symbol dated status are not established by the artifact's 3-column security master. ISIN join is an identity anchor only.

## Immediate execution gates for the next session
1. Refresh official EOD/market data and current quote; require successful source response, timestamp and exact symbol+ISIN match.
2. Only retain a name if it holds above its prior breakout/trigger level with RVOL >=1.5 and delivery not materially below its own 20-session baseline.
3. Reject price gaps that leave less than 2% room to first resistance; do not chase already-expanded names.
4. Keep stop/invalidation based on current structure; no fixed stop is prescribed from stale 16-Dec data.
5. Mature and score H+1/H+3/H+5 separately; distinguish intraday high-touch, close-to-close and executable returns.

## Decision
`PART42_RESEARCH_ONLY_FIVE_STOCK_SHORTLIST_CREATED_FROM_RUN498__LIVE_FEED_403_AND_SOURCE_PROVENANCE_BLOCKERS_RETAINED__NO_ACTIONABLE_FINALISTS__NO_PRODUCTION_CHANGE`.

₹0; no paid APIs, no external contact, no workflow dispatch, no synthetic data, no guessed timestamps, no change to Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E or IPO-PLX V2.0.