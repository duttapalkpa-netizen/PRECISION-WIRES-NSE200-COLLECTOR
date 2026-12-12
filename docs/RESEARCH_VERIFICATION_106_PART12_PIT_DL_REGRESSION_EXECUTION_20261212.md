# Research Verification 106 Part-12 — PIT-DL Regression Test Execution (12-Dec-2026)

## 1. Mandatory Continuity Preflight
- Read the Part-11-updated Master Continuity Ledger (blob `cb69b2f72a8cfca9b86204851fe7b57d4e09f8a3`), Duplicate Work Audit & Continuity Reconciliation (blob `8f6cbd43da854df992a67030b7a25079c0130f37`), and Part-11 provenance report (blob `e62bd2c9a33c0253c7064d41e25c66f1c8a87da2`).
- Reused all earlier PASS artifacts; no ZIP/GZIP replay, prior NSE parser/schema/Bhavcopy retest, 200-session archive replay, broad membership search, workflow dispatch, merge or production change.
- Current official NSE page was checked only for its present listing: it shows a distinct `List of Active Securities CM And Debt (.csv)` and states `Updated on: 08/12/2026`. This is not a 20-Nov-2026 historical snapshot: https://betanseapi.nseindia.com/static/market-data/securities-available-for-trading
- No dated 20-Nov membership evidence or retrieval receipt was established. Membership remains UNKNOWN/BLOCKED.

## 2. Exact source identity before execution
Fetched the three exact research-branch source files from `research/pit-dl-adapter-envelope-20261211` and reconstructed them in an isolated local test directory. Git blob SHA-1 was independently recomputed over each local file and matched the exact GitHub blob SHA before execution:
- `tests/test_pit_dl_adapter_envelope.py`: `061df740250f881dcd80cce7e86d3f06c8604a77` — MATCH.
- `qa/pit_dl_core672_adapter.py`: `775dd48bba0f65fd94dafd46964e134798ecfae1` — MATCH.
- `qa/point_in_time_decision_ledger.py`: `8f62d8d8466dbdb34177a2acd379e147fb66399b` — MATCH.
No source file was edited.

## 3. Bounded regression execution
- Exact command: `python -m unittest tests.test_pit_dl_adapter_envelope -v`
- Exit code: `0`
- Result: `Ran 9 tests in 0.002s — OK`.
- Passed cases:
  1. Missing universe -> BLOCKED_UNKNOWN.
  2. Missing membership receipt -> BLOCKED_UNKNOWN.
  3. Empty cutoff membership -> BLOCKED_UNKNOWN.
  4. Zero decision rows after membership PASS -> FAIL, not PASS.
  5. Valid one-symbol envelope and rows -> PASS.
  6. Unmapped legacy status remains UNKNOWN.
  7. PASS mapping without provenance remains UNKNOWN.
  8. Explicit mapping with provenance preserves STEP/FILTER identity.
  9. CORE-672 requires all 672 unique composite slots.
- The Python environment emitted an unrelated spreadsheet-runtime warmup diagnostic on startup; unittest itself returned exit 0 and all nine assertions passed. No test assertion failed.

## 4. Acceptance and scope
- RV106 Part-4 adapter/envelope regression suite: **EXECUTION VERIFIED — 9/9 PASS** at the exact source-blob scope above.
- This is a unit-test result only. It does not prove the 20-Nov-2026 active membership universe, real-world source provenance, or full-universe ledger correctness against an authentic NSE cohort.
- Historical 20-Nov Active Membership: **UNKNOWN / BLOCKED**.
- Expected Symbols: **NOT BUILT**.
- Full-Universe Decision Ledger: **NOT BUILT**.
- No decision rows or synthetic symbols were generated.
- 200-session semantic acceptance remains BLOCKED (188 distinct DATE1 / 12 holiday payload duplicates); 10-Dec final EOD raw-source provenance remains NOT LOCATED; 12 target-date ZIP QA remains PRIOR TEST REPORTED BY USER — EVIDENCE RECOVERY REQUIRED; GCR/63-country cohort remains PAUSED.

## 5. Next bounded action
- Continue only with a specific newly supplied or precisely located authentic 20-Nov-2026 `List of Active Securities CM And Debt` dated report/receipt. Required: exact report label, request URL, final URL, publication/retrieval timestamp, original bytes, byte count, SHA-256 and symbol/series/ISIN semantics.
- If no historical artifact exists, preserve UNKNOWN/BLOCKED. Do not backdate the current 08-Dec page, infer membership from MII row counts, use Clearing Members or Bhavcopy as substitutes, or build Expected Symbols.
- After dated membership proof and canonical contract acceptance only, perform the bounded one-cutoff decision-ledger build. No workflow dispatch is authorized by the continuity audit.

## Invariants
₹0; free official sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps, look-ahead or unsupported PASS. No NSE acquisition from guessed URLs, no workflow dispatch, no merge, no production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
