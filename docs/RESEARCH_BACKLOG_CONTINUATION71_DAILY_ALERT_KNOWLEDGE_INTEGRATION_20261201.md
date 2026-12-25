# Continuation 71 — Daily Alert Knowledge Integration (2026-12-01)

## Scope and provenance
This is a user-directed research-backlog integration note based on the supplied 1-Dec-2026 alert knowledge note and the existing repository evidence for `PW-LSN-20261125-001`. It records research requirements and statuses; it does not claim that the listed regression tests have been implemented or passed. The user explicitly authorized this specific update to the public repository on 2026-12-01.

## Existing immutable lesson updated — PW-LSN-20261125-001
Status remains **OPEN / UNRESOLVED**. Existing root cause remains confirmed: the prospective tracker can count raw sorted date rows instead of distinct official NSE trading sessions, and matured flags can be present without a populated `OUTCOME_LAST_DATE`. No new lesson ID is created.

### Required calendar/maturity contract
- A count of 200 date labels is not evidence of 200 valid NSE trading sessions. The supplied audit note records 13 NSE holiday dates incorrectly counted as sessions; this remains an alert-derived observation pending raw-artifact re-verification.
- Official NSE session spine is mandatory. Holiday, duplicate, missing, or non-session dates cannot advance horizon maturity.
- For each cutoff, H+1/H+3/H+5 must resolve to the exact next 1/3/5 valid exchange sessions.
- `MATURED_T1/T3/T5=true` is rejected unless the corresponding expected horizon end date and `OUTCOME_LAST_DATE` are populated and exactly reconcile.
- Expected regression artifact: `calendar_aware_tracker_regression.json`.
- Acceptance requires official session spine, exact horizon maturity dates, populated outcome date, reproducible test log, source/vintage, dataset/config/code hashes, denominator reconciliation, and independent verification.

## Active research backlog — priority order
1. Calendar-aware session spine and outcome-maturity regression; keep `PW-LSN-20261125-001` OPEN / UNRESOLVED until artifact acceptance.
2. Target-wise numerator/denominator reconciliation for +2%, +5%, +10%, +15%, +20%; separately count unique symbols and signal rows.
3. Full eligible-NSE-universe point-in-time decision ledger at the identical alert cutoff, including inclusion/exclusion, per-symbol/per-filter trace, ranks, source timestamps, and code/config hashes. Expected artifact: `point_in_time_decision_ledger_audit.json`.
4. Full-universe missed-winner and false-positive reconciliation. Separate intraday high-touch, close-to-close hit, and executable trade outcome. Expected artifacts: `universe_missed_winner_reconciliation.json` and `missed_winner_root_cause_audit.json`. Without a complete universe ledger and per-symbol decision trace, attribution remains UNKNOWN.
5. Observation-only chronology reviews: RATNAVEER's reported 21-Nov official supply-commitment information is a SUPPORTED pre-move lead, not causal proof; MTARTECH's SpaceX/Bloom Energy-related coverage is reported as post-move discussion pending timestamp and exchange-clarification chronology; HEGAM, DHANBANK, AFCONS, SYNCOMF, TEJASNET and DENTA remain without a confirmed pre-move official catalyst in the supplied evidence. No production rule may be inferred from these cases.
6. Convert each confirmed lesson into leakage-safe out-of-sample tests, with cutoff-time feature freeze and no look-ahead.

## Three-engine separation
- **A — V11.4 Historical Behavioural Selector:** NOT VALIDATED. Do not accept metrics until holiday/session, maturity, identity, target-wise denominator, unique-symbol/signal-row and serialization reconciliations pass.
- **B — V11.3 Cost-aware Trade Replay:** UNKNOWN / NOT_AUTHORIZED. No return, win-rate, or drawdown claims until user-approved execution assumptions and independent replay exist.
- **C — GCR:** UNKNOWN / BLOCKED. Macro-Geo P0 remains 6/8 and synchronized vintage-aligned macro/sector/stock/outcome panel is incomplete. No GCR boost.

## Prospective candidate admission
- Supplied alert note reports 0 qualified and 0 provisional candidates for 2-Dec-2026.
- Do not recycle the seven 30-Nov raw symbols without fresh continuation evidence.
- QUALIFIED requires fresh official price/time, price-volume, relative strength, sector, liquidity, catalyst and risk evidence.
- Do not fill five slots with stale or weak symbols.

## Safeguards and acceptance
- Research spend ₹0; free official sources only.
- No synthetic data, forward-fill, guessed mapping, fabricated timestamps, or look-ahead leakage.
- Reuse existing PASS evidence; do not rerun unchanged accepted work.
- Append evidence to immutable lesson IDs; do not create duplicate lessons.
- Every audit job must be bounded to at most 10 minutes.
- No user-approved change was made to Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0, thresholds, or production integration.
- Repository is public; this specific public commit was explicitly authorized by the user.
- UNKNOWN is neither PASS nor FAIL. Acceptance requires reproducible artifact, source/vintage, dataset/config/code hash, denominator reconciliation, and independent verification. Otherwise retain OPEN / PARTIAL / UNKNOWN / BLOCKED.

## Current disposition
This commit records the backlog and acceptance contract only. No regression test execution, full-NSE universe reconciliation, stock-catalyst causal attribution, or engine validation is claimed complete. The next work item is the bounded calendar-aware maturity regression, followed by denominator and point-in-time universe-ledger audits.


---

## 2026-12-02 daily-alert integration addendum — Run #427

1. **Calendar/session spine:** 200 date labels include 13 official NSE holidays; all 13 are exact duplicates of the preceding session across all non-date fields. Effective session count 187. Existing PW-LSN-20261121-001, PW-LSN-20261123-001 and PW-LSN-20261125-001 remain OPEN.
2. **Maturity defect:** Run #414 had T1 351/343 missing dates, T3 326/318 missing dates, T5 298/290 missing dates. Exact OUTCOME_LAST_DATE is mandatory.
3. **Identity parity:** 3,009 ranked symbols vs 2,640 security-master symbols; 366 of 2,791 current EQ symbols do not join; 2 of 500 archive movers lack ISIN. Add PW-LSN-20261202-001; no guessed mapping.
4. **Full-universe discovery:** 01-Dec archive scan found 500 EQ movers in +2% to +20%; cumulative +2/+5/+10/+15/+20 = 500/110/19/5/1. Only ICIL and KRONOX overlap the prior 7-symbol raw lead set; 498 are outside it. This is not an accepted missed-winner denominator without a full decision ledger.
5. **Success/failure learning:** ICIL (+3.69% close) and KRONOX (+5.47% close) are archive-only H+1 success hypotheses; SHALPAINTS was high-touch +4.36% but closed +1.33%. Keep high-touch, close-to-close and executable outcomes separate.
6. **Source readiness:** Run #427 live feed HTTP 403, zero rows; raw official EOD files and acquisition manifest absent. Final selection blocked.
7. **Engines:** A V11.4 NOT_VALIDATED; B V11.3 UNKNOWN/NOT_AUTHORIZED; C GCR UNKNOWN/BLOCKED (Macro-Geo P0 6/8). No engine boost.
8. **Next tests:** calendar_aware_tracker_regression.json; security_master_universe_reconciliation.json; point_in_time_decision_ledger_audit.json; universe_missed_winner_reconciliation.json; missed_winner_root_cause_audit.json. Each audit-only and ≤10 minutes.
9. **Candidate rule:** five names remain PROVISIONAL/WATCH-ONLY, 0 qualified. Do not reuse 01-Dec 2%+ movers without separately verified continuation evidence. No ₹ targets until official reference price/time is reconciled.

All production invariants remain unchanged. No scraping, paid data, synthetic data, guessed mappings, fabricated timestamps or look-ahead.
