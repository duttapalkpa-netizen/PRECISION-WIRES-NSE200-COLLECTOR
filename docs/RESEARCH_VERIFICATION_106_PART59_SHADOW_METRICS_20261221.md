# PRECISION-WIRES V11.3 — Part-59 Shadow Metrics Pipeline
Date: 21-Dec-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

Status: RESEARCH_ONLY_SHADOW_METRICS_IMPLEMENTED__5_OF_5_TESTS_PASS__PRODUCTION_UNCHANGED
Decision: PART59_RAW_AND_ELIGIBLE_SHADOW_METRICS_SEPARATED__ELIGIBLE_PRIMARY_DENOMINATOR_ENFORCED__5_OF_5_REGRESSION_TESTS_PASS__NO_PRODUCTION_CHANGE

## Continuity preflight
- Re-read the 1.1 MB Master Continuity Ledger (Part-58 latest entry and full-artifact addendum), Part-58 root-cause report, QA, SHA-256 manifest, helper and six tests.
- Reused the Part-58 contract and exact Run #553 evidence; did not recreate Engine A–E, CORE-672, the 200-session dataset, or any previously accepted artifact.
- Part-58 established 265,522 raw date-only rows vs 259,326 eligible scanner rows; 6,196 raw rows outside eligibility; original JSON precision matched selected predictions while recall/base rate used a broader raw population.

## Part-59 deliverable
Added research/part59_shadow_metrics.py. It emits two explicitly separate metric tracks:
1. eligible_primary: scanner-eligible universe is the only primary population for scanner recall/base rate;
2. raw_diagnostic: date-only population retained only as a labelled diagnostic, never presented as scanner recall.
For each target T5_H1, T10_H3, T20_H5, the output contains raw diagnostic metrics, eligible primary metrics, and parity flags. Precision parity should hold because the selected Top-30 set is unchanged; recall/base-rate denominator parity is independently tested and may correctly differ when populations differ.

## Hard safeguards
- Unique CUT_OFF+SYMBOL keys in all three populations.
- Every eligible key must exist in raw population.
- Raw and eligible outcomes must agree for every shared key and target.
- Every selected prediction must be a member of the eligible population.
- Part-58 Decimal-safe thresholding and UNKNOWN censoring are reused unchanged.
- Empty populations and key/outcome drift fail closed.
- This module is research-only; it does not import or modify production selector, RANKING_SCORE, +1 PRESSURE_FADE, pipeline/walk_forward_backtest.py, Engine A–E, CORE-672, or IPO-PLX.

## Verification
Local isolated unittest run: 5 tests, 5 passed, 0 failed.
- raw and eligible denominator separation with precision parity;
- selected subset enforcement;
- eligible-to-raw key coverage;
- shared outcome drift rejection;
- duplicate raw key rejection.
These are synthetic unit-test fixtures only; Part-59 module has not yet been executed against a newly downloaded full Run #553 archive. Part-58 already executed its metric contract against the original artifact (259,326 eligible rows and 3,000 selected rows), and its corrected metrics matched the accepted Part-57 shadow table.

## Boundaries
No production integration, no workflow dispatch, no fresh backtest, no NSE data acquisition, no 200-session rebuild, no external contact, ₹0 spend. Original Run #553 JSON and ZIP remain immutable. V11.4 remains NOT VALIDATED; PIT membership/ISIN, session-spine and source-permission hard gates remain open. UNKNOWN is neither PASS nor FAIL. No return/profitability guarantee is claimed.

Decision: PART59_RAW_AND_ELIGIBLE_SHADOW_METRICS_SEPARATED__ELIGIBLE_PRIMARY_DENOMINATOR_ENFORCED__5_OF_5_REGRESSION_TESTS_PASS__NO_PRODUCTION_CHANGE
