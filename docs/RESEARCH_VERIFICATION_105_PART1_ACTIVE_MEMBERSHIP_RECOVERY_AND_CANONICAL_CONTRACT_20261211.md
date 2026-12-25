# Research Verification 105 Part-1 — Active Membership Recovery & Canonical Contract (11-Dec-2026)

## 1. Continuity preflight / PASS reuse
- Re-read the current Master Continuity Ledger and latest RV104 Part-4 reports.
- Reused the corrected 20-Nov-2026 PIT Security Master evidence without retest: archive SHA-256 941f5c46fc6d6c9c505a152a747bb025134f789265893cfa86e52ef332f32d59; GZIP SHA-256 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d; decompressed CSV SHA-256 63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad; 48,153×120; same-date Bhavcopy identity 3,742/3,742.
- No ZIP retest, raw archive replay, workflow dispatch, NSE acquisition, production change, or user re-upload request.

## 2. Active-membership evidence recovery
- Searched Library records for dated 20-Nov-2026 NSE active/eligible membership, Equity/SME trading-list snapshots, source receipt/manifest, and related historical filenames.
- Search surfaced only archived references to the current NSE “Securities available for Trading” page and undated/current Equity/SME CSV links; no dated 20-Nov-2026 snapshot bytes, retrieval receipt, publication timestamp or SHA-256 manifest was found in the searched scope.
- The accepted PIT CM Security Master is an identity/security-master source; it does not independently prove active/eligible membership. Same-day Bhavcopy's 3,742 observed securities do not prove the full eligible exchange universe.
- Status: active-membership source = NOT_FOUND_IN_SEARCHED_SCOPE / UNKNOWN; universe = UNKNOWN/BLOCKED; expected_symbols_by_cutoff not established. No inferred universe and no decision rows emitted.

## 3. Canonical validator/contract consistency
- Inspected both contract implementations on branch `research/point-in-time-decision-ledger-contract-20261210`, base commit `4f4582c967ccb8f4cf91e1aec46a1f07a94d13d7`.
- Documented canonical wire-contract decision: adopt the newer PIT QA schema/validator as PIT-DL-CANONICAL/1.0; retain legacy `decision_ledger_contract.py` as a CORE-672 diagnostic adapter/reference, not a second canonical decision schema.
- Adapter must preserve 56×12 STEP_ID/FILTER_ID composite diagnostic slots, preserve POSITIVE/NEGATIVE/UNKNOWN distinctions, and not convert all diagnostics into hard gates by default.
- Explicit safety requirement: absent expected-universe evidence must return BLOCKED_UNKNOWN / UNIVERSE_MEMBERSHIP_UNKNOWN; a zero-row evidence-gap audit must never be accepted as PASS.
- Decision document created on research-only branch: `docs/POINT_IN_TIME_DECISION_LEDGER_CANONICAL_CONTRACT_V1_0_20261211.md`; commit `6d99e7cd2ac5136d1748546b0c9ae8077ee5d678`.
- This is a contract decision document only. Adapter implementation and acceptance tests remain OPEN; no full-universe ledger built and no test PASS claimed.

## 4. Progress log
### Completed
- Prior PIT Security Master and Bhavcopy identity PASS reused.
- Targeted active-membership recovery search completed; evidence gap explicitly retained.
- Canonical contract/version decision documented in research-only branch.

### Rejected / not accepted as substitutes
- Current NSE live “Securities available for Trading” page or current Equity/SME CSV links.
- 05-Oct daily OHLCV workbook / mixed-series master workbook.
- 20-Nov same-day Bhavcopy symbols (3,742 rows) as a proxy for full active membership.
- PIT CM Security Master identity rows alone as proof of active/eligible membership.

### Open / next actions
1. Recover only the authentic dated 20-Nov-2026 active/eligible NSE membership snapshot and its source receipt/manifest/hash from retained records; if unavailable, request only that exact source.
2. Implement the versioned adapter and envelope-level zero-row BLOCKED_UNKNOWN rule on the research-only branch.
3. Add deterministic tests for 56×12 composite coverage, status mapping, timestamps/vintage/hash provenance, and unknown-universe handling.
4. Only after the dated membership source and contract tests pass, run a ≤10-minute offline one-cutoff audit using the accepted canonical panel.
5. Save report, QA, rejected items, hashes and next action to the Master Continuity Ledger.

## Invariants
₹0; free official sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps, look-ahead, repeated PASS work, workflow dispatch, or production modification. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 and Engines A–E unchanged. GCR and 63-country cohort/matrix remain PAUSED and preserved. 200-session semantic acceptance remains BLOCKED (188 distinct DATE1 dates / 12 holiday duplicates); 12 target-date ZIP QA remains PRIOR TEST REPORTED BY USER — EVIDENCE RECOVERY REQUIRED, no rerun.
