# PRECISION-WIRES V11.3 — Research Verification 107, Part-52
**Date:** 21-Dec-2026 (Asia/Kolkata) | **Priority:** 100/100
**Scope:** Read-only static design audit; December 2026 closeout plan; same-population, per-horizon metric contract. No code/test edits, tests, workflows, backtests, NSE access or production integration.

## Decision
`PART52_CLOSEOUT_PLAN_AND_MATURED_METRIC_CONTRACT_SPECIFIED__IMPLEMENTATION_AND_ACCEPTANCE_GATES_PENDING__FIXED_ROLLING_BACKTEST_BLOCKED`

## 1. Continuity preflight and reuse
- Re-read Part-51 branch ledger blob `3cbcb8be4aa2a53b8c6327f75e61f094dfbe3a41`, report blob `a36c77e7bddb6a3446f494a31a40505c768ea836`, QA blob `8db5a9bef061d0b055e7b1c26543eca56b06a907`.
- Reused Library Mother File Continuation 1–53 and Master Research Archive 1–81; no Engine A–E, CORE-672, raw archive or accepted PASS work rebuilt.
- Re-read production source `pipeline/walk_forward_backtest.py`, blob `d085f7a2d35a88b4c4eaba65144a429a06961b09`; confirmed the Part-51 observations at lines 515–540, 591–616, 659–675, 691–705 and 729–740.
- Created isolated branch `research-only/part52-december-closeout-metric-contract` from Part-51 commit `578405f549437143bdbb2f1746b4239c6f9d2f38`.

## 2. Part-52 static design result
The inspected output path contains prediction rows and aggregate metric fields, but the inspected metrics schema does not emit the full per-cutoff × target × horizon disposition counters needed to reconcile scored, selected, matured, censored, UNKNOWN and invalid rows. The Part-51 metric-population mismatch therefore remains unresolved. This is a source/schema inspection, not a runtime result; no affected-row count or performance metric is asserted.

## 3. Required metric contract (SPECIFIED_NOT_IMPLEMENTED)
The minimum grain is one record per **frozen cutoff × target × horizon × population**. A stable row identity must include candidate/security identity, exchange session, cutoff, horizon, target, and source-vintage reference. Duplicate candidate/session keys must be rejected or explicitly dispositioned; never silently deduplicated.

Required integer counters:
- `raw_date_rows`: all rows on the cutoff date, diagnostic-only population.
- `eligible_universe_rows`: rows satisfying the frozen PIT membership, identity, series, session, liquidity/history and source-validity rules.
- `scored_candidate_rows`: eligible rows actually scored by the frozen selector.
- `selected_top_n_rows`: rows selected by the frozen Top-N rule.
- `matured_label_rows`, `immature_or_censored_rows`, `availability_unknown_rows`, `source_unknown_rows`, `invalid_identity_rows`, `invalid_action_rows`, `duplicate_or_conflict_rows`.
- `matured_winner_rows`, `matured_nonwinner_rows`, `selected_matured_rows`, `selected_matured_winner_rows`.

Required invariants, independently for each cutoff × target × horizon:
1. Every input candidate receives exactly one terminal disposition; no row silently disappears or appears twice.
2. `eligible_universe_rows = matured_label_rows + immature_or_censored_rows + availability_unknown_rows + source_unknown_rows + invalid_identity_rows + invalid_action_rows + duplicate_or_conflict_rows`, provided categories are mutually exclusive by precedence. If the implementation needs overlapping diagnostic flags, publish a separate mutually exclusive terminal-disposition count and do not sum overlapping flags.
3. `matured_label_rows = matured_winner_rows + matured_nonwinner_rows`.
4. `selected_top_n_rows = selected_matured_rows + selected_immature_or_censored_rows + selected_unknown_or_invalid_rows`; publish selected terminal dispositions explicitly.
5. Precision = selected matured winners / selected matured labels. Recall = selected matured winners / matured winners in the same declared eligible-universe population. Base rate = matured winners / matured labels in that same eligible universe. Lift = precision / same-population base rate; undefined when denominator/base rate is zero.
6. Calibration, Brier/log-loss and winner/nonwinner separation use only matured, source-valid labels and the matching probability population. UNKNOWN/censored labels never become 0.
7. Publish `RAW_DATE_ONLY` and `ELIGIBLE_UNIVERSE` as separate populations. Never use a RAW_DATE_ONLY denominator with an ELIGIBLE_UNIVERSE numerator, or vice versa.
8. H+1/H+3/H+5 maturity is based on the exact exchange session spine and label availability timestamp; all required sessions must exist. Calendar-day arithmetic, partial windows, forward-fill, imputation and boolean-to-integer coercion before maturity validation are prohibited.
9. Target definitions remain separately reported for +2%, +5%, +10%, +15%, +20% at H+1/H+3/H+5 where the data can mature. Do not infer unsupported target/horizon availability.
10. Each aggregate must be reproducible from its row-level disposition ledger with exact integer parity; metrics must expose numerator, denominator, population, maturity rule, cutoff, source vintage and exclusion counts.

## 4. December 21–31 closeout execution plan (conditional, dependency-first)
- **21 Dec:** continuity preflight, closeout dependency register, metric contract and blockers frozen (this Part-52 scope).
- **22 Dec:** obtain/record explicit test-only authorization status; separately record whether any NSE source retention/simulation/backtest-use permission is documented. Without permission, stop those dependent branches.
- **23–24 Dec:** resolve only the two known missing raw session files and official session-spine / date-semantic acceptance, if a permitted zero-cost official route exists. Otherwise document exact blockers; do not fabricate or substitute.
- **25–26 Dec:** resolve PIT active/eligible membership and historical symbol/ISIN continuity; separately verify Macro-Geo source groups only where official raw evidence and permitted access exist.
- **27–28 Dec:** after authorization, implement/validate research-only maturity, row-disposition and same-population metric contract in isolation; do not modify production selector or workflows.
- **29–30 Dec:** only if all upstream gates are accepted, run the authorized bounded offline validation and, if separately permitted, the fixed rolling backtest; reconcile artifacts, integer counts, source vintages and hashes.
- **31 Dec:** publish a final research status paper distinguishing ACCEPTED, BLOCKED and UNKNOWN, link every artifact/commit/hash, and state whether the objective is complete or remains blocked.

This is a dependency-based plan, not a promise that external permissions, missing official files or historical evidence will become available by the deadline. Any blocked gate remains BLOCKED/UNKNOWN; the final paper can be completed without misrepresenting research acceptance.

## 5. Hard gates carried forward
- Raw archive: 198/200; `sec_bhavdata_full_01022026.csv` and `sec_bhavdata_full_08112026.csv` remain UNKNOWN.
- Exchange session-spine semantic acceptance unresolved.
- PIT active/eligible membership and historical ISIN continuity: 0 accepted / BLOCKED.
- NSE downstream simulation/backtest-use permission: UNRESOLVED / HARD GATE.
- Matured labels, stable candidate disposition, row conservation and same-population metrics: NOT ACCEPTED.
- Fixed Rolling Backtest: BLOCKED / NOT RUN. No numeric precision/recall/hit-rate/profitability claim and no candidate release.

## 6. Authorization and non-action record
Part-52 is read-only specification and planning. Research code/test edits 0; tests executed 0; workflow dispatches 0; backtests 0; NSE requests/downloads/processing 0; external contact 0; spend ₹0. Part-14/26 explicit test-only authorization remains pending. Production changes, merge, workflow dispatch and backtest remain separately unauthorized.

Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
