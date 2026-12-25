# PRECISION-WIRES V11.3 — Research Verification 107, Part-42
**Date:** 20-Dec-2026 (Asia/Kolkata)
**Priority:** 100/100 — Fixed Rolling Backtest and Continuous Improvement Rule
**Scope:** Read-only source-contract audit of V11.4 training-label maturity and no-lookahead; reconcile Part-41 into the Master Ledger; preserve all prior PASS/FAIL/UNKNOWN boundaries. No engine rebuild, code edit, test execution, workflow dispatch, data acquisition or backtest.

## Decision
`PART42_TRAINING_LABEL_MATURITY_LOOKAHEAD_GAP_CONFIRMED_STATICALLY__PART41_AND_PART42_LEDGER_SYNC_REQUIRED__NO_CODE_CHANGE_NO_BACKTEST`

## 1. Mandatory continuity preflight and PASS reuse
- Read the complete current main-branch Master Continuity Ledger, 1,077,250 characters, blob SHA-1 `a1678d0ab40c9c1bacbd81687dda73ade0f6758f`. Its tail ended at Part-40; Part-41 report and QA existed on main but were not yet appended to the ledger.
- Read Part-41 report blob `f9c31ec2fbbae88507ef26d39cd68765e0f735fa` and QA blob `9dd4d1178758376bedb916dfbaee22510ad44c52`.
- Library search checked relevant Part-41 and prior static/backtest continuity materials. The surfaced Library Part-41 file is a different historical Part-41 from Research Verification 106 (17-Dec-2026); it is not substituted for Research Verification 107 Part-41.
- Reused Part-81 static code audit, Part-10 exact-session acceptance contract, Part-36 metric-status reconciliation, Part-37 exclusion reconciliation, Part-38 session-calendar authentication, Part-39 200/200 raw-byte integrity and Part-40 PIT/MII boundary.
- No Engine A–E, CORE-672, production selector, ranking, canonical panel, raw archive, H+5 parser work, 6,196-row exclusion work, or prior PASS artifact was rebuilt.

## 2. Exact current source identity
- File: `pipeline/walk_forward_backtest.py`
- Current main-branch Git blob SHA-1: `d085f7a2d35a88b4c4eaba65144a429a06961b09`.
- Re-fetched and inspected the source sections containing `future_outcomes()`, `_calibrated_probability()`, and the `main()` training loop and metric serialization.
- The source identity matches the Part-81 and Part-10 audited blob. This is a read-only source inspection; no execution was performed.

## 3. New 100/100 finding — training labels are not proven mature before each cutoff
The source builds training rows inside each cutoff loop as follows:
- `prior = df[(df["DATE"] < dt) & (df["HISTORY_DEPTH_AT_T"].fillna(0) >= 20)]`
- It then creates WIN5_H1 / WIN10_H3 / WIN20_H5 from precomputed FUT1/FUT3/FUT5 outcome columns.
- It does not filter the training rows to require that each row's complete forward label window ends strictly before the current evaluation cutoff `dt`.
- `_calibrated_probability()` performs a chronological 80/20 split of the supplied training rows, but it has no current evaluation-cutoff argument and no check that each training label was fully observed/matured before that cutoff.
- The `dates[-6]` rule limits evaluation cutoffs near the end of the dataset; it does not remove recent pre-cutoff training rows whose future outcome window can overlap or cross the current cutoff.

**Static conclusion:** the code's `DATE < dt` filter proves only that the feature-row date is earlier. It does not prove that the target outcome was already known before `dt`. Training-label look-ahead is therefore a confirmed implementation-to-contract gap. This is distinct from Part-81's already-known per-symbol shift/partial-window/session-spine defect.

Classification: **CONFIRMED STATIC CONTRACT GAP / HIGH IMPACT / 100 of 100**. This finding quarantines affected V11.4 historical performance claims. It is not a newly executed leakage test, does not quantify the number of affected rows, and does not imply a measured performance percentage.

## 4. Reused defects and corrected statuses — no duplicate work
| Item | Controlling evidence | Part-42 status |
|---|---|---|
| Per-symbol shift + rolling partial forward labels; no canonical session join | Part-81 / Part-10 | Reused: HIGH-IMPACT NOT PASS |
| Training labels not required to mature strictly before each cutoff | Part-42 source inspection | NEW: CONFIRMED STATIC GAP |
| Run #416 H+5 613 vs 616 parser discrepancy | Part-11 / Part-82 / Part-36 | RESOLVED; do not reopen |
| Run #553 H+5 563 vs 568 parser discrepancy | Part-82 / Part-36 | RESOLVED; do not reopen |
| Run #553 original JSON recall/base-rate raw-vs-eligible denominator mismatch | Part-36 / Part-37 / Part-83 | FAIL/OPEN; 6,196 exclusions separately reconciled in Part-37 |
| Part-39 raw byte integrity | Part-39 | 200/200 PASS; reused |
| PIT membership / historical ISIN continuity | Part-40 | 0 accepted / BLOCKED; reused |
| NSE downstream simulation-use permission | Part-12 / Part-41 | UNRESOLVED HARD GATE; reused |
| Fixed Rolling Backtest | controlling gates above | BLOCKED / NOT RUN |

The Part-36 erratum remains controlling: H+5 parser differences are resolved, but Run #553 original JSON recall/base-rate population mismatch is not. Part-37 resolves the exclusion mechanics, not the producer denominator mismatch.

## 5. Acceptance contract for any future separately authorized research-only correction
No implementation is authorized or performed in this part. Before any future backtest:
1. Build exact exchange-wide T+1/T+3/T+5 outcome joins; no per-symbol row compression and no partial numeric horizons.
2. For every training cutoff (T), admit a training row only if its entire required target horizon is MATURED_VALID and the final outcome session is strictly earlier than (T); preserve missing/unknown/censored rows outside denominators.
3. Keep feature availability/source vintage no later than the relevant cutoff; no post-cutoff revision or future event may enter the training features.
4. Add negative tests where a prior feature date has a label window crossing the evaluation cutoff; the row must be excluded. Add boundary tests for exact maturity, missing middle session, partial H+5, and final horizon session equal to cutoff.
5. Keep RAW_DATE_ONLY and ELIGIBLE_UNIVERSE denominators separate; derive CSV and JSON from one canonical row-level metric ledger with integer conservation and Decimal parity.
6. Keep PIT membership, SYMBOL+SERIES+ISIN continuity, NSE downstream-use permission, source vintage and full raw evidence as independent hard gates.
7. No code edit, test execution, workflow dispatch, or production integration until separately authorized and all relevant permissions are satisfied.

## 6. Part-41 / Part-42 ledger synchronization
Part-41 report and QA were present on main but absent from the ledger tail. This Part-42 operation appends both Part-41 and Part-42 records to the existing ledger without deleting or rewriting prior history, then verifies the updated ledger and both new artifacts by GitHub read-back.

## 7. Invariants and final status
- Engine A–E / CORE-672 (56×12) / Production Selector / RANKING_SCORE / +1 PRESSURE_FADE changes: 0.
- Code changes: 0. Tests/workflows/backtests dispatched: 0.
- Raw NSE acquisition or processing for simulation: 0. External contact: 0. Spend: ₹0.
- No synthetic rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling or proxy labels.
- Fixed Rolling Backtest: BLOCKED / NOT RUN. No accepted 2%–20% accuracy or profitability percentage.
- UNKNOWN is neither PASS nor FAIL.

## 8. Final decision
Part-42 establishes a new static no-lookahead defect: training outcomes are not explicitly required to mature strictly before each evaluation cutoff. The existing session-spine/partial-window defect remains independently open. H+5 parser issues remain resolved; Run #553 denominator mismatch, PIT identity, source vintage and NSE use permission remain separately blocked. Part-41 and Part-42 are recorded in the append-only Master Continuity Ledger. No production behavior was changed.
