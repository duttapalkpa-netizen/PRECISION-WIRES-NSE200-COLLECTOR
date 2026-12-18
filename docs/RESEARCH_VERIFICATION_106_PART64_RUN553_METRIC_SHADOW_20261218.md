# PRECISION-WIRES Research Verification 106 — Part-64
Date: 18-Dec-2026 (Asia/Kolkata)
Scope: Isolated research-branch integration of one eligible-universe metric table into the Run #553 walk-forward metric producer. No production execution.

## 1. Mandatory continuity preflight / reuse
- Re-read main Master Continuity Ledger; latest Part-63 append is present. Prior Part-63 decision: corrected metric sidecar PASS; original JSON recall/base-rate parity FAIL/OPEN; V11.4 NOT VALIDATED.
- Rechecked Library for Part-64 dependencies and relevant prior research. Reused Part-63/58/56/55 evidence and the same immutable Run #553 artifact. No Engine A–E, CORE-672, NSE collector, 200-session rebuild or prior PASS work was rerun.
- Exact Run #553 identity reused: workflow run 50098090645, attempt 1, head bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd, job 154462049784, artifact 17138800063; ZIP SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd.
- Run-head source identity remains the previously proven pipeline/walk_forward_backtest.py blob d085f7a2d35a88b4c4eaba65144a429a06961b09 and workflow blob 215374af536e9518c633f119c8eea481bfa1ec8a.

## 2. Confirmed root cause carried forward
- Original producer calculated TP from selected predictions but recall/base-rate winners and denominator from all_by_date, a raw date-only population (265,522 rows).
- The exported eligible universe contains 259,326 rows. The 6,196-row difference comes from eligibility constraints including feature availability and HISTORY_DEPTH_AT_T >= 20.
- Thus the original JSON recall/base-rate denominator does not describe the exported eligible universe. H+1 additionally has 152 missing future labels that must be censored UNKNOWN, not negatives.

## 3. Isolated research-only integration
- Created branch research/part64-run553-metric-shadow directly from exact Run #553 head bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd; no main-branch merge.
- Added pipeline/walk_forward_metric_contract.py: reads exported universe/prediction CSV rows; enforces unique CUT_OFF+SYMBOL keys, selected subset membership and selected/universe label equality; parses numeric outcome tokens with Decimal; computes valid/censored/positive/TP/FP/FN counts; enforces count identities; derives precision/recall/base rate/lift from one canonical target table.
- Patched pipeline/walk_forward_backtest.py on this research branch only. Its JSON metric keys now derive from universe_pred + pred through the shared helper; the raw all_by_date denominator loop is removed; the same canonical rows are also written to walk_forward_target_metrics.csv and embedded under target_metrics in JSON.
- Ranking/selection/features are untouched. Diff against exact Run #553 source changes only one import and the metric aggregation/output block. No Engine A–E / CORE-672 / selector / RANKING_SCORE / +1 PRESSURE_FADE edits.
- Added qa/test_part64_run553_metric_shadow.py and a dedicated .github/workflows/part64_run553_metric_shadow_ci.yml. The CI downloads original artifact #17138800063 and tests its real exported CSVs; it does not run the full walk-forward pipeline or collect new market data.

## 4. Real Run #553 artifact results
| Target | Universe | Valid | Censored UNKNOWN | Winners | Selected valid | TP | FP | FN | Precision | Recall | Base rate | Lift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 259,326 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 | 23.10% | 2.973356% | 8.992800% | 2.5687x |
| +10% H+3 | 259,326 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 | 42.166667% | 12.391028% | 3.936744% | 10.7111x |
| +20% H+5 | 259,326 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 | 18.766667% | 27.028325% | 0.803236% | 23.3638x |

- Selected labels are valid for all 3,000 rows at all three horizons in this artifact.
- H+1 valid + censored = 259,326; the 152 censored records remain UNKNOWN.
- TP+FP = selected-valid rows and TP+FN = eligible-universe positives for every target.
- Exact Decimal comparison retains the H+5 threshold boundary: values below 20 are not rounded up.
- These are retrospective metrics for this Run #553 historical sample, not prospective stock calls or guarantees.

## 5. Regression and CI outcome
- Dedicated workflow: Part-64 Run553 Metric Shadow CI.
- Final run #7: workflow run 50235522357; job 154935478696; conclusion SUCCESS.
- 7/7 tests PASS against the downloaded original Run #553 artifact: universe/selection population; H+1 censoring; H+3 counts; H+5 Decimal boundary; canonical JSON-key derivation; count identities; CSV/JSON round-trip parity.
- CI caught a test-serializer defect during development: the StringIO reader initially lacked rewind, then an escaped newline literal prevented CSV rows from being parsed. Both defects were corrected; final CI run #7 passes. Earlier failed test attempts remain failed historical attempts and are not counted as PASS.
- The first two bounded CI runs (before the explicit round-trip test was added) also passed; subsequent parity-test failures were fixed before run #7. No failed CI run was rerun as a production job.
- Each research-branch push also triggered the repository's unrelated persist_imf_emde_panel.yml workflow, which reported failure. It was not part of Part-64, not rerun, and no GCR/Engine A–E task was intentionally executed. This indicates a broad repository push-trigger/path-filter side effect to address separately before further branch pushes.

## 6. Evidence and hashes
- Original universe CSV SHA-256: 4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af.
- Original predictions CSV SHA-256: 5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227.
- Original metrics JSON SHA-256: 51149e9ba05313016394058cf81c6a3675ece739b3c52fcec600f7c570d5bc3a.
- Target metrics CSV SHA-256: af37e8113c543e2614e50f7d207c7331f55061f328170736391cc6c353483248.
- Target metrics JSON SHA-256: 329892ded9feae249e3a941b84a1672708df78a5b478410be3c955eb1b59e2a7.
- Full metrics shadow JSON SHA-256: 67c5e7029d228361a1fefca154b27742c151c1796a9a79caaf412adb526e58fd.
- Branch read-back blobs: metric contract 54065c4421bad6e58082bf4956d76fe069b884aa; test 5e896d9aa72189825ca6cdbe00ed320d5a8147ee; patched producer 722e4a231b1cc391078556408e193e57dacce025; workflow 3f4ceb1d8ca8d8273f24eebe188d771ac4b93b80.
- Key commits: module initial 55cb904c0bbcab555ece29c0e23de5de35936fc4; test initial f6770638ea8f19927e4fa7ae00cf5d5ac76523a2; workflow 68b9c2eae3689c92ba33e6d82acdc07e0d01efaa; producer integration 2a0761b17e05de05c569b424aaa871d1c45cdcb7; final CSV parity fix 3e0000271660320b5ec546a3539e08197718b005.
- Final CI run #7: https://github.com/duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR/actions/runs/50235522357
- Branch is intentionally not merged into main. Full producer execution against new 200-session data was not performed; no claim of end-to-end V11.4 validation is made.

## 7. Acceptance and next bounded action
- Exact Run #553 source/artifact reused: PASS.
- Root-cause correction isolated on research branch: PASS.
- Real artifact metric contract and count identities: PASS.
- Decimal threshold and 152 H+1 UNKNOWN: PASS.
- CSV/JSON canonical-table round-trip: PASS.
- Dedicated CI: PASS (7/7).
- Full walk-forward producer execution: NOT RUN (intentionally avoided to prevent collector/Engine A–E rebuild).
- Original Run #553 JSON remains historical and unchanged; its old recall/base-rate mismatch remains a recorded historical defect. The research-branch producer contains the corrected metric logic, but it has not been merged or run as a full pipeline.
- V11.4: NOT VALIDATED; prospective NSE mover selection: NOT ESTABLISHED by this metric-reconciliation task.
- Spend ₹0; no paid APIs, no external contact, no new market rows/timestamps, no production change.
- Next bounded action: audit and narrow the unrelated broad push trigger before any further branch pushes; then independently review this branch diff and CI evidence. Only after explicit approval should a separate controlled integration decision be made. Do not merge automatically or run the full collector.

Decision: PART64_RUN553_ELIGIBLE_UNIVERSE_METRIC_PRODUCER_SHADOW_INTEGRATED__REAL_ARTIFACT_7_OF_7_CI_PASS__CSV_JSON_CANONICAL_PARITY_PASS__152_H1_UNKNOWN_PRESERVED__NO_MAIN_MERGE__NO_FULL_PIPELINE_OR_ENGINE_A_E_RERUN__V11_4_NOT_VALIDATED
