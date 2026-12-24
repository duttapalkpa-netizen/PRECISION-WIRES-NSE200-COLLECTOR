# PRECISION-WIRES V11.3 — Part-32 Isolated Adapter Tests & Run #553 Row-Level Replay

Date: 24-Dec-2026 (Asia/Kolkata)
Status: PASS — isolated adapter tests 8/8 and full eligible-universe row-level replay reconciled to the Part-58 exact-decimal accepted counts. Research-only; no producer integration or production change.

## Continuity and source preflight
- Re-read `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md` on `research/part31-canonical-metrics`; pre-Part-32 ledger blob SHA-1: `23b3d8c62618f604679a0c6ee2a1bb69cb318dd9`.
- Reused Part-31 QA record `qa/results/part31_canonical_eligible_universe_metric_qa_20261224.json` (blob SHA-1 `376edf421208ca7c9511feebfe9cc0bc9d33ca86`), adapter commit `840aa34a5c70fdafaf189d69718cbb0716770eeb`, adapter blob SHA-1 `7d11f4a833cc6507aa0591706c63e16b26470c91`, and final test blob SHA-1 `49bbcfd25d29b2240d4b807bc3e83ef079f0ffc7`.
- Reused immutable Run #553 / workflow run ID `50098090645`, head `bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd`, artifact ID `17138800063` (`precision-wires-adaptive-553`). Artifact ZIP size 63,733,200 bytes; SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`, matching GitHub artifact digest.
- Run #553 workflow job `collect-and-test` completed SUCCESS; this historical workflow status is recorded as provenance only and is not used as evidence that Part-31 tests ran.

## Isolated execution
- Executed the exact branch adapter and eight test cases in a temporary isolated Python environment, with no repository checkout mutation, workflow dispatch, NSE access, external calls or spend.
- Final result: **8 tests, 8 PASS, 0 FAIL**.
- Coverage: canonical population/counts and CSV/JSON serialization; exact Decimal threshold handling; duplicate universe key; duplicate selected key; selected-outside-universe; selected/universe label mismatch; selected missing label; zero-selected/zero-positive safe handling.
- Harness note: the first local copy had an escaped-newline transcription mismatch in the temporary harness. It was corrected to match the fetched branch source (`lineterminator="\\n"` in Python source), and the unchanged branch tests were rerun successfully 8/8. No source/test file was modified.

## Run #553 row-level replay
- Reused `outputs/backtest/walk_forward_universe_probabilities.csv`: 259,326 eligible rows; SHA-256 `4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af`.
- Reused `outputs/backtest/walk_forward_predictions.csv`: 3,000 selected rows; SHA-256 `5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227`.
- Parsed source labels from CSV text into Decimal; no pandas default-float threshold coercion. Selected rows were checked as exact CUT_OFF+SYMBOL and label subsets of the eligible universe.
- Adapter produced three target rows. All integer counts exactly match the Part-58/Part-64 exact-decimal accepted eligible-primary values:

| Target | Universe | Valid | UNKNOWN | Positives | Selected | TP | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| T5_H1 (+5%, H+1) | 259,326 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 |
| T10_H3 (+10%, H+3) | 259,326 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 |
| T20_H5 (+20%, H+5) | 259,326 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 |

- Exact integer-count comparison to the Part-58 accepted vector: **3/3 targets MATCH**.
- Same metric-row objects serialized to CSV and JSON; both outputs contain 3 metric rows; adapter parity assertions PASS. CSV SHA-256 `560df1dde6c803d704e507b6c36caf1396357c0935c724177ad1673b3387abdc`; JSON SHA-256 `bb1e31e2ce38fb581df20206e004178aa5c0c5403bbd9e0408eb8dfb4d03d9c2`.
- Ratios reproduced from the eligible population: precision 23.10%, 42.1667%, 18.7667%; recall 2.9734%, 12.3910%, 27.0283%; base rate 8.9928%, 3.9367%, 0.8032%, respectively. Counts, not rounded percentages, are the primary reconciliation evidence.

## Boundaries and unresolved gates
- Part-32 adapter test and eligible-population replay: PASS.
- Original Run #553 producer denominator defect: **OPEN**. The original producer source still computes universe positives/base-rate/recall over the broader raw date-only population; Part-32 does not modify or silently certify that producer.
- Producer integration: NOT_DONE / NOT_AUTHORIZED. No merge, workflow dispatch, production integration, selector/ranking/threshold change, Engine A–E/CORE-672 rebuild, NSE acquisition, external contact or spend.
- G0 permission remains BLOCKED_NOT_ESTABLISHED; PIT membership and historical ISIN continuity BLOCKED; session-spine/maturity gates BLOCKED; Fixed Rolling Backtest BLOCKED/NOT_RUN; stock-capture objective NOT_VALIDATED.
- The historical Run #553 outcome counts are research evidence only and do not establish executable profitability or V11.4 validation.

Decision: `PART32_ISOLATED_TESTS_8_OF_8_PASS__RUN553_ELIGIBLE_ROW_REPLAY_3_OF_3_EXACT_COUNT_MATCH__CSV_JSON_PARITY_PASS__PRODUCER_DEFECT_OPEN__NO_INTEGRATION`.
