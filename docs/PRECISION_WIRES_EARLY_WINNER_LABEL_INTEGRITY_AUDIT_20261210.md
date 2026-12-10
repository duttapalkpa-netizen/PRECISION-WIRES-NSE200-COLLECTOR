# PRECISION-WIRES Early-Winner Label Integrity Audit — 2026-12-10

**Decision:** BLOCKED — the current walk-forward target labels are not fit for winner-capture measurement. Existing immutable lesson IDs are updated by evidence; no duplicate lesson is created.

## 1. Scope and preservation
- Re-read `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md` and the 10-Dec GCR pause/handover.
- GCR remains PAUSED. No GCR work, workflow dispatch, selector/production change, or historical PASS rewrite.
- Inspected current default-branch source and the isolated prospective-tracker branch only.
- No NSE data was fabricated or used in the unit fixture; no market outcome or stock performance claim is made.

## 2. Current-source findings

| Component | Current evidence | Decision |
|---|---|---|
| `pipeline/walk_forward_backtest.py` | Blob SHA-1 `d085f7a2d35a88b4c4eaba65144a429a06961b09`; `future_outcomes()` still uses `shift(-1).rolling(h,min_periods=1).max()` for H+1/H+3/H+5 highs and the same max operation for future closes. | H+3/H+5 label windows are trailing/partial, not exact T+1…T+h; close label is max future close, not terminal T+h close. NOT ACCEPTED. |
| `prospective_watchlist_tracker.py` on `audit/prospective-selector-tracking` | Blob SHA-1 `d211c32d2781c3523a78d5c8b53faa1993c5a0a8`; it checks a session spine, exact expected next 1/3/5 sessions, requires each expected price date, and records horizon end dates. | Calendar-aware selected-cohort tracker logic exists on the audit branch; it does not create a complete full-universe per-symbol inclusion/exclusion/filter decision ledger. |
| `collector/build_200_sessions.py` | Blob SHA-1 `a5677a5f3d8a32f20e2e97a6593269f1127eb1d8`; DATE is assigned from filename. | Filename date alone is not independent source-date proof. |
| `qa/validate_dataset.py` | Blob SHA-1 `35bc5d1961fe726ccb005751f4de1ce4d3b20ae5`; QA counts requested files/session labels and duplicate SYMBOL+DATE but does not prove unique official sessions or source DATE1 parity. | QA PASS cannot be treated as semantic session acceptance. |

## 3. Deterministic unit-fixture reproduction (not market data)
A six-value monotonic fixture was used solely to test the mathematical behavior of the existing rolling expression. It is not an NSE observation and is not included in any performance denominator.

| Horizon | Existing expression | Correct complete forward window | Finding |
|---|---|---|---|
| H+1 | [101, 102, 103, 104, 105, NA] | [101, 102, 103, 104, 105, NA] | This fixture aligns |
| H+3 | [101, 102, 103, 104, 105, 105] | [103, 104, 105, NA, NA, NA] | Partial/trailing windows; false maturity |
| H+5 | [101, 102, 103, 104, 105, 105] | [105, NA, NA, NA, NA, NA] | Partial/trailing windows; false maturity |

The same function calculates `FUT{h}_CLOSE_PCT` from the maximum of future closes. A close-to-close label must instead use the terminal close at the exact T+h session. Therefore neither H+3/H+5 high labels nor the close-path labels may be used to claim target capture until corrected and independently tested.

## 4. Lesson linkage — append evidence, no duplicate IDs
- **PW-LSN-20261121-001** — existing forward-label defect: current default-branch source remains at the same blob SHA; deterministic fixture independently reproduces H+3/H+5 partial-window behavior. Status remains VERIFIED / OPEN / NOT_ACCEPTED.
- **PW-LSN-20261123-001** — session-spine/holiday semantic defect: current build/QA code still does not independently prove filename date against source DATE1 and official distinct-session membership. Status remains VERIFIED / OPEN.
- **PW-LSN-20261125-001** — exact outcome maturity/end-date discipline: the audit-branch tracker has exact expected-session and outcome-end-date checks, but its selected-cohort coverage is not a full-universe decision ledger. Status remains OPEN for full-universe use.
- **PW-LSN-20261202-001** — security-master coverage: no new identity reconciliation was run; status unchanged.

## 5. Acceptance gate before any winner-capture score
1. Create a research-only corrected label implementation; do not alter production selector/ranking/CORE-672/Engines A–E.
2. Add deterministic regression tests proving: H+1/H+3/H+5 use exactly T+1…T+h distinct official sessions; incomplete horizons remain null/IMMATURE; H+1/H+3/H+5 close-to-close uses exact terminal T+h close; no symbol row may skip a missing session and silently mature.
3. Join the accepted official session spine and require source DATE1 = requested DATE for every raw session; reject holiday duplicates, missing dates and date mismatches.
4. Build a separate full eligible-universe point-in-time decision ledger: one row per eligible symbol/cutoff, universe inclusion/exclusion, rank, per-filter PASS/FAIL/UNKNOWN, source timestamp/vintage, and code/config hashes. Missing trace remains UNKNOWN.
5. Only then reconcile the ledger to accepted official NSE high/close/corporate-action outcomes; unique symbols and signal rows remain separate.

**Expected bounded artifacts:** `forward_label_regression.json`, `calendar_aware_tracker_regression.json`, `nse_eod_source_manifest.json`, `security_master_universe_reconciliation.json`, `point_in_time_decision_ledger_audit.json`.

**Acceptance:** all deterministic tests PASS; exact official session/date parity; no partial horizon labels; terminal-close parity; no look-ahead; complete symbol identity or explicit source-backed exclusion; reproducible hashes. Until then, historical H+3/H+5 capture, false-positive, missed-winner and predictive-lift metrics remain UNKNOWN / NOT VALIDATED.

## 6. Progress log
- Completed: current source inspection; selected-cohort tracker vs full-universe coverage distinction; deterministic reproduction; existing lesson linkage.
- Rejected: no new stock picks from stale/invalid labels; no market metrics from unit fixtures; no production patch; no GCR work; no workflow dispatch.
- Next: isolated research-branch label correction + regression suite, then exact official-session and full-universe decision-ledger feasibility audit.

**Constraints:** ₹0; free official sources only; no synthetic market rows, fabricated timestamps, forward-fill, guessed mappings or look-ahead.