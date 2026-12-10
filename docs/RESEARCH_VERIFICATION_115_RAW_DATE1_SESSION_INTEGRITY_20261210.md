# Research Verification 115 — Raw DATE1 / Processed Session Integrity Correction (10-Dec-2026)

## Scope
Reused existing Run #398 raw archive and Run #45033898818 recovery artifact. Corrected only the research-branch session-date interpretation and QA guard. No NSE re-download, no full 200-session acquisition, no selector execution, no workflow dispatch, and no production integration.

## Same-artifact pairing recovered
- Recovery artifact ID: 14759101821; ZIP SHA-256: `5451e0bda0c3bbe8017f1ad5e5ee1befc2f7cdc36f263882122a2bb7859ad2f6`.
- It contains both the canonical processed panel and security master plus their source manifests. Processed panel SHA-256: `d6810409dbd800e5146e08a1eb1e8b48207354461876acb62cbb2f656fba51db`; original panel has 503,892 rows, 2,999 symbols and 200 filename-derived dates.
- Security master SHA-256: `1236532d492820667ca7bee89b8d76008b98c9c6909d5899aabd1e2a948fb25e`; 2,631 rows. Its source manifest says retrieved at 2026-11-22T14:03:04.487072Z, source family `LEGACY_EQUITY_L_CSV`, and `daily_mii_equivalence=NOT_ESTABLISHED`. Latest panel session is 2026-11-20, so the master snapshot post-dates that session and is not a proven point-in-time universe.

## Raw source-date reconciliation
- Run #398 acquisition manifest has 200 requested trade_date entries and all 200 raw files match recorded byte counts and SHA-256. This proves byte integrity, not that each returned file contains the requested session.
- Parsed embedded NSE `DATE1` from every raw file. Only 188 unique embedded session dates exist.
- 12 files have filename/manifest trade_date different from their embedded DATE1. Each is an exact repeated-content hash pair with its prior session file:
  - 2026-03-03 contains 2026-03-02
  - 2026-03-26 contains 2026-03-25
  - 2026-03-31 contains 2026-03-30
  - 2026-04-03 contains 2026-04-02
  - 2026-04-14 contains 2026-04-13
  - 2026-05-01 contains 2026-04-30
  - 2026-05-28 contains 2026-05-27
  - 2026-06-26 contains 2026-06-25
  - 2026-09-14 contains 2026-09-11
  - 2026-10-02 contains 2026-10-01
  - 2026-10-20 contains 2026-10-19
  - 2026-11-10 contains 2026-11-09
- The original processed panel contains all 12 unsupported filename dates. Existing `collector/build_200_sessions.py` assigned DATE from the filename suffix rather than embedded DATE1. The panel therefore represented 200 filename dates but only 188 source-supported unique sessions. Do not use the original 200-date panel for session-sensitive backtests or point-in-time validation.

## Research-branch correction and actual bounded run
- Added `collector/raw_session_dates.py`: requires one consistent embedded DATE1, rejects missing/invalid/mixed dates, and explicitly reports filename-vs-DATE1 mismatch.
- Updated `collector/build_200_sessions.py` to use embedded DATE1 as the only session date; stale duplicate files collapse on verified embedded date and cannot create an extra session label.
- Updated `qa/validate_dataset.py` to count unique embedded DATE1 sessions and require exact raw-to-processed date-set parity; fewer than 200 unique sessions or filename/DATE1 mismatch blocks final data readiness.
- Added four deterministic unit tests; all 4 PASS (matching date, stale filename uses embedded date, mixed DATE1 rejection, missing DATE1 rejection). These are code fixtures, not synthetic market data.
- Ran corrected builder locally on the retained Run #398 raw files plus the same recovery artifact security master:
  - 473,612 processed rows; 2,999 symbols; 188 unique embedded sessions; 2026-02-16 through 2026-11-20.
  - All 12 unsupported filename-derived dates removed.
  - Delivery quantity coverage 100%; delivery percentage coverage 100%.
  - Corrected local panel SHA-256: `99684ec8b7b8b97905c17905a0bd8eea21a1270c620306702ac7445f6bdf914a`.
- Strict QA correctly returns FAIL / final_selection_data_ready=false: 188 unique embedded sessions (200 required), 12 filename-vs-DATE1 mismatches. No false PASS was issued. Corrected panel is a local research artifact only; not uploaded as a production dataset.

## Decision
- Raw byte/provenance integrity: PASS for 200/200 files.
- Raw semantic session integrity: FAIL (12 stale/duplicate content files; 188 unique DATE1 dates).
- Original 200-date processed panel: REJECTED for session-sensitive analysis.
- Corrected 188-session panel: research-only, date labels source-grounded; insufficient for the 200-session FULL V11.3 gate.
- Point-in-time security-master/universe: BLOCKED (post-cutoff retrieval and daily MII equivalence not established).
- Full-universe decision-ledger extraction: NOT RUN; no ranking, missed-winner, recall or performance claim accepted.

## Commits
- Date resolver: `a3505dcc3446433599bb1e7c382a40bc2a886042`
- Builder DATE1 correction: `52ffec23e147fabfc63afad46cc0b75bc756ef2b`
- Strict dataset QA: `85ea95173267e8c82bb0ad52b02c2ec165abbfd0`
- Four regression tests: `ff2dd7d522de2707e960cc1a12d3e997b67c4549`
- QA JSON scalar fix: `783c990648be004ea434c67263dd510c9bb69443`

## Next bounded action
Reconcile the requested date list against an official NSE trading-session calendar; identify the true earlier sessions needed to reach 200 unique embedded DATE1 sessions. Reuse all accepted raw files and acquire only genuinely missing official sessions if required. Separately obtain a point-in-time/daily MII-equivalent security master. Do not run the full-universe extractor until both gates pass.

## Invariants
Research branch only. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. GCR remains PAUSED. ₹0; no paid APIs, no synthetic market rows, no forward-fill, no guessed timestamps, no workflow dispatch.
