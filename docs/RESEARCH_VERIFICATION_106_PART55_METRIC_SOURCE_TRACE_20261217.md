# Research Verification 106 — Part-55
Date: 17-Dec-2026 (Asia/Kolkata)
Scope: bounded source-code trace for Part-54 Run #553 JSON/CSV metric mismatch. Observation-only; no code or production changes.

## Continuity preflight / reuse
- Re-read Master Continuity Ledger (pre-Part-55 blob 1c07211c77b04909c9b757381e3c78d84b4fc4b3), Part-54 report, QA, SHA manifest, and 17-Dec Nightly Rotation Backtest Review.
- Reused Run #553 / ID 50098090645 / artifact #17138800063 and Part-54's verified exports. No artifact redownload, NSE collection, 200-session rebuild, CORE-672/Engines A–E rerun, workflow dispatch, or selector/production modification.
- Part-54 evidence retained: 259,326 universe rows; 3,000 selected rows; selected-key join 3,000/3,000; 152 H+1 rows right-censored by absent next-session rows. Do not treat these as negatives.

## High-impact source-code finding
- Current repository default-branch source `pipeline/walk_forward_backtest.py`, blob SHA-1 `d085f7a2d35a88b4c4eaba65144a429a06961b09`, was fetched and inspected (773 lines).
- Lines 687–689 export `universe_pred` and `pred` as separate CSVs.
- Lines 697–705 build the JSON metric denominator from `all_by_date=df[df["DATE"].isin(pd.to_datetime(cutoffs))]`, count universe winners from this raw date-filtered dataframe, and divide by `len(all_by_date)`. It does not use the exported `universe_pred` as the common eligible population.
- `universe_pred` is independently built earlier in the walk-forward process and exported at line 687. The source-code structure therefore permits the JSON recall/base-rate denominator and CSV-derived exported-universe denominator to differ through membership/eligibility filtering. This is a concrete, high-impact denominator-definition defect in the inspected source lineage.
- JSON TP is counted from `pred` at line 700, while the CSV independently exposes selected prediction rows. No shared immutable target-metric table or parity assertion is present in the inspected metric-writing block.
- This mechanism is consistent with Part-54's recall/base-rate mismatches; it is not proof that this exact blob was the code executed by Run #553. The Part-54 evidence did not record Run #553's workflow head SHA. Run #553 source-to-artifact identity therefore remains UNKNOWN until the run head/checkout SHA is recovered.
- The source also computes `universe=int((all_by_date[FUT... ]>=t).sum())` without an explicit valid-label mask. The 152 missing H+1 labels must remain censored/UNKNOWN; a comparison against NaN happens to be false in pandas but does not constitute a documented censoring policy or auditable eligible-denominator rule.
- No speculative numeric correction made. The 152 H+1 censored records remain `UNKNOWN_CENSORED_NO_NEXT_SESSION_ROW`.

## Acceptance
- PASS: Part-54 evidence re-read; current source blob and exact metric/export lines inspected; structural denominator mismatch mechanism identified.
- OPEN: Run #553 exact source commit/head not proven; current source code not asserted as artifact-executed source. JSON/CSV parity remains FAIL/OPEN.
- NOT DONE: code change, unit test, metric regeneration, workflow dispatch. These require exact Run #553 source identity and a bounded approved implementation; do not patch production blindly.
- Required next action: recover Run #553 workflow run's head SHA and job checkout/log evidence, fetch `pipeline/walk_forward_backtest.py` at that exact SHA, compare to blob `d085f7a...`; then implement a non-production shadow metric function that creates one immutable per-target table (valid universe rows, positives, TP, FP, FN, precision, recall, base rate), serializes JSON/CSV from that table, and asserts exact parity. Preserve H+1 censoring explicitly.
- ₹0; official/free sources only; no external contact; no synthetic labels/timestamps; UNKNOWN never PASS. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.

Decision: PART55_SOURCE_TRACE_PASS__RAW_ALL_BY_DATE_VS_EXPORTED_UNIVERSE_DENOMINATOR_MECHANISM_IDENTIFIED__RUN553_SOURCE_COMMIT_UNVERIFIED__JSON_CSV_PARITY_FAIL_OPEN__NO_CODE_OR_PRODUCTION_CHANGE
