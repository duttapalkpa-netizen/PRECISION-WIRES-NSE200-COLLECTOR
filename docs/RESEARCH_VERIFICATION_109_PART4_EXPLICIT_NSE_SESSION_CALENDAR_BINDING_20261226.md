# Research Verification 109 — Part-4: Explicit NSE Session Calendar Binding & Full Regression (26-Dec-2026)

## Scope and preflight
- Continued from Part-109/3 branch `research/part109-3-explicit-session-spine-fix-20261226`.
- Re-read the current Master Continuity Ledger and Part-109/3 report. Reused the completed builder correction and skipped prior PASS audits.
- No NSE login/download, external contact, paid API, workflow dispatch, raw MII processing, PIT join, rolling backtest, production edit, merge, or spend.

## Full regression execution
- GitHub-read-back test module: `qa/test_part109_3_exact_session_forward_labels.py`, blob SHA-1 `c1ba6d7d9a507cc3961c4cdd8610dede9dbb04ff`.
- GitHub-read-back builder: `research/part109_3_exact_session_forward_labels.py`, blob SHA-1 `5a6d055a26ebf96be2faeb1a88c8b989911ed649`.
- The test module contains **14 test methods**, not 13 as stated in the Part-109/3 report. This count discrepancy is corrected here.
- Executed all 14 existing tests in an isolated local Python unittest harness using the GitHub-read-back test source and a local mirror of the research-only builder; all 14 passed.
- Added and executed four calendar-binding integration checks: 200 unique/ascending dates, inclusion of both special Sunday sessions, exclusion of all 12 official weekday holidays, and builder censoring when an expected session row is absent.
- Combined result: **18 tests run, 18 passed, 0 failures, 0 errors** (0.147 seconds).
- Limitation: this was a local isolated harness, not a full repository checkout or GitHub Actions CI run. CI remains `NOT_RUN`; no CI PASS is claimed.

## Existing calendar source found and bound
- Located the already-retained Library file `NIFTY50_calendar_reconciliation_2026-01-21_to_2026-12-09(2).csv`.
- Source bytes: 34,057; SHA-256 `ad08b0791fae7169b6210844351ccb3913a3ec4778d6e10fc5ffb4c381998f7e` (matches the source hash recorded in Research Verification 122).
- Source has 323 daily rows. Filtering `expected_index_observation=True` from 2026-02-01 through 2026-11-20 yields exactly **200 unique, strictly ascending expected sessions**.
- Both official special-weekend sessions are included: 2026-02-01 (Union Budget live trading; NSE/CMTR/72349) and 2026-11-08 (Diwali Muhurat; NSE/CMTR/76941).
- All 12 official weekday holidays in this interval are excluded: 2026-03-03, 2026-03-26, 2026-03-31, 2026-04-03, 2026-04-14, 2026-05-01, 2026-05-28, 2026-06-26, 2026-09-14, 2026-10-02, 2026-10-20, 2026-11-10.
- Official circular references retained in Research Verification 122: NSE/CMTR/71775 (12-Dec-2025), NSE/CMTR/72349 (16-Jan-2026), and NSE/CMTR/76941 (19-Oct-2026). The holiday schedule and special-session notices are the primary exchange evidence; the NIFTY50 calendar reconciliation is a retained secondary index-observation cross-check, not an NSE-issued raw security calendar file.
- Created a research-only 200-session spine CSV from the retained calendar rows. CSV SHA-256 `77046ef4ca93723f60d12713277776cd9c6391cc5fc84df67b8edec1e3e532ce`, 30,631 bytes.
- Combined Part-109/4 QA JSON SHA-256 `20a9add97c2e9bc887b5f1630f88812a92f2b56cce856f9572a30d54d830bf7d`, 2956 bytes.
- The explicit 200-date spine is now available as the builder's expected exchange-session calendar input for research label logic. This is a calendar-spine PASS only; it is not evidence that all 200 security-EOD files exist.

## Critical separation: expected sessions vs observed security data
- Research Verification 122 states that the prior 200-file Bhavcopy archive contained 188 distinct actual DATE1 dates in 2026-02-16 through 2026-11-20, against 189 expected index-observation sessions in that subrange; the 2026-11-08 special session was missing from that raw security archive.
- The 200-date calendar spine therefore does **not** convert missing security rows into observed rows. The Part-109/3 builder must continue to censor any symbol/horizon missing an expected security-session row.
- Current MII evidence remains 55/200 covered and 145/200 missing; 52 archive-member variant identities remain UNKNOWN, and three prior-direct MII records have incomplete byte/receipt provenance. No MII row is promoted.
- PIT accepted rows: 0. Session-wise ISIN continuity: BLOCKED. Fixed rolling backtest: NOT_READY/BLOCKED. Matured H+1/H+3/H+5 market outcomes: NOT_VALIDATED. 2%-20% stock capture and Best-3 stock lists: NOT_VALIDATED / UNKNOWN. Final Acceptance: BLOCKED.

## Decision
`PART109_4_FULL_LOCAL_REGRESSION_18_OF_18_PASS__200_SESSION_CALENDAR_SPINE_BOUND__RAW_SECURITY_AND_MII_COVERAGE_GATES_STILL_BLOCKED`

- Regression behaviour: PASS (18/18 in isolated local harness).
- 200-date expected-session spine structure: PASS.
- Calendar provenance classification: retained secondary calendar reconciliation cross-checked to official NSE circulars; not an NSE-issued session file.
- GitHub Actions CI: NOT_RUN.
- Raw security EOD completeness: not established by calendar binding.
- MII variant/PIT/ISIN, matured labels on accepted real stock rows, rolling backtest and 2%-20% capture: remain blocked/not validated.

## Next bounded action
- Reconcile the 200-date expected spine against already-retained raw security Bhavcopy files by exact embedded DATE1, manifest date, byte count and SHA-256; do not redownload or fabricate missing dates.
- For MII, reuse Part-109/1 findings; do not repeat receipt searches. Keep all missing or variant-ambiguous dates UNKNOWN/BLOCKED.
- Only after source rows, PIT membership, ISIN continuity and price-basis checks pass may exact-session labels be materialized on real observations and matured outcome metrics calculated.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 × 12), IPO-PLX V2 and separate GCR remain unchanged. ₹0. UNKNOWN is never PASS.