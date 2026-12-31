# PRECISION-WIRES V11.3 — PART-110/88
Date: 2026-12-31 (IST)
Record type: Sanitized event-recency feature QA
Cost: INR 0

## Scope
A bounded check of three previously retained historical candidate observations. No new market-price data was acquired or reprocessed. Exact symbols, identifiers, proprietary screening details and per-name results are excluded from this public record.

## New official-source evidence
Three official NSE-hosted Q2 FY2026-27 integrated filings were checked. Their board/result approval dates preceded the common historical signal date (13-Nov-2026):
- Candidate cohort count: 3/3 pre-signal results.
- Calendar-day recency to signal: 7, 17 and 21 days.
- Range: 7–21 days; median: 17 days.
- No result approval date in this three-filing set falls inside the subsequent 16–20 Nov observation window.

## Accuracy / temporal-alignment improvement
- Adds a timestamped, pre-signal earnings-recency context field to the retained three-candidate observation cohort.
- Prevents treating these three Q2 result approvals as post-signal catalysts or allowing their information to be misrepresented as future information.
- This is a temporal feature/label-alignment correction only. It does not prove that no other issuer event occurred, and it does not establish predictive accuracy, causality, precision, recall, or generalization.

## Acceptance boundary
- NEW PASS: 3/3 official NSE-hosted Q2 result approval dates verified before the signal date.
- NEW reproducible feature: event age in calendar days = signal date minus result approval date; values 7, 17, 21; median 17.
- HOLD: PIT/ISIN admission, MII membership, lawful raw-data processing, cost-aware replay/backtest, and out-of-sample validation.
- G0 remains BLOCKED / approval provenance UNVERIFIED. No NSE data acquisition, endpoint probing, raw archive processing, workflow dispatch, simulation, backtest, production change, merge or spend.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 x 12), IPO-PLX V2 and separate GCR unchanged.

Decision: PART110_88_PRE_SIGNAL_EARNINGS_RECENCY_3_OF_3__EVENT_AGE_7_17_21_DAYS__NO_PREDICTIVE_ACCURACY_CLAIM__G0_BLOCKED__NO_BACKTEST__INR0
