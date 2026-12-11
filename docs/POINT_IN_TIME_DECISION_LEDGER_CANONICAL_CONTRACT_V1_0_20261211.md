# Point-in-Time Decision Ledger — Canonical Contract Decision v1.0
**Date:** 11-Dec-2026  
**Scope:** Research-only; 20-Nov-2026 cutoff; no production integration.

## Decision
Adopt the newer `qa/point_in_time_decision_ledger.py` + `research/point_in_time_decision_ledger.schema.json` field model as the canonical decision-ledger wire contract, versioned here as **PIT-DL-CANONICAL/1.0**. Retain `research/decision_ledger_contract.py` as a legacy CORE-672 diagnostic adapter/reference only; it is not a second canonical decision schema.

Rationale: the newer model explicitly carries cutoff session, security-master snapshot hash, raw dataset and manifest hashes, source vintage, UTC decision/feature timestamps, code/config identity, separate identity/data/universe/eligibility states, and SELECTED/NOT_SELECTED/BLOCKED_UNKNOWN. Its tri-state semantics align with the fixed UNKNOWN rule. The older model's RUN_ID/CUTOFF_DATE and INCLUDED/EXCLUDED/UNKNOWN vocabulary is not wire-compatible and does not carry the same explicit point-in-time provenance fields.

## Versioned adapter contract
1. Preserve canonical decision fields and statuses from the v1.0 QA model. Do not silently rename or collapse UNKNOWN.
2. Map legacy `RUN_ID` to canonical audit-run metadata (not a substitute for cutoff provenance); map `CUTOFF_DATE` to `cutoff_session`; map `INCLUDED/EXCLUDED/UNKNOWN` to eligibility PASS/FAIL/UNKNOWN only when a documented rule and evidence support the mapping. Otherwise retain UNKNOWN.
3. Preserve each CORE-672 diagnostic as its own evidence row with both `STEP_ID` (1–56) and `FILTER_ID` (1–12), yielding 672 distinct composite slots per symbol/cutoff. The adapter must retain `POSITIVE/NEGATIVE/UNKNOWN` as diagnostic outcomes and must not automatically convert every diagnostic into a hard gate. A versioned mapping table is mandatory before normalization to canonical PASS/FAIL/UNKNOWN/NOT_APPLICABLE.
4. Duplicate keys, missing required evidence, invalid UTC timestamps, future feature timestamps, missing source hashes, and selected rows with unresolved hard gates fail closed.
5. The canonical contract must validate the audit envelope separately from rows. If dated expected-universe membership is unavailable, the audit result is `BLOCKED_UNKNOWN` / `UNIVERSE_MEMBERSHIP_UNKNOWN`, with zero decision rows explicitly treated as an evidence-gap result — never a PASS and never an inferred empty universe.
6. No symbol may be added from Bhavcopy-only observation, a current live NSE page, or an undated/different-date workbook to manufacture the expected universe.

## 20-Nov-2026 evidence boundary
- PIT CM Security Master: FOUND / prior QA PASS reused (48,153 × 120; source archive and member hashes preserved in the prior RV121 correction).
- Same-date Bhavcopy identity reconciliation: PASS, 3,742/3,742.
- Historical active/eligible membership snapshot: NOT_FOUND_IN_SEARCHED_SCOPE in the targeted Library and prior-record searches; status remains UNKNOWN/BLOCKED, not global absence.
- Therefore `expected_symbols_by_cutoff` is not currently established and a full-universe row build is prohibited.

## Acceptance tests required before any real ledger build
- Contract/schema version and adapter mapping are pinned and hashed.
- Envelope test proves missing expected-universe evidence returns BLOCKED_UNKNOWN, including the zero-row case.
- Positive, negative, unknown and not-applicable state mapping tests preserve distinctions.
- 56×12 composite slot completeness/uniqueness tests per symbol/cutoff; diagnostic states do not become hard gates absent explicit configuration.
- UTC/vintage/hash and look-ahead checks pass.
- No real-universe completeness PASS until an authentic dated 20-Nov membership source and source receipt/hash are accepted.

## Status / next action (updated 11-Dec-2026, RV106 Part-4)
**Canonical contract decision documented; research-only envelope gate and CORE-672 adapter implemented and read-back verified.** The adapter requires an explicit mapping table; unmapped legacy statuses remain UNKNOWN, and PASS mapping without source provenance is downgraded to UNKNOWN. The audit envelope returns BLOCKED_UNKNOWN when dated expected-universe evidence is absent/invalid; zero decision rows after membership acceptance return FAIL, never PASS.

Nine deterministic regression tests are authored in `tests/test_pit_dl_adapter_envelope.py`; execution is **NOT VERIFIED** and must not be reported as PASS. Next bounded action: run only `python -m unittest tests.test_pit_dl_adapter_envelope` (or the repository's established test runner) on this research branch and capture exact output. The 20-Nov active-membership source remains UNKNOWN/BLOCKED; RV106 Part-3 already documented the scope-limited recovery result. Do not repeat the same broad search. Do not build a real-universe ledger until the authentic dated source and receipt/hash are accepted. No fabricated rows.

## Invariants
₹0; official/free sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps, look-ahead, re-running prior PASS work, or re-uploading already-tested archives. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0 and GCR remain unchanged. GCR and the 63-country cohort/matrix remain PAUSED and preserved.
