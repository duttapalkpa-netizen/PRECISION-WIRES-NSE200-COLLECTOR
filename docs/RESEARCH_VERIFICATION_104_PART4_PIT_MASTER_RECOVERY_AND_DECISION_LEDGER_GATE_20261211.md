# Research Verification 104 Part-4 — PIT Security Master Evidence Recovery & Decision-Ledger Gate (11-Dec-2026)

## 1. Continuity preflight and prior PASS reuse
- Re-read current Master Continuity Ledger (preflight blob SHA: d540e5a7c9a06e0ff19502c84e8a64d6f341c4fd), RV104 Part-2 and Part-3 reports, RV121 PIT handover, RV121 corrected PIT validation report, and 10-Dec Nightly Rotation Backtest review.
- Reused existing accepted evidence only. No ZIP retest, raw NSE replay, collector run, workflow dispatch, production change, or request for re-upload was made.
- Existing canonical dataset evidence remains Run #416 / dataset SHA-256 d6810409dbd800e5146e08a1eb1e8b48207354461876acb62cbb2f656fba51db; 503,892 normalized rows / 2,999 symbols reported in the existing nightly archive. Its session-semantic limitation remains separate: 188 distinct internal DATE1 dates among the 200 requested archive dates; 200-session acceptance remains BLOCKED.

## 2. Corrected prior evidence discovered — 20-Nov-2026 PIT NSE CM Security Master
The GitHub Master Research record contains an already completed corrected validation:
- Source Library path recorded in RV121 correction: /Reports-Archives-Multiple-20112026.zip
- Archive size: 13,617,588 bytes; 25 members.
- Archive SHA-256: 941f5c46fc6d6c9c505a152a747bb025134f789265893cfa86e52ef332f32d59
- Relevant member: NSE_CM_security_20112026.csv.gz (1,564,844 bytes)
- Matching same-date Bhavcopy member: BhavCopy_NSE_CM_0_0_0_20261120_F_0000.csv.zip

### Corrected QA outcomes (reused, not rerun)
- GZIP integrity: PASS.
- Decompressed master: 48,153 rows × 120 columns.
- Required identity fields FinInstrmId, TckrSymb, SctySrs, ISIN present.
- FinInstrmId: 48,153 nonblank / 48,153 unique.
- TckrSymb: 48,153 nonblank.
- SctySrs: 48,153 nonblank; zero blank series.
- ISIN: 48,153 nonblank.
- TckrSymb + SctySrs duplicate pairs: 0.
- 23 NSETEST-tagged rows retained in raw evidence and excluded from eligible production universe pending explicit instrument-type policy.
- Embedded GZIP SHA-256: 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d
- Decompressed CSV SHA-256: 63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad

### Same-date Bhavcopy identity reconciliation
- Embedded TradDt and BizDt: 2026-11-20.
- Bhavcopy rows: 3,742.
- FinInstrmId, ISIN, TckrSymb and SctySrs each matched 3,742/3,742.
- No jointly blank series exception.
- Corrected source report: docs/RESEARCH_VERIFICATION_121_CORRECTION_20NOV_PIT_SECURITY_MASTER_20261210.md; blob SHA 9f3cc00c5c517f80cbc824a8f05b26c5f36f6cf4.

## 3. Correction to RV104 Part-3
- Part-3 reported the 20-Nov PIT Security Master as NOT_FOUND_IN_SEARCHED_SCOPE because its Library semantic search did not surface the archive.
- That conclusion is superseded by the exact prior RV121 corrected QA report and its archive/member/hash/result record.
- Correct current status: 20-Nov-2026 PIT NSE CM Security Master = FOUND / PRIOR QA PASS (reused).
- The Part-3 search result was a retrieval miss, not proof that the file was absent. The old 05-Oct market workbook and 05-Nov research-only snapshot remain invalid substitutes, but are no longer relevant because the actual 20-Nov source was found in prior evidence.
- The earlier RV121 handover's NOT_FOUND state was superseded by the later corrected RV121 validation. Preserve this chronology; do not erase the earlier error or repeat QA.

## 4. Remaining gate — one-cutoff full-universe decision ledger
The PIT source prerequisite is now satisfied for the 20-Nov cutoff, subject to the 23 NSETEST classification exclusion. The full-universe decision ledger is still NOT BUILT.
- Existing 10-Dec Nightly review records a point-in-time decision-ledger contract on branch research/point-in-time-decision-ledger-contract-20261210, commit 4f4582c967ccb8f4cf91e1aec46a1f07a94d13d7; schema/validator/contract exist and nine deterministic local mirror tests passed 9/9. Committed tests were not run in GitHub Actions.
- Do not claim that the full-universe ledger itself exists or passed.
- Before a ledger can be accepted, inspect/reuse the contract branch and bind the exact 20-Nov PIT universe to same-cutoff canonical panel rows; preserve one row per eligible symbol and one evidence row per configured filter, with explicit PASS/FAIL/UNKNOWN, inclusion/exclusion, source timestamp/vintage, and code/config hashes.
- The accepted 20-Nov PIT archive's same-date Bhavcopy identity match covers 3,742 Bhavcopy rows; it does not by itself prove the full eligible universe, all selector input traces, or 10-Dec EOD provenance.
- The 10-Dec Nightly review still records the permitted original 10-Dec final EOD raw payload/receipt as absent. Do not use 20-Nov evidence to claim 10-Dec market freshness.
- Existing 200-session semantic blocker (188 unique DATE1 / 12 holiday duplicate requests) remains separate and unresolved.

## 5. Part-4 decision and next bounded action
- PIT master gate: PASS — prior corrected report reused.
- Same-date identity join: PASS — 3,742/3,742.
- NSETEST rows: 23 retained but excluded from eligible production universe pending explicit policy.
- Full-universe decision ledger: NOT BUILT / next bounded task.
- 200-session semantic acceptance: BLOCKED.
- 10-Dec official EOD provenance: BLOCKED / source receipt absent.
- 12 earlier ZIP QA: PRIOR TEST REPORTED BY USER — EVIDENCE RECOVERY REQUIRED; do not rerun.
- Next action: inspect/reuse the existing decision-ledger contract branch and prepare a bounded 20-Nov one-cutoff audit using the accepted PIT master plus existing canonical panel. Do not dispatch broad workflows; if source trace or required rows are absent, emit explicit UNKNOWN and a precise blocker, not a false PASS.

## Invariants
₹0; official/free sources only; no synthetic data, forward-fill, guessed mapping, fabricated timestamps, look-ahead, repeated PASS work, or user re-upload request. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0 and GCR unchanged. GCR remains PAUSED; 63-country cohort/matrix and prior PASS artifacts remain untouched.
