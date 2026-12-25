# GCR Continuation 490 — H0 publication-time and NSE-session reconciliation
Date: 2026-12-08
Part: Research Verification 90, Part 4

## 1. Preflight and scope
- Reopened Master Continuity Ledger, C489 company-level evidence ledger, C485 event-study report and C487 raw NSE stock-window validation.
- Rechecked Library `/GCR` and `/GCR Trade Data/United Arab Emirates/`. Four UAE FY2025-26 trade workbooks remain present; `DGCIS_DATA (1)-(4).csv` remain Peru files, not UAE TIA receipts.
- Reused C485's 9-row stock/index-relative results and C487's raw NSE stock-file validation. No PASS event-window data were recollected or recalculated.
- Scope restricted to whether the three C485 publication dates can be aligned to the NSE cash session. Reference cash close used for comparison: 15:30 IST.

## 2. Timestamp reconciliation
### Event 1 — HPCL, 11-Jun-2026
- Reuters syndicated article reports HPCL's 4m-barrel UAE Murban purchase for August delivery from Totsa and Mercuria.
- MarketScreener Hong Kong displays 14:43 HKT; MarketScreener's US edition displays 02:43 EDT. Both convert to 12:13 IST on 11-Jun-2026.
- 12:13 IST is before the 15:30 IST cash close by 3h17m. Same-session H0 = 11-Jun-2026 is supported.
- C485 H+1/H+3/H+5 descriptive returns remain usable as same-session date-anchored observations. Cargo proof remains secondary trade-source reporting, not issuer filing.

### Event 2 — IOC, 29-Jul-2026
- Reuters article page displays “July 29, 2026 9:33 AM” and reports IOC purchased 2m barrels of Abu Dhabi Upper Zakum for end-August loading.
- The displayed time has no timezone in the accessible Reuters page. No timezone is inferred.
- Therefore the exact relation to the 15:30 IST cash close cannot be established from the captured source. Same-session H0 remains unverified. If the timestamp is IST, it is before close; if it maps to a timezone where the publication was after the NSE close, H0 would need to shift to the next trading session.
- Keep 29-Jul-2026 as a date-only provisional anchor, preserve the existing C485 numeric returns as date-anchored descriptive values, and mark their event-session alignment PARTIAL/UNKNOWN. Do not shift H0 or recalculate H+1/H+3/H+5 by assumption.

### Event 3 — HPCL, 13-Aug-2026
- Economic Times Reuters-syndicated article explicitly displays “Last Updated: Aug 13, 2026, 09:50:58 AM IST”.
- 09:50:58 IST is before the 15:30 IST cash close by 5h39m. Same-session H0 = 13-Aug-2026 is supported.
- Only the 3m barrels of Murban (2m BP + 1m PetroChina) are classified as UAE-grade in this event. The separate 1m-barrel Oman cargo is excluded.
- C485 H+1/H+3/H+5 descriptive returns remain usable as same-session date-anchored observations.

## 3. Reconciliation matrix
| Event | Published time | NSE session relation | H0 decision | C485 window |
|---|---|---|---|---|
| HPCL 11-Jun | 12:13 IST (dual-zone corroboration) | Pre-close | Same-day H0 supported | Session-aligned descriptive |
| IOC 29-Jul | 09:33 AM; timezone absent | Unknown | Date-only provisional H0 | Session alignment partial |
| HPCL 13-Aug | 09:50:58 IST | Pre-close | Same-day H0 supported | Session-aligned descriptive |

## 4. Decision
- 2 of 3 event windows have supported same-session H0 alignment.
- 1 of 3 (IOC 29-Jul) remains unresolved solely because the source does not state the timezone. C485's numeric outputs are preserved unchanged; their session interpretation is qualified.
- This is not causal identification. Returns remain simple stock return minus index return / sector-index return, descriptive only. No issuer-primary cargo filing, importer-level TIA receipt, raw daily index OHLC custody or causal counterfactual is added by this task.
- GCR remains PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.

## 5. Reproducible output
- CSV: `data/gcr/GCR_EVENT_H0_PUBLICATION_SESSION_RECONCILIATION_20261208.csv`
- 3 event records; source timezone, IST normalization, close relation and H0 decision captured.
- SHA-256: 7ec64de3130af029b388720f8072fee3fc6e2c95d7d15cf2b231ec1a68c3a97a
- Report: `docs/GCR_CONTINUATION490_H0_PUBLICATION_TIME_NSE_SESSION_RECONCILIATION_20261208.md`
- Companion CSV SHA-256: `7ec64de3130af029b388720f8072fee3fc6e2c95d7d15cf2b231ec1a68c3a97a`.

## 6. Sources
- Reuters / MarketScreener HK and US editions, HPCL 11-Jun-2026: https://hk.marketscreener.com/news/indian-refiners-bolster-crude-lpg-supplies-despite-iran-conflict-ce7f5cdbd18ff423 ; https://www.marketscreener.com/news/indian-refiners-bolster-crude-lpg-supplies-despite-iran-conflict-ce7f5cdbd18ff423
- Reuters, IOC 29-Jul-2026: https://www.reuters.com/business/energy/uaes-adnoc-sells-crude-premiums-asian-refiners-seventh-tender-sources-say-2026-07-29/
- Economic Times / Reuters, HPCL 13-Aug-2026: https://economictimes.indiatimes.com/industry/energy/oil-gas/hpcl-buys-4-million-barrels-of-middle-eastern-crude-traders-say/articleshow/133197659.cms

## 7. Invariants
₹0; public sources only; no external contact, no paid data, no fabricated timestamps, no timezone inference, no issuer allocation from HS8, no source-class promotion. C485/C487 PASS outputs unchanged. No production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0 or fixed cohort changes; no workflow dispatch or PR merge. UNKNOWN neither PASS nor FAIL.