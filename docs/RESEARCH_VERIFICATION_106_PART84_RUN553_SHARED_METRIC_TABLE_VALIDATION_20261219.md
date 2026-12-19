# PRECISION-WIRES Research Verification 106 — Part-84
Date: 19-Dec-2026 (Asia/Kolkata)
Scope: Read-only real-artifact integration validation of the existing Part-63 shared metric table and paired CSV/JSON serializer. Isolated audit branch only.

## 1. Mandatory continuity preflight and reuse
- Re-read the Master Continuity Ledger through Part-83, Part-83 report/QA/manifest, Part-82 H+5 parser reconciliation, and Part-63 sidecar implementation and tests.
- Reused Part-63's existing research-only `build_rows()` and `serialize_pair()` unchanged. No second metric implementation, duplicate sidecar, synthetic market rows, Engine A–E/CORE-672 rerun, canonical dataset rebuild or NSE collection.
- Created isolated branch: `audit/part84-run553-metric-table-validation`, based on `main`. No merge or production patch.

## 2. Original Run #553 artifact integrity and input identity
- Downloaded the existing artifact #17138800063 for run #50098090645; ZIP SHA-256 independently recomputed as `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`, matching Part-56/Part-63/Part-82 records.
- ZIP integrity check: PASS; all expected members present.
- Reused original immutable inputs:
  - eligible universe CSV SHA-256: `4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af`
  - selected predictions CSV SHA-256: `5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227`
  - original metrics JSON SHA-256: `51149e9ba05313016394058cf81c6a3675ece739b3c52fcec600f7c570d5bc3a`
- Exact artifact population: 259,326 eligible rows, 2,931 unique symbols, 100 cutoffs, 3,000 selected rows.

## 3. Shared-table integration validation
- Ran the Part-63 shared metric table against the original archived CSVs, not mock or fabricated market rows.
- Selected-to-universe composite-key uniqueness and label equality assertions passed.
- CSV and JSON were generated from the same in-memory three-row metric table. CSV numeric tokens and JSON numeric tokens were parsed as Decimal and compared exactly; all 3 rows and all fields matched.
- Target-specific integer conservation passed:
  - +5% H+1: TP 693 + FP 2,307 = selected 3,000; TP 693 + FN 22,614 = eligible positives 23,307.
  - +10% H+3: TP 1,265 + FP 1,735 = selected 3,000; TP 1,265 + FN 8,944 = eligible positives 10,209.
  - +20% H+5: TP 563 + FP 2,437 = selected 3,000; TP 563 + FN 1,520 = eligible positives 2,083.
- H+1 censor mask: 259,174 valid + 152 UNKNOWN censored = 259,326 universe rows. H+3/H+5 censored count = 0.
- Corrected serializer outputs reproduce Part-63 hashes exactly: CSV `560df1dde6c803d704e507b6c36caf1396357c0935c724177ad1673b3387abdc`; JSON `993ae482491bb80323ac5127db7aa4205b255c09075f48b3da661716204d4f61`.

## 4. Original JSON comparison — defect remains open
- Original JSON precision agrees with the eligible-universe table for all three targets.
- Original JSON recall disagrees for all three targets.
- Original JSON base_rate disagrees for all three targets.
- This is expected from the confirmed Part-56/Part-83 source-level population mismatch: original producer calculates universe positives from raw date-only `all_by_date`, not the eligibility-filtered exported universe.
- Part-84 validates the existing corrected research-only table/serializer on the real artifact; it does not patch the original producer or retroactively mark original JSON recall/base_rate as PASS.

## 5. Test and persistence status
- Part-84 real-artifact integration test: 1/1 PASS locally (4.329 seconds).
- New validator is read-only and references Part-63's existing metric implementation; no production source changed.
- Audit branch code and test are persisted. No GitHub Actions workflow was dispatched; CI status is NOT RUN.
- No production changes, no merge, no workflow dispatch, no V11.4 V2 implementation, no V11.3 G0 replay.

## 6. Acceptance matrix
- Continuity preflight and prior PASS reuse: PASS.
- Original Run #553 ZIP and three input SHA-256 identities: PASS.
- Shared Part-63 metric table on original artifact: PASS.
- Decimal-exact CSV/JSON serialization parity: PASS.
- TP+FP and TP+FN integer conservation: PASS.
- H+1 152-row UNKNOWN censor mask: PASS.
- Original JSON precision parity: PASS (all three).
- Original JSON recall/base_rate parity: FAIL/OPEN (all three).
- Local real-artifact integration test: 1/1 PASS; GitHub CI: NOT RUN.
- Production promotion: NOT AUTHORIZED.

## 7. Next bounded high-impact action
Priority 100/100: review whether the research-only metric-table validator can be extended into a producer-side shadow test at the exact Run #553 source head without touching production. If that requires a separate branch change to producer code, first inspect exact workflow/head and add only a shadow comparison. Do not dispatch workflows. Any production producer fix or V11.4 Forward-Label V2 implementation requires explicit authorization.

Decision: PART84_REAL_RUN553_ARTIFACT_SHARED_METRIC_TABLE_AND_DECIMAL_CSV_JSON_PARITY_PASS__INTEGER_DENOMINATOR_CONSERVATION_PASS__ORIGINAL_JSON_RECALL_BASE_RATE_MISMATCH_REMAINS_FAIL_OPEN__NO_PRODUCTION_CHANGE

₹0 spend; official/free sources only. No synthetic rows, fabricated timestamps, guessed mappings, forward-fill, proxy substitution or external contact. Engine A–E, CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and Production Top-30 unchanged. UNKNOWN is neither PASS nor FAIL.
