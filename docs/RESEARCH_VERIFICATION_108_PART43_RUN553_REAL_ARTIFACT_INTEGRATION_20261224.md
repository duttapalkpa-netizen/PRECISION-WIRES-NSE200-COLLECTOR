# Research Verification 108 — Part-43: Exact Run #553 Artifact Integration
Date: 24-Dec-2026 (Asia/Kolkata) | Priority: 100/100 Impact
Base: research/part42-downstream-compatibility-audit-20261224
Branch: research/part43-run553-real-artifact-integration-20261224

## Decision
PART43_EXACT_RUN553_ARTIFACT_INTEGRATION_PASS__CHECKED_IN_PART31_AND_PART41_HELPERS_EXECUTED__17_OF_17_TESTS_PASS__PRODUCTION_NOT_MODIFIED

## Artifact identity and execution
- Downloaded retained GitHub Actions artifact ID 17138800063, Run ID 50098090645; ZIP size 63,733,200 bytes.
- Recomputed ZIP SHA-256: b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd; exact match to retained Part-40/41 manifest. ZIP integrity PASS.
- Extracted only the original Universe CSV, Predictions CSV and Metrics JSON. Universe rows 259,326; selected rows 3,000; 30 selected rows per each of 100 cutoff dates.
- Executed exact checked-in Part-31 adapter (Git blob SHA-1 7d11f4a833cc6507aa0591706c63e16b26470c91) and Part-41 helper (Git blob SHA-1 88fc1a18fce620f0c9619b6f8bf5be8539c5405d).

## Exact-artifact integration
- Part-41 helper accepted the real Run #553 rows and emitted corrected metrics plus CSV/JSON sidecars from the same canonical row set.
- Duplicate identity, selected subset, selected/universe label equality, Decimal thresholds, UNKNOWN censoring and integer conservation checks PASS.
- Original Precision matches eligible-population results for all 3 targets. Original Recall and Base Rate fail eligible-population parity for all 3 targets; the raw date-only denominator defect is reproduced.
- Corrected Precision, Recall and Base Rate match canonical eligible-population results for all 3 targets.
- All 19 existing top-level JSON keys preserved; unrelated metadata/state fields preserved; target-key maps retained; eligible_universe_metric_audit is additive.
- CSV/JSON sidecars contain the same 3 rows; no NaN/Infinity.

## Exact reconciled metrics
| Target | Universe | Valid | Censored UNKNOWN | Positives | Selected | TP | FP | FN | Precision | Recall | Base rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 259,326 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 | 23.10% | 2.9734% | 8.9928% |
| +10% H+3 | 259,326 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 | 42.1667% | 12.3910% | 3.9367% |
| +20% H+5 | 259,326 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 | 18.7667% | 27.0283% | 0.8032% |
All targets satisfy TP+FP=selected and TP+FN=eligible positives. H+1's 152 censored labels remain UNKNOWN, never negative.

## Downstream compatibility
- Parts 57/58/63 target-map lookup contract: direct corrected JSON lookup parity PASS for Precision/Recall/Base Rate across all 3 targets.
- Part-69 row-level contract: original row identity preserved; 100 cutoff dates × 30 selected rows; 15-target (2/5/10/15/20%) × (H1/H3/H5) grid independently evaluated from unchanged Universe/Predictions rows.
- V11.3 cost-aware replay prediction CSV SHA-256 verified and CUT_OFF/SYMBOL identity columns present. Actual OHLC replay NOT_RUN: this artifact lacks the complete verified OHLC bar dataset.
- External alert/report clients remain UNKNOWN; complete external consumer inventory not claimed.
- Exact-artifact harness is not production workflow execution, GitHub Actions CI, or deployment.

## Tests and hashes
- Part-31/41/42 isolated fixture tests: 17/17 PASS, 0 FAIL, 0 errors, exit 0; exact checked-in Part-31 and Part-41 helpers loaded. Fixtures are synthetic contract fixtures only; real outcomes above come solely from immutable Run #553.
- ZIP SHA-256: b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd
- Universe CSV SHA-256: 4b7938401e0c0fc53276525f1dcc8e8e862f9dabc33f1131b05d21695d2fc0af
- Predictions CSV SHA-256: 5866d5ab9357e2b3deb845138b5d3d4fdc725846d681b31469cc8637834e6227
- Original metrics JSON SHA-256: 51149e9ba05313016394058cf81c6a3675ece739b3c52fcec600f7c570d5bc3a
- Corrected metrics JSON SHA-256: 0bc01bad382b3fada808c3e3dbe84eefb38e7d4c4313a17a26994c2927765190
- Eligible metrics CSV SHA-256: 560df1dde6c803d704e507b6c36caf1396357c0935c724177ad1673b3387abdc
- Eligible metrics JSON SHA-256: 993ae482491bb80323ac5127db7aa4205b255c09075f48b3da661716204d4f61

## Gates and limitations
- Exact-artifact metric integration PASS; corrected metric reader parity PASS; actual cost-aware trade replay NOT_RUN; GitHub Actions CI NOT_RUN; external alert client inventory UNKNOWN; production patch NOT applied.
- G0 NSE permission BLOCKED_NOT_ESTABLISHED; MII annexures NOT_RETRIEVED; PIT accepted rows 0; historical ISIN continuity 0; canonical raw sessions 198/200; Jan-2026 Week-2 raw evidence 0/30; matured H+1/H+3/H+5 and fixed rolling backtest BLOCKED/NOT_RUN; prospective 2%–20% stock-capture objective NOT_VALIDATED.
- No new NSE data, NSE contact, raw MII processing, production change, workflow dispatch, merge or spend. ₹0. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged.

## Part-44 next action
Run actual Part-57/58/63 reader scripts against corrected sidecars in isolation and inventory external alert/report clients. Keep V11.3 OHLC replay separate until the verified OHLC dataset is independently available. No production patch or workflow dispatch without separate explicit authorization.

Final: Part-43 closes exact-artifact integration for the narrow Part-41 metric boundary and inspected legacy JSON contract; it does not establish deployment, full external compatibility, NSE permission, PIT/ISIN coverage, matured outcomes or the core prospective stock-capture objective.
