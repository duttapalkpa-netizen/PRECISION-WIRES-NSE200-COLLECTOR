# PRECISION-WIRES V11.3 — Research Verification 107, Part-79
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — exact exchange-session forward-label correctness and V11.4 admission boundary
Decision: PART79_LABEL_DEFECT_RECONFIRMED__EXACT_SESSION_ACCEPTANCE_CONTRACT_PINNED__IMPLEMENTATION_NOT_AUTHORIZED

## 1. Mandatory continuity preflight
- Re-read Master Continuity Ledger through Part-78; pre-Part-79 blob SHA-1: 9749abbb579ee9d6b705612bd9d426c3325c29d5.
- Re-read Part-78 report (blob SHA-1 bfcca45033fc6526cb6b83bcb8a17181e078c0a0) and QA (blob SHA-1 0a0492eef118beee580b134fbc06e365cd763bcd).
- Reused Part-78 correction: Run #416 H+5=613 is resolved by round-trip parsing; do not repeat.
- GitHub search reconfirmed prior Part-46 partial-label audit, Part-10 early-winner integrity audit, existing V2 acceptance spec, and Part-81 static audit. Library semantic search surfaced the canonical 200-session panel and recovered-work index; no evidence here justifies rebuilding accepted PASS work.
- No Engine A–E / CORE-672 rebuild, no 198-session rehash, no NSE retry, no workflow dispatch, no selector or production modification.

## 2. Static source finding — defect remains open
- Current default-branch source `pipeline/walk_forward_backtest.py` was fetched directly. Its `future_outcomes()` pattern remains per-SYMBOL `shift(-1)` followed by `rolling(h, min_periods=1).max()` for h=1,3,5.
- This is not an exact exchange-wide T+1…T+h session join. A symbol with missing rows can have its horizon compressed; a partial trailing window can still emit a numeric value.
- The future-close field uses a maximum of future closes rather than the terminal close on exact T+h. These are distinct outcome definitions and must not be conflated.
- Existing `prospective_watchlist_tracker.py` audit-branch logic has an exact next-session spine for a selected cohort only; it does not satisfy full-universe per-cutoff inclusion/exclusion and identity reconciliation. It is reused as design evidence, not claimed as a full-universe solution.
- Filename-derived DATE is not independent DATE1 proof. Existing QA's raw session-count/duplicate checks do not by themselves establish unique official exchange sessions or DATE1 parity.

## 3. Exact-session acceptance contract (research-only; no implementation)
1. Construct one canonical, exchange-wide observed-session spine from independently evidenced valid trading dates. Exclude holidays; duplicate holiday-content dates are not new sessions. Preserve source URL, source-file SHA-256, byte count, receipt/retrieval evidence and timestamp semantics where actually known.
2. For each cutoff T, enumerate the next h global exchange sessions (h=1,3,5) before joining any security outcomes. Do not derive a security's horizon by shifting its own sparse rows.
3. Join each security across every expected session using point-in-time stable identity (ISIN/MII identity and dated symbol mapping). If any expected session row, identity link, or required price is missing/ambiguous, label is UNKNOWN/IMMATURE; never compress, forward-fill, infer, or silently drop the missing session.
4. High-touch outcome: compute maximum HIGH_PRICE only over the exact h expected sessions, measured against the documented T reference price. Terminal-close outcome, if retained, must use CLOSE_PRICE on exactly T+h; it must not use max future close.
5. Verify embedded source DATE1 against independently verified session date. Filename date alone is insufficient. Retain raw source-row provenance and immutable file hashes.
6. Features at T may use only data demonstrably available as-of T; publication/vintage timestamp unavailable means the affected feature/row is UNKNOWN, not retrospectively backfilled.
7. Maintain one canonical row-level label/decision ledger per cutoff with explicit eligible, excluded, mature, immature/UNKNOWN and selected counts. Assert denominator conservation and integer parity across row ledger, CSV, JSON, summary and manifest.
8. Preserve decimal/round-trip parsing for threshold comparisons. Run #416 H+5 remains resolved at 613/3,000; its three raw 19.999999999999996 values are not >=20. Other run discrepancies remain independently scoped.
9. Quarantine DATA_CONTAMINATED. H+3 state sample 24 remains below the 50 clean fully matured minimum; no calibration/admission.
10. Only after exact labels, PIT universe, ISIN continuity, source vintage, session spine and per-state sample floor pass may a frozen leakage-safe walk-forward evaluation be considered. Report target-wise +2/+5/+10/+15/+20 precision, recall, F1, hit/capture, FP/FN, sample size and cutoff-cluster uncertainty.

## 4. Minimum deterministic regression matrix for a future authorized implementation
- Complete exact T+1, T+3 and T+5 fixtures: expected dates and high/terminal-close outcomes match exactly.
- Missing middle security row: affected horizon is UNKNOWN, not compressed.
- Missing trailing future row: horizon is UNKNOWN, not a partial numeric label.
- Exchange holiday absent from global spine: it does not count as T+1/T+3/T+5.
- Duplicate date / duplicate session content: fail closed; never count as another session.
- Symbol rename with continuous verified ISIN/MII mapping: join only with dated evidence; missing/ambiguous identity: UNKNOWN.
- DATE1 vs filename-date mismatch: reject affected source row/session.
- Missing publication vintage for a feature: no look-ahead; feature/decision UNKNOWN.
- Threshold boundaries retain exact decimal semantics: 19.999999999999996 < 20.0; 20.0 >=20.0; 20.000000000000004 >20.0.
- Per-cutoff row ledger conserves denominators; CSV/JSON/summary counts must be identical integers.
- H+3 DATA_CONTAMINATED n=24 must remain quarantined below n=50.

## 5. Current blockers / acceptance status
- Forward-label correctness: OPEN / NOT ACCEPTED.
- PIT eligible-universe membership: OPEN.
- ISIN continuity and dated symbol mapping: OPEN.
- Source-vintage / as-of availability: OPEN.
- Canonical session-spine / source DATE1 semantics: OPEN; canonical panel is research-only.
- Raw 200-session recovery: 198/200 verified; 2 UNKNOWN (2026-02-01 and 2026-11-08); no status upgrade.
- H+3 DATA_CONTAMINATED: 24 matured vs 50 minimum; UNKNOWN.
- V11.4 validation: BLOCKED / NOT_ADMISSIBLE.
- V2 document review: prior 12/12 document-level PASS reused; implementation remains NOT_AUTHORIZED.
- V11.3 cost-aware replay: UNKNOWN / NOT_AUTHORIZED / NOT_RUN.
- Run #416 H+5 parser reconciliation: RESOLVED at 613; no repeat.

## 6. Change boundary and invariants
This part is a static audit and acceptance-contract pinning only. No code/tests executed, no implementation, no data acquisition, no workflow dispatch, no backtest, no production integration. No Engine A–E / CORE-672 rebuild. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2, weights, thresholds and workflows unchanged. ₹0; no paid APIs or external contact. No synthetic rows, fabricated timestamps, guessed mappings, forward-fill or look-ahead. UNKNOWN is neither PASS nor FAIL. Implementation requires explicit user authorization.

## 7. Exact next action
Do not repeat this static audit. The next high-impact task is a bounded, isolated, offline test-harness proposal and test-fixture inventory using retained artifacts only; do not implement or run it until explicit approval. In parallel, recover only the two exact missing raw source members if supplied/located, then verify byte count, SHA-256, DATE1 and provenance. V11.4 remains blocked until all admission gates pass.
