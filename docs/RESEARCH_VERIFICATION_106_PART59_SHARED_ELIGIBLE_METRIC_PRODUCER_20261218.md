# Research Verification 106 — Part-59
Date: 18-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Branch: research/part59-shared-eligible-metrics

## Mandatory continuity preflight
- Re-read the GitHub Master Continuity & Acceptance Ledger through Part-58 (blob SHA-1 041eb0e5ea48e50333edd69de059bc518325f407).
- Re-read Part-58 Run #553 exact-decimal report, exact-decimal metric CSV, research-only validator and tests; Part-57 metric contract and tests.
- Reused Run #553 / workflow run ID 50098090645 / attempt 1 / head bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd / artifact ID 17138800063. Exact executed source blob: pipeline/walk_forward_backtest.py d085f7a2d35a88b4c4eaba65144a429a06961b09.
- Library semantic search was performed for the Part-58/Run-553 continuity material; the authoritative latest records were present in GitHub ledger and Part-58 report, so no unrelated older Library research was substituted.
- No completed Engine A-E, CORE-672, NSE history, 200-session backfill, or Part-58 artifact-integrity work was repeated.

## High-impact defect carried forward
- Run #553 producer calculated precision from the selected predictions, but recall/base-rate positives and denominator from raw date-only all_by_date.
- Exported eligible universe is 259,326 rows; raw date-only population is 265,522 rows; difference 6,196 rows. The eligible universe includes feature availability and HISTORY_DEPTH_AT_T >= 20.
- Part-58 exact Decimal correction remains authoritative: T5_H1 valid 259,174 / censored UNKNOWN 152 / positives 23,307 / TP-FP-FN 693-2,307-22,614; T10_H3 valid 259,326 / positives 10,209 / TP-FP-FN 1,265-1,735-8,944; T20_H5 valid 259,326 / positives 2,083 / TP-FP-FN 563-2,437-1,520.
- Part-58 original JSON recall/base-rate parity remains FAIL/OPEN. This Part-59 code change does not retroactively change or validate the original Run #553 artifact.

## Part-59 implementation (research branch only)
- Created branch research/part59-shared-eligible-metrics from main; branch remains unmerged and separate from production.
- Added research/part59_eligible_metric_table.py. It derives all three target rows from the exact exported-eligible universe and selected predictions; uses Decimal(str(value)) to preserve round-trip float text such as 19.999999999999996; treats missing universe labels as censored UNKNOWN; rejects duplicate keys, selected keys outside the eligible universe, selected-label mismatch, selected censored labels, and TP greater than eligible positives.
- The canonical table enforces valid+censored=universe, TP+FP=selected, TP+FN=eligible positives. It serializes the same immutable row list to CSV and JSON with round-trip parity checks.
- Patched pipeline/walk_forward_backtest.py on this branch only: removes raw all_by_date as denominator source; creates the metric table from universe_pred and pred; writes walk_forward_eligible_metric_table.csv and walk_forward_eligible_metric_table.json; derives legacy precision/recall/base_rate/lift maps from those same rows.
- Added repository-root path setup so the research helper imports when the pipeline script is invoked directly.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56x12), Engines A-E, IPO-PLX V2.0, and main branch were not changed.

## Regression evidence
- Six focused isolated tests pass in local execution: exact 20% decimal boundary, same-table JSON/CSV parity, selected-key membership, selected-label equality, duplicate universe key rejection, and selected-censored fail-closed behavior.
- The test execution used a local mirror of the read-back helper/test logic; it was not a GitHub Actions/CI run. GitHub branch read-back verified the committed source and test blobs.
- No full 200-session pipeline execution was performed; no workflow dispatch, NSE collection, market-data rebuild, or artifact regeneration was triggered. This avoids repeating expensive completed work and keeps the test bounded.

## GitHub evidence
- Helper commit: dc38c7bc14b9bccd844f20d55489e5b5f87d3893; final read-back blob: ef56c0f1a7a4c59a99e5094bfc621f0367a702d8.
- Test commit: 43cc59c9d521f5f60c219a8216c0e910bfccc26f; final read-back blob: f7648270ed43bb19e4ad3e3e9fa197ee17cfa6e8.
- Pipeline integration commit: ce95566d3304bc3de05d5c589264a41570ae9c71; final read-back blob: 0fef2be0980b62b3de33c140d4dc6c4053b03c2b.
- Earlier pipeline integration commit before JSON sidecar: 317b5ee318886be46d3ed629e1843d85f120d41b (superseded by ce95566d3304bc3de05d5c589264a41570ae9c71).

## Acceptance and remaining gate
- Branch creation and GitHub read-back: PASS.
- Shared eligible-universe metric producer and same-table serialization code: ADDED on research branch.
- Six focused isolated tests: PASS (local mirror; not CI).
- Production/main branch change: NONE.
- Original Run #553 JSON/CSV recall/base-rate parity: still FAIL/OPEN pending replay/verification against the original artifact or a controlled full run on this research branch.
- V11.4: NOT VALIDATED. No claim of predictive edge or trade outcome guarantee.
- Spend ₹0; no paid API, external contact, fabricated timestamp, synthetic market row, workflow dispatch, or production integration.

## Next bounded action
Run the Part-59 helper against the retained original Run #553 CSV/JSON artifact without re-downloading NSE history, or execute a strictly bounded validation-only replay on the research branch if artifact inputs are available. Require the three exact Part-58 eligible-universe count rows and JSON/CSV denominator parity before accepting this defect as closed. Do not merge or promote without separate review and explicit approval.

Decision: PART59_RESEARCH_BRANCH_SHARED_ELIGIBLE_METRIC_PRODUCER_ADDED__6_FOCUSED_TESTS_PASS_LOCAL_MIRROR__GITHUB_READBACK_PASS__ORIGINAL_RUN553_JSON_CSV_PARITY_STILL_FAIL_OPEN__NO_PRODUCTION_CHANGE
