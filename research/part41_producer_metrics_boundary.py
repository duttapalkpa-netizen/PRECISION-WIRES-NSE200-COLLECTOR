# Research Verification 108 — Part-40: Run #553 Exact Row-Level Eligible-Universe Metric Replay
Date: 24-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Base continuity commit: 2b806e0f91ea85c54e3419dcb41b88008c5c44e7
Branch: research/part40-run553-row-level-metric-replay-20261224

## Decision
PART40_RUN553_ORIGINAL_ARTIFACT_REPLAYED_WITH_EXACT_PART31_ADAPTER__ROW_LEVEL_METRICS_INDEPENDENTLY_RECONCILED__ORIGINAL_PRODUCER_DEFECT_CONFIRMED__NO_PRODUCTION_CHANGE

## 1. Mandatory continuity preflight / no-repeat
- Reused Part-39 branch ledger and report; Part-39 exact Part-31 adapter 8/8 offline test result; Part-30 producer denominator defect; Parts 57/58/63/64/69 exact Run #553 artifact and metric audits.
- Re-read the exact adapter/test files from the Part-31 Git branch and verified Git blob SHA-1 and SHA-256 before execution. No adapter rewrite, no repeated 200-session raw-file audit, no duplicate aggregate-only recount, and no Engine A–E / CORE-672 rebuild.
- Downloaded the already-recorded original Run #553 workflow artifact ID 17138800063 solely to run the previously unexecuted row-level adapter replay. No new NSE data was collected.

## 2. Original artifact identity and integrity
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`.
- Source workflow run: `50098090645`; artifact ID: `17138800063`.
- ZIP size: 63,733,200 bytes.
- Independently recomputed ZIP SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd` — exact match to previously recorded immutable artifact identity.
- Eligible universe CSV: `outputs/backtest/walk_forward_universe_probabilities.csv`, 259,326 rows; 259,326 unique CUT_OFF+SYMBOL keys; 100 cutoffs.
- Selected predictions CSV: `outputs/backtest/walk_forward_predictions.csv`, 3,000 rows; 3,000 unique CUT_OFF+SYMBOL keys.
- Selected keys are a strict subset of eligible-universe keys. Selected and universe FUT1/FUT3/FUT5 outcome labels match exactly for all selected rows.
- Exact Part-31 adapter Git blob SHA-1 `7d11f4a833cc6507aa0591706c63e16b26470c91` and SHA-256 `bf7b1912b0ab4e141b50781cd3218cf50bf898d2a4ea317351b51988bcbc523e` verified.
- Exact Part-31 test Git blob SHA-1 `49bbcfd25d29b2240d4b807bc3e83ef079f0ffc7` and SHA-256 `8e8af7034020c698fe04167f13abbcedb3221169d3dede3e7a92d13cb29f66ab` verified.
- Exact adapter unit tests executed again: 8/8 PASS, 0 FAIL, exit code 0.

## 3. Full Run #553 row-level adapter replay
The exact Part-31 row-level adapter was applied to the original artifact's eligible-universe and selected-prediction CSVs. It used Decimal threshold semantics, exact CUT_OFF+SYMBOL identity, censored-label UNKNOWN handling, and a single canonical eligible population for denominators.

| Target | Horizon | Eligible rows | Valid labels | Censored UNKNOWN | Eligible positives | Selected | TP | FP | FN | Precision | Recall | Base rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% | H+1 | 259,326 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 | 23.10% | 2.97% | 8.99% |
| +10% | H+3 | 259,326 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 | 42.17% | 12.39% | 3.94% |
| +20% | H+5 | 259,326 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 | 18.77% | 27.03% | 0.80% |

- Independently reimplemented the integer-count calculation separately from the adapter and reproduced all three targets' universe rows, valid/censored labels, positives, TP, FP and FN exactly.
- H+1's 152 missing forward labels remain censored UNKNOWN, not negatives.
- Exact threshold comparisons are `>= 5`, `>= 10`, `>= 20`; Decimal parsing avoids binary-float threshold promotion.
- Conservation holds for every target: TP+FP=3,000 and TP+FN=eligible positives.
- The corrected CSV and JSON are serialized from the same canonical metric rows; read-back parity passed.

## 4. Original producer defect — confirmed, not silently fixed
- This replay validates the research-only Part-31 adapter against the exact original Run #553 row-level files.
- It does NOT modify the original Run #553 JSON, `pipeline/walk_forward_backtest.py`, workflow, or production engines.
- Previously audited original JSON uses raw date-only denominator population 265,522 and raw-population positives 24,428 / 10,916 / 2,227, rather than the eligible-universe positives 23,307 / 10,209 / 2,083.
- Therefore original producer recall/base-rate denominator defect remains CONFIRMED_OPEN. The Part-40 corrected sidecar is an independently reconciled research result, not a retroactive repair of the original artifact or production pipeline.
- No Run #553 performance result here establishes prospective stock-capture success, net profitability, or V11.4 validation.

## 5. Part-40 artifacts and SHA-256
- Corrected CSV: `qa/results/part40_run553_eligible_universe_metrics_20261224.csv`; SHA-256 `560df1dde6c803d704e507b6c36caf1396357c0935c724177ad1673b3387abdc`; 486 bytes.
- Corrected JSON: `qa/results/part40_run553_eligible_universe_metrics_20261224.json`; SHA-256 `993ae482491bb80323ac5127db7aa4205b255c09075f48b3da661716204d4f61`; 904 bytes.
- QA result records exact artifact identity, source/test hashes, row-level parity and remaining project gates.

## 6. Project gates not changed by this replay
- G0 project-specific NSE permission: BLOCKED_NOT_ESTABLISHED.
- Original NSE/MSD/55276 and NSE/MSD/56654 technical annexures: NOT_RETRIEVED; complete legacy MII schema/tag dictionary remains UNKNOWN / NOT_BUILT.
- PIT accepted rows: 0; historical per-session ISIN continuity accepted: 0.
- Canonical Feb–Nov raw sessions: 198/200; exact missing dates 2026-02-01 and 2026-11-08. January 2026 Week-2 raw-session evidence remains 0/30.
- Exchange-wide session spine / fully matured H+1/H+3/H+5 evidence: BLOCKED / NOT_RUN.
- Fixed rolling backtest: BLOCKED_NOT_RUN.
- V11.4 behavioural selector, cost-aware V11.3 replay, and GCR retain their separate evidence gates. Core 2%–20% prospective stock-capture objective: NOT_VALIDATED.

## 7. Safety / invariants
- No NSE contact/application, new NSE download, endpoint probe, member-extranet access, raw MII processing, simulation/backtest, workflow dispatch, production modification, merge, or spend. ₹0.
- Artifact was the previously retained GitHub workflow artifact, not a new market-data acquisition.
- No synthetic market observations, guessed mappings, fabricated timestamps, forward-fill, date substitution, look-ahead or proxy promotion.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged.
- UNKNOWN is neither PASS nor FAIL.

Final decision: Part-40 closes the previously open Run #553 row-level adapter execution task. The exact original artifact replay and independent integer reconciliation PASS. The original producer defect, G0, PIT/ISIN, raw-session, maturity and empirical stock-capture gates remain open; no unsupported 100% completion or trading-performance claim is made.
