# Failure & Lessons Learned — 2026-12-02

**Run:** #427 / 46765393447 | **Artifact:** 15550263239  
**Artifact ZIP SHA-256:** 1058f903107e2932be367cf09835dd90463847f0488b0fda6f0c918587dc5f99 (independently matched)

## Existing lessons — evidence appended, no duplicate IDs

### PW-LSN-20261121-001 / PW-LSN-20261123-001 — session spine
- 200 date labels include 13 official 2026 NSE holidays.
- For every holiday date, the symbol/series key set and every non-date field exactly match the preceding session. Pair rows: 2,423; 2,438; 2,448; 2,451; 2,456; 2,455; 2,463; 2,406; 2,637; 2,662; 2,698; 2,743; 2,773.
- Effective actual sessions: 187. QA still reports PASS because it counts labels/files rather than official session validity.
- Status VERIFIED defect / OPEN / NOT_ACCEPTED. Expected: calendar_aware_tracker_regression.json.

### PW-LSN-20261125-001 — maturity flag without exact outcome date
- Run #414 ledger: 370 rows; T1 flags 351 with 343 blank OUTCOME_LAST_DATE; T3 flags 326 with 318 blank dates; T5 flags 298 with 290 blank dates.
- 27-Nov cohort: 10/10 T1 flags, 0/10 outcome dates. 30-Nov cohort: 10 rows / 7 unique symbols.
- Archive-only 01-Dec replay: ICIL +3.69% close; KRONOX +5.47%; SHALPAINTS +1.33% close despite +4.36% high; RSDFIN −5.04%; EBGNG −2.31%; ORTINGLOBE −3.53%; RMC −2.56%.
- NOT_ACCEPTED without raw official source and exact session/horizon dates.

### PW-LSN-20261121-003 — raw source provenance
- Run #427 artifact has processed data/model outputs but no raw official EOD source files or per-file acquisition manifest.
- Processed dataset SHA-256 36c58e5be21dffce91a756aa3036e2d130de5c9cdde122ad7582edd7cd67301a.
- Artifact ZIP integrity is verified; original NSE source-byte provenance is not. OPEN / PARTIAL.

### PW-LSN-20261126-001 — raw lead is not risk-qualified admission
- Live 1m feed HTTP 403; rows=0; symbols=0. Final state PROVISIONAL_ONLY_FINAL_SELECTION_BLOCKED.
- No fresh 02-Dec official price/time, current ASM/GSM/circuit snapshot or per-symbol decision trace. Five names are provisional only; zero hard-gate qualified.
- KFINTECH 25-Nov SEBI penalty disclosure remains an event-risk flag; company says it was accounted for in FY25-26 and no further FY26-27 impact is expected.
- OPEN / NOT_ACCEPTED.

## New immutable lesson

### PW-LSN-20261202-001 — QA symbol count does not reconcile security-master coverage
- Evidence: QA reports 3,009 symbols and PASS; ranked_candidates_all has 3,009 unique symbols; security_master has 2,640 unique symbols. The 01-Dec EQ archive has 2,791 symbols, 366 without master join. Three of the 500 archive-derived movers lack ISIN join.
- Root cause: VERIFIED count/coverage discrepancy; reason for each unmatched mapping remains UNKNOWN.
- Why missed: QA checks date/file counts and delivery coverage, not full symbol/series/ISIN parity.
- Test: security_master_universe_reconciliation.json from the official permitted security master and complete EQ universe.
- Leakage controls: cutoff-time sources only; no guessed mappings or later identity repair.
- Acceptance: 100% eligible symbol/series/ISIN parity or explicit source-backed exclusion; unmatched rows stay UNKNOWN/BLOCKED.
- Confidence: VERIFIED discrepancy HIGH; predictive impact UNKNOWN. Status OPEN / NOT_ACCEPTED.

## 01-Dec archive-derived mover discovery
- 2,791 EQ symbols; 500 archive-derived movers in +2% to +20%.
- Cumulative +2/+5/+10/+15/+20 counts: 500/110/19/5/1. Exclusive bands: 390/91/14/4/1.
- Prior 7-symbol raw lead set overlaps the 500 movers only in ICIL and KRONOX; remaining 498 are outside the raw lead set. This is not an accepted missed-winner denominator without a full point-in-time decision ledger.
- RATNAVEER: SUPPORTED potential pre-move 21-Nov supply-commitment catalyst, not causal proof.
- MTARTECH: POST-MOVE_NEWS / HYPOTHESIS; the SpaceX/Bloom story and clarification followed the price move.
- HEGAM, DHANBANK, AFCONS, SYNCOMF, TEJASNET, DENTA, ENNATURE: no verified pre-move official catalyst in available evidence; root cause UNKNOWN.
- TTL, POLYSPIN, MPDL: microstructure hypothesis only; not verified.

## Next bounded tests
1. calendar_aware_tracker_regression.json
2. point_in_time_decision_ledger_audit.json
3. universe_missed_winner_reconciliation.json
4. missed_winner_root_cause_audit.json
5. security_master_universe_reconciliation.json

Audit-only, ≤10 minutes each. No broad workflow rerun, no automated NSE scraping/harvesting, no paid data, no synthetic data, forward-fill, guessed mappings, fabricated timestamps, look-ahead or production changes.
