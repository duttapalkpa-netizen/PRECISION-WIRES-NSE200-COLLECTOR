# PRECISION-WIRES V11.3 — Nightly Rotation Review
**Date:** 19-Dec-2026 | **Status:** PARTIAL; no historical performance PASS.

## Ultimate 2% / 5% / 10% / 15% / 20% Stock-Capture Alert
Fully matured, independently reconciled unique-symbol hit/miss/denominator/capture-rate for +2 H+1, +5 H+1, +10 H+3, +15 H+3 and +20 H+5: **UNKNOWN / NOT VALIDATED**. Previous Part-71 counts are row-level shadow only (TP 693/3,000; 1,265/3,000; 540/3,000 for +5/+10/+15; +20 TP 563/3,000); Part-88 leaves H+3/H+5 maturity/censor partition unresolved. Do not treat these as unique-symbol capture or profitable trade rates.

### 18-Dec-2026 daily EQ mover scan (not selector capture)
Recovered Library copy: `2026-12-18_Full_Bhavcopy.csv`, 2,803 EQ rows / unique symbols. Close-to-prev-close threshold counts: +2 373, +5 75, +10 10, +15 4, +20 1. Intraday-high touch counts: +2 1,144, +5 231, +10 38, +15 17, +20 2. 372 symbols closed in the inclusive +2% to +20% band; ATOMBERG closed +40.21% outside the band but crossed +20%. These are daily mover counts, not selector recall. Local source-file SHA-256: `f483a67f0bff49c691be457e2910642993dd1d942a0584563191ac7b1f146ed2`. Derived 372-row register SHA-256: `f8398a4b07cdbc0ec1c8c544246461a4cea4ec5042dd71a42998896e8da8d9a3`. Original retrieval receipt/URL/time is missing; provenance remains PARTIAL.

## Three independent tracks
- **V11.4:** PARTIAL / SHADOW ONLY / NOT VALIDATED. Part-88 raw-vs-eligible parity and maturity/censor blockers remain; fixed rolling backtest NOT_READY.
- **V11.3 cost-aware replay:** UNKNOWN / NOT_AUTHORIZED; no approved execution assumptions or reconciled replay.
- **GCR:** PAUSED / BLOCKED; no GCR work performed.

H+3 State calibration UNKNOWN until >=50 fully matured observations. No threshold reduction.

## Alert outcome and comparison
19-Dec is Saturday; the morning automation run is recorded complete, but its alert body/cohort was not returned. The prior 18-Dec nightly list was for Monday 21-Dec and is not mature yet. Candidate outcomes/adverse excursion remain PENDING/UNKNOWN. Compared with 18-Dec review, the 18-Dec EOD Bhavcopy is now available as a Library copy and 2,803 EQ daily rows have been scanned; PIT universe, original retrieval receipt and selector decision trace remain missing. No new walk-forward validation; Part-89 readiness gates still block it.

## 18-Dec mover discovery / cause audit
Top close movers: ATOMBERG +40.21%, DHRUV +19.98%, CCCL +19.93%, KRSNAA +15.39%, BLUECOAST +13.81%, PRISMOYO +12.92%, GLFL +11.76%, MANAKALUCO +11.47%, SPMLINFRA +10.03%, HTEL +10.03%. Cause chronology, official announcement and surveillance cross-check, PIT eligibility and decision trace not completed: root cause UNKNOWN; no filter/engine blame.

## Best 3 Stocks per Target
Historical winners and prospective target-specific Best-3 for +2/+5/+10/+15/+20: **UNKNOWN / BLOCKED**. No independently validated symbol-level target ranking.

## Next-Session Top-5 Prospective Stock Picks — Monday 21-Dec-2026
All provisional, research-only; as-of 18-Dec EOD, exact quote/retrieval timestamp unavailable; no calibrated probabilities. 18-Dec EOD evidence:
1. **MBL Infrastructure — MBLINFRA**, close ₹23.91, +3.78%, high +4.99%, volume 1,492,287, delivery 81.94%; prior scan RVOL20 9.27x / 20D +14.68%. +2% first, +5% conditional. Risk: extension; invalidate below ₹23.10.
2. **Patel Retail — PATELRMART**, ₹250.48, +0.07%, high +1.88%, volume 71,714, delivery 47.77%; prior scan RVOL20 2.69x / 20D +6.99%. +2% conditional. Risk: modest traded value; invalidate below ₹245.
3. **Borana Weaves — BORANA**, ₹259.65, +0.69%, high +4.25%, volume 187,521, delivery 42.55%; prior Run #602 candidate, RVOL20 3.96x. +2% conditional. Risk: intraday reversal; invalidate below ₹249.98.
4. **Sun Pharmaceutical Industries — SUNPHARMA**, ₹2,170.80, +4.62%, high +4.87%, volume 8,564,430, delivery 58.88%. +2% first, +5% conditional. Risk: post-move extension; invalidate below ₹2,069.
5. **Marathon Nextgen Realty — MARATHON**, ₹427.05, -0.01%, high +2.72%, volume 43,635, delivery 43.95%; prior scan RS5 positive but 20D return negative. +2% conditional, H+3. Risk: weak trend/liquidity; invalidate below ₹424.

All +10/+15/+20 scenarios are UNVERIFIED / LOW EVIDENCE. CROMPTON not promoted because secondary discovery found two post-close tax-demand notices on 18-Dec (post-move risk, not a predictive catalyst). EASEMYTRIP closed -1.59%; NIRAJISPAT's ₹6.04 lakh turnover was too thin for this shortlist.

## Prior lessons applied
- Exact Decimal / float-rounding lesson retained; H+3/H+5 maturity partition still open.
- Part-70 no incremental factor edge retained; no weight or threshold change.
- Part-89 source-coverage/PIT gate applied; no rolling backtest launched.
- Live-feed 403 lesson applied; no live quote assumed.

## Next actions (max 3)
1. Recover 19-Dec morning alert body and exact cohort; acceptance: symbol/cutoff/hash join; artifact `daily_alert_outcome_reconciliation_20261219.json`; blocker: automation record has no returned report body.
2. Recover 18-Dec raw NSE receipt and validate mover causes; acceptance: URL, retrieval timestamp/timezone, SHA-256, schema, row count, PIT ISIN and announcements/surveillance reconciliation; artifact `nse_20261218_eod_provenance_and_mover_cause_qa.json`; blocker: source receipt and decision trace missing.
3. Resume weekly validation only after Part-95's two raw-session gaps (2026-02-01, 2026-11-08), >=20 warm-up sessions, PIT universe and matured H+1/H+3/H+5 pass; artifact `part96_weekly_validation_readiness.json`; blocker: original archives absent and official retrieval blocked.

## Selection Failure & Missed-Winner Root-Cause Audit
False positives: UNKNOWN (alert cohort unavailable). Missed winners: daily movers counted, but PIT eligible universe and selector trace absent; same-universe contrast BLOCKED. No new causal lesson ID; existing provenance/session-spine and label-maturity lessons remain open; no duplicate lesson.

## Daily Lessons-Learned & Research Integration Loop
New evidence adds a daily mover-count diagnostic only; no causal note or production change. Existing lessons carried forward, not marked accepted. No commit to main. This report and append are on the existing audit branch only. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. ₹0; free official sources only; no synthetic data, forward-fill, guessed mappings, fabricated timestamps, workflow dispatch or production admission.

**Sources:** NSE All Reports https://www.nseindia.in/all-reports ; NSE 2026 holidays https://www.nseindia.in/resources/exchange-communication-holidays ; MBL Infrastructure https://www.mblinfra.com/ ; NSE MBLINFRA quote https://www.nseindia.in/get-quote/equity/MBLINFRA/MBL-Infrastructure-Limited .
