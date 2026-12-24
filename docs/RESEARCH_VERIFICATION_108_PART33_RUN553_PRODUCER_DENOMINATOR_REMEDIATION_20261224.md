# PRECISION-WIRES V11.3 — Part-33 Run #553 Producer Denominator Remediation

Date: 24-Dec-2026 (Asia/Kolkata)
Branch: research/part33-producer-denominator-fix
Status: RESEARCH-BRANCH REMEDIATION PASS — 8/8 focused tests, full Run #553 eligible-population replay 3/3, and CSV/JSON metric-row parity PASS. No merge, workflow dispatch, or production integration.

## Preflight and evidence reused
- Re-read the current Master Continuity Ledger, Part-30 producer static audit, Part-31 adapter QA, and Part-32 isolated tests/full Run #553 replay. Accepted Part-32 tests and input/output integrity work were reused, not repeated.
- Reused immutable Run #553 / workflow run ID 50098090645 / artifact ID 17138800063, artifact name precision-wires-adaptive-553.
- ZIP size: 63,733,200 bytes. SHA-256 independently rechecked from the downloaded archive: b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd.
- Reused eligible universe CSV: 259,326 rows; SHA-256 4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af.
- Reused selected predictions CSV: 3,000 rows; SHA-256 5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227.

## Root cause and remediation
- Original producer used selected prediction rows for TP/precision but the raw date-only all_by_date population for universe positives, Recall and Base Rate.
- Raw date-only population: 265,522 rows. Canonical eligible scored population: 259,326 rows. Excluded rows: 6,196.
- Patched only the research branch copy of pipeline/walk_forward_backtest.py:
  1. Added finite Decimal parsing for outcome labels; blank/NaN outcomes remain censored UNKNOWN.
  2. Added fail-closed uniqueness checks for CUT_OFF+SYMBOL keys in both eligible and selected rows.
  3. Added fail-closed selected-subset and exact selected/universe label-parity checks.
  4. Calculate target positives, TP, FP, FN, precision, recall, base rate and lift from the same eligible population and its selected subset.
  5. Serialize the same target metric rows to walk_forward_target_metrics.csv and the walk_forward_metrics.json target_metrics/precision/recall/base_rate/lift fields.
  6. Use Decimal(str(value)) comparisons so a value stored as 19.999999999999996 is not rounded up to 20.
- No feature, label-generation, ranking, selector, cutoff, target threshold, or Engine A–E logic changed. The previous raw date-only denominator is no longer used for these target metrics.

## Isolated regression execution
- Exact Part-33 focused test cases executed in an isolated temporary Python environment: 8 tests, 8 PASS, 0 FAIL.
- Coverage: shared eligible denominator, exact Decimal threshold, duplicate eligible key rejection, duplicate selected key rejection, selected-outside-eligible rejection, selected label mismatch rejection, selected UNKNOWN rejection, and empty-selected safe handling.
- An initial test exposed that blank-string labels needed explicit UNKNOWN handling; this was corrected in the research branch before the final 8/8 run.
- The helper was optimized from row-wise DataFrame iteration to key/column iteration; the full artifact replay completed in approximately 2.1 seconds in the local isolated environment.

## Full immutable Run #553 metric replay
Exact Decimal parsing was run on the archived eligible and selected CSV rows, without rerunning the market-data pipeline.

| Target | Eligible rows | Valid | UNKNOWN | Positives | Selected | TP | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| T5_H1 (+5%, H+1) | 259,326 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 |
| T10_H3 (+10%, H+3) | 259,326 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 |
| T20_H5 (+20%, H+5) | 259,326 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 |

- Integer conservation and accepted Part-58/Part-64 exact-decimal vectors: 3/3 PASS.
- Full CSV/JSON parity over all 3 target rows and all metric fields: PASS (numeric ratio tolerance 1e-15; integer counts exact).
- Corrected eligible-population precision: 23.10%, 42.1667%, 18.7667%.
- Corrected eligible-population recall: 2.9734%, 12.3910%, 27.0283%.
- Corrected eligible-population base rate: 8.9928%, 3.9367%, 0.8032%.
- Corrected lift: 2.5687x, 10.7111x, 23.3638x.
- Replayed CSV SHA-256: 2a80af9d6006dc242551faf7c94f51fb1e73dad5b3b8b85a8936e38a6b1abdb1.
- Replayed JSON SHA-256: fe2d2dec98aeb7206f7f9012c6c2a3c3a8d1d4a3fb7d90d6be450382d7493621.

## Boundaries and unresolved gates
- Research-branch producer metric code remediation: PASS.
- Immutable historical Run #553 artifact: unchanged; its original JSON remains a historical output from the defective producer and is not overwritten.
- Full end-to-end pipeline workflow re-execution on corrected source: NOT_RUN. The completed replay executes the corrected producer metric function against the full immutable eligible/selected populations, not the entire feature/ranking/backtest pipeline.
- Research branch is not merged. No PR merge, workflow dispatch, production integration, selector/ranking/threshold change, Engine A–E/CORE-672 rebuild, NSE acquisition, external contact, or spend.
- G0 project-specific NSE permission remains BLOCKED_NOT_ESTABLISHED; PIT membership and historical ISIN continuity BLOCKED; valid 200-session spine and matured-label gates BLOCKED; Fixed Rolling Backtest BLOCKED/NOT_RUN; prospective stock-capture objective NOT_VALIDATED.
- The replayed historical target-touch metrics do not establish executable profitability or V11.4 validation.

## Source identities
- Original producer source blob: d085f7a2d35a88b4c4eaba65144a429a06961b09.
- Remediated research-branch source blob: 25beb51dfde0e9427fcec5dc5cb3334f90596d0c.
- Part-33 focused test file blob: e06052bee9222fbacc7a7eb7e682e7ccc778e5d7.
- Source change commits: 5961f7fae56cb55c661d7778272f0b48ad6886dd; a6a1cd4c55df6b1ce7b0be5dcf7655b6be187a2b; final optimized source ba632ddce5d7daa59dc0136cfc6d825903b7c091.
- Test commit: b4dccd3110f93dd023ef9ca5a8def68279807e4b.

Decision: PART33_RESEARCH_BRANCH_PRODUCER_DENOMINATOR_REMEDIATION_PASS__8_OF_8_TESTS_PASS__RUN553_ELIGIBLE_REPLAY_3_OF_3__CSV_JSON_PARITY_PASS__NO_MERGE_OR_PRODUCTION_CHANGE__FULL_PIPELINE_RERUN_NOT_RUN.
