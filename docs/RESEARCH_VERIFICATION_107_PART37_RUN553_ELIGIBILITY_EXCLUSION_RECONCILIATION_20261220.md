# PRECISION-WIRES V11.3 — Research Verification 107, Part-37

**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Rule:** Fixed Rolling Backtest and Continuous Improvement Rule  
**Decision:** `PART37_RUN553_6196_EXCLUSIONS_RECONCILED_TO_HISTORY_DEPTH_LT_20__1278_SCORE_MISSING_ROWS_ARE_SUBSET__ELIGIBLE_KEYSET_EXACT_MATCH__NO_PRODUCTION_CHANGE`

## 1. Mandatory continuity preflight / PASS reuse
- Re-read current main-branch Master Continuity Ledger through Part-36 and the exact Part-36 report/QA.
- Reused Part-83 raw-vs-eligible denominator root-cause evidence, Part-84 real-artifact shared metric-table validation, Part-85 exact-source-head producer shadow audit, and Part-87 fixed rolling protocol. No duplicate Engine A–E/CORE-672 work, canonical 200-session rebuild, or Part-11/82 parser reconciliation.
- Part-36 confirms the original Run #553 JSON recall/base-rate denominator mismatch remains FAIL/OPEN. Part-37 is limited to resolving the 6,196-row exclusion mechanics from the immutable artifact.

## 2. Immutable source and integrity
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`
- Workflow run: `50098090645`; artifact ID: `17138800063`.
- Artifact ZIP SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- Embedded processed panel SHA-256: `bfe1c0ae7d89c977d3ec32f85af83379ff85394473f2ce5b1ce99e94acfd32dd`.
- Embedded eligible-universe export SHA-256: `4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af`.
- Exact Run #553 source head: `bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd`; source `pipeline/walk_forward_backtest.py`, blob `d085f7a2d35a88b4c4eaba65144a429a06961b09`.
- Source eligibility logic: per cutoff, drop rows missing `TOMORROW_EXPANSION_SCORE`, then retain `HISTORY_DEPTH_AT_T >= 20`; exported `universe_pred` is formed from that eligible set.

## 3. Exact exclusion reconciliation
The 100 cutoff sessions span **2026-07-24 to 2026-12-10**.

| Population | Rows |
|---|---:|
| Raw date-only population (`all_by_date`) | 265,522 |
| Eligible universe export | 259,326 |
| Excluded | 6,196 |
| Conservation | 265,522 = 259,326 + 6,196 |

**Confirmed primary exclusion reason:** all 6,196 excluded rows have `HISTORY_DEPTH_AT_T < 20`; observed history depth is 1–19. The full exclusion count is therefore explained by the 20-observation minimum-history gate.

Additional diagnostic (not additive):
- 1,278 of the 6,196 excluded rows also have missing `TOMORROW_EXPANSION_SCORE`.
- 4,918 excluded rows have a non-missing score but fail the history-depth gate.
- There are **0** rows with `HISTORY_DEPTH_AT_T >= 20` and missing `TOMORROW_EXPANSION_SCORE`.
- The 1,278 score-missing rows are a subset of the 6,196 history-depth exclusions; do not add them to 6,196 as a second exclusion class.

## 4. Eligible export key-set validation
- Reconstructed eligible population: 259,326 unique `(CUT_OFF, SYMBOL)` keys.
- Original eligible export: 259,326 rows and 259,326 unique keys.
- Exact key-set comparison: **PASS**, 259,326 matched; 0 export-only; 0 reconstructed-only.
- Raw population includes 2,971 symbols; eligible export includes 2,931 symbols. Descriptive only; this does not imply point-in-time exchange membership.

## 5. Row-level evidence and QA
- Excluded-row CSV: `part37_run553_excluded_6196_row_level_evidence.csv`; 6,196 rows; SHA-256 `cad47be62792c08cd519c406e96be887f698f67d5ac5fbd0f7db1b55e6bed861`.
- QA JSON SHA-256: `3f7909df38ccb89d1bfc2607011e0972ec2e5f26138de5d646e93a4fd6b8b1ab`.
- CSV columns: `DATE`, `SYMBOL`, `HISTORY_DEPTH_AT_T`, score availability, and primary exclusion label.
- Assertions passed: population conservation, all excluded rows below 20 history observations, score-missing subset accounting, exact eligible key-set match, and export key uniqueness.

## 6. Acceptance boundary and remaining blockers
- **Part-37 PASS (bounded):** the exact 6,196 exclusions in Run #553 are reconciled to `HISTORY_DEPTH_AT_T < 20`, and the eligible export is exactly reproduced by cutoff-symbol keys.
- **Original JSON denominator defect remains FAIL/OPEN:** Part-37 does not alter the producer's `all_by_date` recall/base-rate calculation, patch code, or retroactively validate the original JSON.
- Fixed Rolling Backtest remains **BLOCKED / NOT RUN** under Part-87: exchange-wide session spine, full 200-session raw integrity, point-in-time active/eligible universe and historical ISIN continuity, source-vintage/permission, and matured-label gates are not all accepted.
- No prospective 2%–20% mover accuracy or profitability claim.
- No production code edit, workflow dispatch, merge, selector/ranking change, NSE request/download, external contact, or spend. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. ₹0. UNKNOWN is neither PASS nor FAIL.
