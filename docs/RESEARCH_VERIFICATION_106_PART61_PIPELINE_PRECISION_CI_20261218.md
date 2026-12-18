# Research Verification 106 — Part-61: eligible metric pipeline precision and branch CI
Date: 18-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Branch: research/part59-shared-eligible-metrics

## Mandatory continuity preflight
- Re-read Master Continuity Ledger through Part-60, Part-60 report and QA, Part-59 helper and six-test suite. Library search was performed for continuity and Run #553 history.
- Reused the exact retained Run #553 evidence and Part-60 eligible-universe results. No Engine A-E, CORE-672, NSE collection, or 200-session rebuild was repeated.
- Branch remains research-only and 19 commits ahead of main, 0 behind at validation time. No merge or production promotion.

## High-impact defect found and repaired
- Part-59 pipeline read the processed NSE CSV with pandas default parsing before converting rows to the shared Decimal metric builder. This creates a parser-dependent precision risk: the serialized value 19.999999999999996 can be represented as 20.0 by some pandas parser/version combinations, changing the H+5 >=20% classification.
- Updated pipeline input read to use pandas `float_precision="round_trip"`, preserving the shortest round-trip float representation before Decimal(str(value)) threshold comparison.
- Corrected eligible JSON sidecar write to append a real newline escape rather than a literal backslash+n sequence.
- Production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A-E and IPO-PLX V2.0 were not changed.

## Focused regression coverage and CI
- Added three Part-61 tests: round-trip parser preserves 19.999999999999996 below 20; pipeline explicitly selects round-trip parsing; JSON sidecar source uses a real newline escape.
- Added branch-scoped GitHub Actions workflow: `.github/workflows/part61_eligible_metric_ci.yml`. It runs only on `research/part59-shared-eligible-metrics` and relevant metric source/test changes; installs free Python test dependencies; checks exact checked-out commit; compiles helper and pipeline; runs six Part-59 tests plus three Part-61 tests.
- Initial CI attempt Run ID 50229506789 failed because the first regression asserted that pandas default parsing must round the value to 20.0 and the newline assertion was over-escaped. This was a test portability defect, not a pipeline regression. Both assertions were corrected.
- Corrected CI Run ID 50229626782, run number 3, head commit 89975de794c9e07741dbf8c396ebe94a5ad85132: job `eligible-metric-regression` completed SUCCESS. Steps checkout, Python setup, dependency install, exact-commit verification, py_compile and focused unit tests all succeeded. Total tests: 9/9 PASS.
- A local isolated reproduction also confirmed the round-trip parser preserves 19.999999999999996 and keeps it below Decimal("20"). CI is the authoritative execution result for the committed branch tests.

## Exact branch changes
- Pipeline: commit 21f245e59b32a27324075aff1a045d03553a7187; blob b4b6698f15c035246fb1dd8478fe1b3db05104df.
- Part-61 test final: commit 89975de794c9e07741dbf8c396ebe94a5ad85132; blob 813007500abcbf092176fd5f8fd7adb83a51890c.
- Branch CI workflow: commit 0460ed79d3d53b26f4c15b8dafe8936872116a26; blob e778ee7e1420348f1509083f8a34b21031a51e48.
- Part-59 helper reused unchanged: blob ef56c0f1a7a4c59a99e5094bfc621f0367a702d8.
- Part-59 six-test suite reused unchanged: blob f7648270ed43bb19e4ad3e3e9fa197ee17cfa6e8.

## Acceptance and limits
- Pipeline Decimal-ingress protection: PASS (explicit round-trip parser and boundary regression).
- JSON sidecar newline source: PASS.
- Part-59 helper regression suite: PASS within CI.
- Part-61 pipeline integration regressions: PASS.
- Branch CI: PASS, Run ID 50229626782, 9/9 tests.
- Full walk-forward pipeline execution against the 200-session production dataset: NOT RUN in this bounded part. No full V11.4 validation is claimed.
- Part-60 original Run #553 legacy JSON recall/base-rate denominator defect remains historical evidence; corrected eligible-universe sidecars remain accepted for research replay. Part-61 fixes the pipeline ingestion path, not the legacy raw JSON artifact.
- No NSE collection, no market-data rebuild, no production/main change, no merge, no spend (₹0).

Decision: PART61_PIPELINE_FLOAT_ROUNDTRIP_INGRESS_FIXED__JSON_SIDECAR_NEWLINE_FIXED__BRANCH_CI_PASS_9_OF_9__NO_PRODUCTION_CHANGE__FULL_WALK_FORWARD_NOT_RUN
