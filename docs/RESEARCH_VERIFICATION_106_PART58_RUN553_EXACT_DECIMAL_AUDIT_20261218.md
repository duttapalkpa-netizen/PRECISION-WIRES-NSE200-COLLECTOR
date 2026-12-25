# Research Verification 106 — Part-58
Date: 18-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## Continuity preflight
- Re-read Master Continuity Ledger through Part-57; pre-Part-58 ledger blob SHA-1: 4161b7809a81d4cc372dd911850141a4d6f138a5.
- Re-read Part-57 report, QA, manifest, research-only metric contract and tests. Reused prior PASS work.
- Recovered Run #553 / ID 50098090645 / attempt 1 / head bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd / artifact 17138800063.
- Downloaded original ZIP and independently verified 63,733,200 bytes; SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd, matching GitHub digest.
- No NSE collection, 200-session rebuild, CORE-672/Engines A–E rerun, workflow dispatch or production change.

## Exact raw artifact checks
- Universe CSV: 259,326 rows; 2,931 unique symbols; 100 cutoffs; zero duplicate CUT_OFF+SYMBOL keys.
- Prediction CSV: 3,000 rows; zero duplicate keys; selected-to-universe join 3,000/3,000; all selected H+1/H+3/H+5 labels match exactly.
- Universe CSV SHA-256: 4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af
- Predictions CSV SHA-256: 5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227
- Metrics JSON SHA-256: 51149e9ba05313016394058cf81c6a3675ece739b3c52fcec600f7c570d5bc3a

## Critical audit correction: exact decimal parsing
- Part-56/Part-54 H+5 counts (TP 568; universe positives 2,187) were produced by a default pandas CSV float parser that rounded lexical values 19.999999999999996 up to 20.0.
- Exact decimal-token parsing and pandas round-trip parsing preserve the serialized value below 20. This changes H+5 selected hits from 568 to 563 (five boundary rows) and universe positives from 2,187 to 2,083 (104 boundary rows).
- Part-56 H+5 TP/FP/FN 568/2,432/1,619 and precision 18.9333% are superseded. Correct exact-export H+5 counts: TP/FP/FN 563/2,437/1,520; precision 18.7667%; eligible-universe recall 27.0283%; base rate 0.803236%.
- Original JSON H+5 precision 18.7667% agrees with exact CSV values; its recall/base-rate denominator remains raw date-only population, not exported eligible universe.
- This is an audit-parser precision defect, not a reason to round market labels or alter raw CSV bytes.

## Recomputed target metrics from exact CSV decimal tokens
| Target | Valid labels | Censored UNKNOWN | Universe positives | TP | FP | FN | Precision | Recall | Base rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 259,174 | 152 | 23,307 | 693 | 2,307 | 22,614 | 23.10% | 2.9734% | 8.9928% |
| +10% H+3 | 259,326 | 0 | 10,209 | 1,265 | 1,735 | 8,944 | 42.1667% | 12.3910% | 3.9367% |
| +20% H+5 | 259,326 | 0 | 2,083 | 563 | 2,437 | 1,520 | 18.7667% | 27.0283% | 0.803236% |

- The 152 H+1 rows remain right-censored UNKNOWN; valid-label denominator is 259,174. They are not failures or negatives.
- Original JSON precision matches all three prediction cohorts. JSON recall/base rate do not match the eligible universe for any target.
- Original JSON uses 265,522 raw date-only rows as denominator (6,196 more than the exported eligible universe). Its implied raw-population positives are 24,428 / 10,916 / 2,227 for +5 H+1 / +10 H+3 / +20 H+5. These counts are not interchangeable with eligible-universe positives.
- JSON/CSV parity remains FAIL/OPEN for recall and base-rate denominator parity.

## Research-only validator and regression
- Added research/part58_run553_artifact_validator.py with exact Decimal parsing, duplicate-key rejection, selected-key/label join checks, censor accounting, per-target metrics and JSON parity output.
- Added qa/test_part58_run553_artifact_validator.py. Four isolated tests PASS: exact decimal threshold boundary; duplicate key rejection; missing selected key rejection; selected-label mismatch rejection.
- Ran validator against the actual recovered Run #553 CSV/JSON. Structural QA PASS; selected join/label parity PASS; H+1 censor preservation PASS; original JSON recall/base-rate parity FAIL/OPEN.
- Outputs: qa/results/part58_run553_exact_decimal_reconciliation_20261218.json and research/part58_run553_exact_decimal_metrics_20261218.csv.

## Acceptance
- Artifact ZIP integrity: PASS.
- CSV structure / unique keys: PASS.
- Selected key join and label parity: PASS (3,000/3,000).
- Exact decimal threshold parsing: PASS.
- H+1 censoring: 152 UNKNOWN preserved.
- Part-56 H+5 numeric values: CORRECTED / SUPERSEDED by exact-token counts above.
- Original Run #553 JSON recall/base-rate parity: FAIL/OPEN.
- V11.4: NOT VALIDATED. No production integration or fresh backtest run.
- Spend ₹0; no paid API, external contact, synthetic rows, fabricated timestamps, workflow dispatch or production changes.

Protected invariants unchanged: Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0. UNKNOWN is neither PASS nor FAIL.

## Next bounded action
Correct the metric producer in a separate non-production branch so original JSON and exported CSVs use one immutable eligible-universe metric table with exact source numeric semantics; test threshold-boundary values and denominator parity. Only after independent review may a fresh bounded validation run be considered. Do not patch production or re-run data collection.

Decision: PART58_RUN553_RAW_ARTIFACT_VERIFIED__CSV_KEYS_AND_SELECTED_JOIN_PASS__EXACT_DECIMAL_PARSER_CORRECTS_PART56_H5_COUNTS__152_H1_CENSORED_UNKNOWN_PRESERVED__JSON_RECALL_BASE_RATE_PARITY_FAIL_OPEN__V11_4_NOT_VALIDATED__NO_PRODUCTION_CHANGE
