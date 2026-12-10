# Research-Only Exact Forward-Label Helper — 2026-12-10

**Status:** IMPLEMENTED IN ISOLATED RESEARCH BRANCH; LOCAL REGRESSION TESTS PASS; NOT INTEGRATED.

## Branch boundary
- Branch: `research/early-winner-label-fix-20261210`
- Base includes the current main continuity updates.
- No main-branch code, production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E or IPO-PLX V2.0 changed.
- No workflow was dispatched. No NSE data was used in tests; all fixtures are deterministic unit-test inputs only.

## New research files
- `research/forward_labels.py` — exact-session forward high-touch and terminal-close labels; missing symbol-session observations remain immature; duplicate/non-session rows and invalid prices fail closed.
- `qa/test_forward_labels_research.py` — regression tests for exact H+1/H+3/H+5 horizons, terminal close, incomplete horizons, missing symbol session, non-session date, duplicate symbol/date and invalid session spine.

## Test result
Local execution of the same helper and test cases: **6 tests run, 6 passed, 0 failures, 0 errors**.
This is a unit-test result only, not a GitHub Actions run and not validation on NSE market data.

## Important integration boundary
The helper requires an independently accepted official session spine and normalized price rows. It does not generate/attest that spine, repair source DATE1 provenance, solve symbol/ISIN mapping, or create the full-universe point-in-time decision ledger. It is not wired into `pipeline/walk_forward_backtest.py`; existing historical metrics remain NOT VALIDATED.

## Next acceptance tests
1. Obtain/reuse a provenance-complete official session spine; prove raw source DATE1 equals requested trade date and reject holiday duplicates.
2. Test missing sessions for every symbol; no horizon can mature by skipping a missing session.
3. Reconcile complete official security master identity; unmatched symbol/series/ISIN stays UNKNOWN or source-backed excluded.
4. Build one row per eligible symbol/cutoff with inclusion/exclusion, rank, all decision/filter states, timestamps/vintage and code/config hashes.
5. Integrate helper only in this research branch after all tests and a full point-in-time decision ledger contract pass; do not promote to production.

**Decision:** research helper PASS at unit-test level only. Historical label pipeline and winner-capture score remain BLOCKED / NOT VALIDATED pending source/session/identity/decision-ledger acceptance.
