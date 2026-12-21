# PRECISION-WIRES V11.3 — Research Verification 107, Part-50
**Date:** 21-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — Fixed Rolling Backtest and Continuous Improvement Rule  
**Scope:** Read-only static audit of production walk-forward candidate/label disposition and row-conservation observability, following Part-49. No code/test edits, test execution, workflow dispatch, backtest, NSE access or production integration.

## Decision
`PART50_PRODUCTION_WALK_FORWARD_HAS_NO_CANDIDATE_DISPOSITION_LEDGER__HORIZON_LABELS_ARE_INTEGERIZED_BEFORE_MATURITY_FILTER__RAW_DATE_AND_ELIGIBLE_POPULATIONS_NOT_RECONCILED__STATIC_ONLY__TEST_AUTHORIZATION_PENDING__FIXED_BACKTEST_BLOCKED`

## 1. Mandatory continuity preflight and PASS reuse
- Re-read Part-49 branch Master Continuity Ledger blob `9fcf4967904350c7db13b23975b2a3d4f8d2357d`, Part-49 report blob `f2493edc1497e2bf6d6f28cbd6c48bf2153e3e31`, and QA blob `4aebe19451130f30ca1208b857472c612778d67c`.
- Reused Part-48 research-only helper blob `a23695f415dc2901562e6a00c42886229a35fe46` and Part-48 test blob `94b23c913b7a977c27f680b5e36253aab9030b17`; no duplicate tests or accepted PASS work recreated.
- Reused Library Mother File Continuation 1–53, Part-94 raw-session recovery, and Part-34 identity reconciliation. Part-94 remains 198/200; two raw files UNKNOWN. Part-34 current-master matches are not PIT membership or historical ISIN continuity.
- Inspected production `pipeline/walk_forward_backtest.py`, blob `d085f7a2d35a88b4c4eaba65144a429a06961b09`, at future outcomes, cutoff candidate/training selection, calibration, universe output and metric construction. Part-48 helper remains research-only and is not imported into production.
- Created isolated branch `research-only/part50-candidate-row-conservation-static-audit` from Part-49 commit `4c350805f451579026900b372d926b2060343f37`.

## 2. Static findings — production walk-forward label path
1. `future_outcomes()` (around lines 101–110) computes H+1/H+3/H+5 maxima using `shift(-1).rolling(h, min_periods=1)`. Partial windows can yield numeric values; no explicit exact-H session maturity mask is visible in this function.
2. At each cutoff, candidate rows are selected by date, non-null `TOMORROW_EXPANSION_SCORE`, and `HISTORY_DEPTH_AT_T >= 20` (around lines 525–528). No input count plus mutually-exclusive reason-coded dispositions are emitted for rows excluded at each stage.
3. Training rows are selected by `DATE < dt` and history depth, then abnormal-return rows are removed (around lines 530–533). No complete input-to-training disposition ledger or integer conservation equation is emitted.
4. Each target compares `FUT{h}_HIGH_PCT` to its threshold and immediately calls `.astype(int)` (around line 534), then `dropna` is called on features and already-integer targets (around line 535). A missing/partial future return can compare false and become zero before `dropna`; this later drop does not prove maturity. Static risk only; no affected-row count/runtime reproduction claimed.
5. Calibration helpers subsequently drop rows with missing feature/target fields and enforce minimum sample sizes (around lines 211–218 and 225–231), but do not preserve per-candidate exclusion reasons or reconcile drops to the original population.
6. Full-universe output rows are appended from the filtered cutoff frame (around lines 593–604), while the separate Top-30 prediction output is capped. Metrics later derive binary labels from forward returns using comparisons/integer conversion (around lines 735–741); missing outcomes may again be represented as false/zero unless a prior maturity gate exists. No per-horizon matured denominator ledger is emitted in the inspected path.
7. Candidate identity in these outputs is principally cutoff date plus symbol. The inspected path does not establish a stable row ID combining dated security identity/ISIN, symbol, series, session and source vintage, nor PIT active/eligible membership.
8. The production path does not explicitly report separate `RAW_DATE_ONLY` and `ELIGIBLE_UNIVERSE` populations with exact integer reconciliation. This is an acceptance gap, not a claim that a measured number of real rows was lost.

## 3. Required future disposition contract — specified only
A separately authorized research/test layer should classify each input candidate into exactly one mutually-exclusive bucket, with stable row identity: eligible and fully matured per horizon; immature/insufficient sessions; missing or duplicate expected-session observation; availability UNKNOWN; post-cutoff label or feature/source vintage; invalid security identity/PIT membership unresolved; corporate-action/price-basis unresolved; source/schema/row-key invalid; explicit out-of-scope/date-only population; or other reason-coded quarantine.

For each frozen fold and horizon publish:
`input_rows = eligible_rows + sum(mutually_exclusive_exclusion_buckets)`
with unexplained rows = 0. H+1/H+3/H+5 require independent maturity/availability masks and denominators. Preserve UNKNOWN/null rather than coercing it to a negative label. Reconcile `RAW_DATE_ONLY` separately from `ELIGIBLE_UNIVERSE`; report gross target-touch separately from cost-aware replay; retain exact Decimal CSV/JSON parity.

## 4. Part-49 and Part-50 combined gap register
- DUP01–DUP04, UNK01–UNK04, ROW01–ROW03, KEY01, VAL01–VAL02: specified in Part-49, not implemented or run.
- Production walk-forward direct PF assertions remain 0/12 per Part-47; no direct tests were added in Part-50.
- Candidate-level stable ID/disposition ledger: not present in inspected production path.
- Exact population conservation: not demonstrated.
- Independent horizon maturity masks and source-vintage/availability cutoffs: not established in inspected production path.
- Part-48 helper cannot close production gaps; it is one-fold/horizon research-only logic and has no population-level accounting.

## 5. Authorization boundary and non-action record
- Part-14/26 separate explicit test-only authorization remains pending. Part-50 continuation request authorizes this read-only audit only; it does not override the recorded separate test authorization gate.
- Production source edits: 0; research helper/test edits: 0; tests executed: 0; workflow dispatches: 0; backtests: 0.
- NSE requests/downloads/processing: 0; external contact: 0; spend: ₹0; no PR, merge or main-branch write.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.

## 6. Fixed Rolling Backtest hard gates
- Raw archive integrity: 198/200 verified; `sec_bhavdata_full_01022026.csv` and `sec_bhavdata_full_08112026.csv` remain UNKNOWN.
- Official exchange session-spine semantic acceptance: unresolved.
- PIT active/eligible membership and historical ISIN continuity: 0 accepted / BLOCKED.
- NSE downstream simulation/backtest-use permission: UNRESOLVED / HARD GATE.
- Matured H+1/H+3/H+5 label eligibility and row conservation: not accepted.
- Fixed Rolling Backtest: BLOCKED / NOT RUN. No 2%–20% precision, recall, hit-rate or profitability claim; no candidate release.

## 7. Next authorized step
Obtain explicit test-only authorization before adding or running isolated regression tests. If authorized, confine work to a separate research-only caller-level disposition/reconciliation module plus direct unit tests for duplicate/unknown revisions, stable row IDs, invalid keys/boolean returns and exact row conservation. Do not patch production walk-forward code, dispatch workflows, run backtests or integrate production without separate approvals.
