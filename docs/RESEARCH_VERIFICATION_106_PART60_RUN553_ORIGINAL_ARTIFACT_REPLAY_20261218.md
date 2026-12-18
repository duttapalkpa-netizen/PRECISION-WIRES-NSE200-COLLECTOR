# Research Verification 106 — Part-60: Run #553 original-artifact replay
Date: 18-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Branch: research/part59-shared-eligible-metrics

## Mandatory continuity preflight
- Re-read Master Continuity Ledger through Part-59 (blob 2c443aa28af978dc850b347a44e7983816b77788), Part-59 report, QA, manifest, shared metric builder and six regression tests.
- Re-read Part-58 validation output and exact-decimal counts. Library semantic search confirmed prior Run #553 artifact history; no duplicate historical collection or Engine work was repeated.
- Reused Run #553 / workflow ID 50098090645 / attempt 1 / head bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd / artifact ID 17138800063. Original ZIP downloaded again solely for bounded artifact replay; ZIP size 63,733,200 bytes and SHA-256 b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd, matching retained Part-58 digest.

## Raw input integrity and joins
- Original universe CSV: 106,295,295 bytes; SHA-256 4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af; 259,326 rows.
- Original predictions CSV: 1,649,668 bytes; SHA-256 5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227; 3,000 rows.
- Original metrics JSON: 5,285 bytes; SHA-256 51149e9ba05313016394058cf81c6a3675ece739b3c52fcec600f7c570d5bc3a.
- Universe composite keys unique 259,326/259,326; selected composite keys unique 3,000/3,000; selected-to-universe join 3,000/3,000. No missing or mismatched selected labels.

## Part-59 builder replay
- Executed the committed Part-59 shared eligible metric builder against the retained original Run #553 universe and predictions CSV rows (not synthetic test rows).
- Same canonical target metric rows serialized to CSV and JSON; read-back round-trip parity PASS.
- Part-58 exact Decimal counts reproduced exactly for all three targets:
  * T5_H1: universe 259,326; valid 259,174; censored UNKNOWN 152; positives 23,307; selected 3,000; TP/FP/FN 693/2,307/22,614; precision 23.1000%; recall 2.97335564%; base rate 8.99280020%; lift 2.56872x.
  * T10_H3: universe/valid 259,326; censored 0; positives 10,209; selected 3,000; TP/FP/FN 1,265/1,735/8,944; precision 42.16666667%; recall 12.39102752%; base rate 3.93674371%; lift 10.71105x.
  * T20_H5: universe/valid 259,326; censored 0; positives 2,083; selected 3,000; TP/FP/FN 563/2,437/1,520; precision 18.76666667%; recall 27.02832453%; base rate 0.80323608%; lift 23.36382x.
- All 152 H+1 censored labels remain UNKNOWN, not negatives.
- Original JSON precision matches all three recomputed values. Original JSON recall/base-rate differs for all three because it uses the raw date-only population of 265,522 rows, 6,196 more than the exported eligible universe. This legacy JSON defect is CONFIRMED, not hidden or overwritten. The corrected eligible-universe sidecar table is the accepted research result for this artifact replay.
- Part-59 six focused regression tests were rerun against the committed helper/test logic: 6/6 PASS.

## Corrected replay outputs
- research/part60_run553_eligible_metric_table_20261218.csv — 548 bytes; SHA-256 aa4053854b045df32bd7b8804d1531d8a823e3ea58fa23f5726547c059981d91.
- research/part60_run553_eligible_metric_table_20261218.json — 1,271 bytes; SHA-256 10533e2e1ce8da282d42cb7aed0591e5555acec396018de788b97f65eea448ab.
- qa/results/part60_run553_replay_summary_20261218.json — 1,814 bytes; SHA-256 0c2800b57c26bbb6fca442c01b307c1ce2d28d0ac2d4adf570961b217c8ef214.
- Raw Run #553 files were not modified. Legacy metrics JSON retained as historical evidence; corrected values are sidecars only.

## Acceptance
- Original artifact integrity: PASS.
- Exact Part-58 integer counts: PASS.
- Key uniqueness and selected join: PASS 3,000/3,000.
- Same-table JSON/CSV parity: PASS.
- Part-59 regression suite: 6/6 PASS.
- Legacy Run #553 JSON precision parity: PASS.
- Legacy Run #553 JSON recall/base-rate parity: FAIL (root cause confirmed: 6,196 raw date-only rows outside exported eligible universe).
- Corrected eligible-universe sidecar metrics: ACCEPTED FOR RESEARCH REPLAY.
- V11.4 full validation: NOT CLAIMED; no full pipeline execution, no workflow dispatch, no NSE collection or 200-session rebuild.
- Production/main branch unchanged; no merge; ₹0 spend.

## Next bounded action
The Run #553 denominator defect is now isolated and the corrected eligible-universe metrics are reproducibly archived. Next, review whether the Part-59 research-branch producer should be accepted for a controlled CI/branch-only validation. Do not merge or change production without separate review and explicit user approval. No need to rebuild NSE history.

Decision: PART60_ORIGINAL_RUN553_ARTIFACT_REPLAYED__PART58_EXACT_COUNTS_REPRODUCED__CANONICAL_JSON_CSV_PARITY_PASS__LEGACY_JSON_RECALL_BASE_RATE_DENOMINATOR_DEFECT_CONFIRMED__CORRECTED_SIDECARS_ACCEPTED_FOR_RESEARCH__NO_PRODUCTION_CHANGE
