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
- Evidence: QA reports 3,009 symbols and PASS; ranked_candidates_all has 3,009 unique symbols; security_master has 2,640 unique symbols. The 01-Dec EQ archive has 2,791 symbols, 366 without master join. Two of the 500 archive-derived movers lack ISIN join.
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


---

## Nightly evidence update — 02-Dec-2026 (Run #415)

**Run #415:** `46848358047` · job `143346334840` · artifact `15588696487` · source head `eb33152ab7992259d0520dc1137819834ea6e932` · workflow conclusion FAILURE (7m13s). Tracker step failed; persistence step skipped. GitHub artifact digest and local downloaded ZIP SHA-256 match exactly: `sha256:7bbe0ca276bba21e5fbfc14bed4d09ef0370ce3a330dfd797a821981fdeacf1b`. No new tracker commit or accepted 02-Dec outcome rows.

Artifact internal hashes:
- `watchlist_ledger.csv`: `cac970859528a463a58d4d5786739c6c100b74d60a7cadbaa0ab9f836c533862`
- `latest_picks.csv`: `7b5050ca07a1d737b41de8c45f6b273ad0cea71bce780765518008e1fa06ca8c`
- `walk_forward_metrics.json`: `930aee2a3c8cf87273928b2a0125c2fcf63b070696788b1f4e04457d358a2f7e`
- `strict_30_matured_cutoff_audit.json`: `7fdedd22fe1534b4c178df528b4554bc3918abb184b695ffc63a5baf33931602`
- `target5_h1_selector_experiment.json`: `751f2c25a0c4f473bb66c867bb463ea4f26aada1d561a8120a84d77455b51430`
- `reproducibility_check.json`: `5a3a32f4e8eccd4932c9290a2e5accec2dd3d33ad3504d907567f691283b29c7`
- Repeated retrospective input `walk_forward_universe_probabilities.csv`: `b8faf30c341d33a1b2d512579df116831b95a11925dcb52dab656f816e4b6e1e` (before/between/after hashes match; reproducibility only).

### Existing lesson updates — no duplicate IDs

**PW-LSN-20261121-001 / PW-LSN-20261123-001 — official session spine**
- Run #415 `qa_report.json` again reports 200 labels/processed dates, but the already verified semantic audit remains 13 holiday duplicates and 187 unique content sessions.
- QA PASS is not session-calendar acceptance. Keep all affected labels NOT_VALIDATED.

**PW-LSN-20261125-001 — maturity without exact horizon-end date**
- Rechecked Run #415's 370-row / 165-symbol / 37-cutoff ledger. T1 flags 351 with 343 blank `OUTCOME_LAST_DATE`; T3 flags 326 with 318 blank dates; T5 flags 298 with 290 blank dates. Latest ledger cutoff is 30-Nov; no 02-Dec morning cohort rows.
- Tracker-step failure is confirmed at workflow level. Static contract audit is **SUPPORTED**: tracker blob `d211c32d2781c3523a78d5c8b53faa1993c5a0a8` expects `data/reference/nse_trading_sessions.csv` plus `nse_trading_sessions_manifest.json`; workflow/downloader instead creates `data/raw/sessions.txt` and `data/raw/acquisition_manifest.json`, with no intervening path/schema generation step. Runtime stderr was unavailable, so do not claim the exact thrown error.
- Code SHA-256: tracker `a8ec55fedd4a46026acb31e1109925cf07b91fc8d2bc863db0918d32614c2147`; workflow YAML `6ca980698ccd646091128e78d8ec93325d388c0c019dedba2d6b00e4b13d7310`; downloader `8beb0d1a053bd37a174951f53bdfb006374338b3d7a4689f83e2b6c92cf528eb`.
- Prevention test remains OPEN: supply a hash-verified official NSE session spine to the exact tracker path and assert 23-Nov → H+1 25-Nov, H+3 27-Nov, H+5 01-Dec; holiday/missing/duplicate cases must stay PENDING/BLOCKED. Expected artifact: `calendar_aware_tracker_regression.json`.

**PW-LSN-20261121-003 — raw source provenance**
- Run #415 artifact contains no 02-Dec official EOD raw payload or per-file source-acquisition manifest. Official EOD source hash, publication/retrieval timestamp and raw-byte provenance remain MISSING. Keep 02-Dec full-universe scan BLOCKED.

**PW-LSN-20261126-001 — source-health / provisional admission**
- Run #427 morning state remains live 1m HTTP 403, zero rows/symbols, five provisional names and zero hard-gate-qualified names. Run #415 did not add a fresh 02-Dec price snapshot. Keep all five carry-forward names LOW / WATCH-ONLY.

**PW-LSN-20261202-001 — security-master / universe parity**
- Existing discrepancy remains: 3,009 ranked symbols vs 2,640 security-master symbols; 366 of 2,791 01-Dec EQ symbols lack a master join; two archive-derived movers lack ISIN. No guessed mapping or identity repair accepted.

### Success/failure integration
- ICIL and KRONOX 01-Dec archive-derived H+1 hits from the 30-Nov shadow cohort remain NOT_ACCEPTED without raw official source bytes and exact horizon-end reconciliation; no new success lesson is created.
- 02-Dec morning cohort (VMART, KFINTECH, UNIMECH, BSE, LAURUSLABS): 5 unique symbols / 5 signal rows; 0 accepted matured outcomes. All remain PENDING, not false positives or successes.
- Full-universe 02-Dec missed-winner comparison remains UNKNOWN/BLOCKED because official EOD outcomes and the point-in-time decision ledger are absent.

### Bounded next tests
1. `calendar_aware_tracker_regression.json` — official session spine path, manifest hash, exact T1/T3/T5 end dates and holiday/missing-row fail-closed tests.
2. `nse_eod_20261202_source_manifest.json` plus `security_master_universe_reconciliation.json` — official 02-Dec CM-UDiFF source date, URL, retrieval timestamp, bytes/hash and symbol/series/ISIN parity.
3. `point_in_time_decision_ledger_audit.json`, `universe_missed_winner_reconciliation.json`, `missed_winner_root_cause_audit.json` — full eligible universe, same-cutoff decision trace and target/horizon denominator reconciliation.

No new immutable lesson ID, no duplicate lesson, no research admission, no selector/threshold/code/production change. ₹0; official/free sources only; no synthetic data, forward-fill, guessed mapping, fabricated timestamps or look-ahead.


### Dated nightly report read-back — 02-Dec-2026
- Report: `docs/NIGHTLY_ROTATION_BACKTEST_RESEARCH_REVIEW_20261202.md`
- Report commit: `877ebbbb332e3db04125d7ce8dbdbd80c59dc164`
- Report blob SHA-1: `e4c2a9f0d8d20246e5d520ecdd2eefb91b1a3b1b`
- Report SHA-256: `3ad1138183e6eea4e47356f61c031dcb8a424f809fe5609aac696164fba7e48d`
- Overall review status remains PARTIAL / BLOCKED; no verified performance PASS.
