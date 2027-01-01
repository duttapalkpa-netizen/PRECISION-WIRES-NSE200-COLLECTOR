# PRECISION-WIRES V11.3 — PART-111/37
Date: 2027-01-01 (Asia/Kolkata)
Priority: 100/100
Mode: retained Library evidence only; aggregate candidate-gate audit; ₹0.
Scope: Determine whether the retained 2,991-symbol research-only candidate/security-master file can supply a currently admissible candidate set or frozen selector evidence.
No collection, replay, backtest, workflow dispatch, production change, or merge.

## 1. Mandatory preflight
- Main Ledger live blob SHA-1: `5e877839892968a1bc45bb8e153ed35563fa5511`; visible canonical tail remains Research 109 / Part-62 and does not reconcile recent PART-111 work.
- PART-111/36 retained report and QA read-back: 200-session coverage scope reconciled; PIT eligible-universe admission NOT_ACCEPTED; frozen selector prediction gate has zero admitted snapshots; G0 BLOCKED.
- G0 register blob SHA-1 reused from PART-111/36: `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision BLOCKED; approval provenance UNVERIFIED.
- Prior PASS checks not rerun.

## 2. New reproducible research output — retained candidate admission coverage
Source: `research_only_2991_official_security_master_exception_resolution_v1.csv`
- Bytes: 3,864,950
- SHA-256: `3347bddc4a825a25e3d6545d4f0b68bbac8a6b26a7e7129b1418eb3de4ec870b`
- Rows × columns: 2,991 × 67
- Unique symbols: 2,991; duplicate symbol rows: 0
- Candidate date equals source-latest date: 2,991/2,991. This is an internal row-date consistency flag only; it does not make the file current today.
- Latest source date: 2026-11-05 (57 calendar days before 2027-01-01).

### MII coverage and eligibility classification
- No MII coverage: 2,743/2,991 (91.71%).
- Exact symbol MII matches: 247/2,991 (8.26%).
- Alias collision: 1/2,991.
- Within the 247 exact MII matches: 194 normal-market-ineligible; 46 eligible-flag-but-not-open; 7 suspended/deleted.
- The one alias collision remains HOLD; it is not resolved by inference.

### Combined research gate
- `UNKNOWN_HOLD_MII_COVERAGE_ABSENT`: 2,704
- `HOLD_STALE_CANDIDATE`: 209
- `HOLD_STALE_NO_MII_COVERAGE`: 39
- `HOLD_MII_NOT_OPEN`: 38
- `HOLD_STALE_ALIAS_COLLISION`: 1
- No row has a PASS combined research gate.

### Official security-master identity result
- Exact current official master match: 2,936
- Official symbol-change resolution: 37
- No match in supplied master/change files: 18. Absence is not proof of delisting or ineligibility.

## 3. Interpretation and measurable correction
This file is a research-only ranked candidate/security-master exception table, not a timestamped frozen production-selector prediction matrix. Its 2,991 rows cannot be substituted for a complete dated eligible universe, and its current-master resolution cannot establish per-session PIT membership. The 57-day-old source cutoff also prevents it from being treated as a current watchlist.

The audit therefore blocks a common invalid inference: high score or an official identity match does not imply a current eligible tradable candidate. No stock is promoted as a current 2%–5% signal from this file.

## 4. Accuracy and metric boundary
- Frozen selector positive/negative snapshots: NOT PRESENT.
- Dated eligible-universe membership: NOT ESTABLISHED.
- PIT-admitted matured labels: NOT ACCEPTED.
- TP, FP, FN/missed winners, TN, precision and recall: NOT_COMPUTABLE.
- Candidate non-capture must not be relabelled as false positive.
- This is a measurable admission/coverage audit, not predictive accuracy improvement.

## 5. Invariants and controls
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and separate GCR unchanged.
No new collection, endpoint probing, replay, backtest, workflow dispatch, production edit or spend. ₹0.

## 6. Artifacts
- Source file SHA-256: `3347bddc4a825a25e3d6545d4f0b68bbac8a6b26a7e7129b1418eb3de4ec870b`.
- Sanitized aggregate summary CSV: `PART111_37_CANDIDATE_GATE_COVERAGE_SUMMARY.csv`.
- QA JSON: `PART111_37_QA.json`.
- This report: `PART111_37_EVIDENCE_REPORT.md`.

Decision:
`PART111_37_RETAINED_2991_CANDIDATE_GATE_AUDIT_PASS_DESCRIPTIVE__2743_MII_COVERAGE_ABSENT__247_EXACT_MII_ROWS_CLASSIFIED_INELIGIBLE_OR_NOT_OPEN_OR_SUSPENDED_DELETED__1_ALIAS_COLLISION__NO_FROZEN_SELECTOR_PREDICTIONS__NO_PIT_UNIVERSE__SELECTOR_METRICS_NOT_COMPUTABLE__G0_BLOCKED__NO_PRODUCTION_CHANGE__INR0`
