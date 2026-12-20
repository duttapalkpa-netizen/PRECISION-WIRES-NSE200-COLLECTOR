# PRECISION-WIRES V11.3 — Research Verification 107, Part-11
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Scope:** Independent original Run #416 artifact recovery and H+5 613-vs-616 reconciliation. This is an audit of an existing artifact; no Engine A–E / CORE-672 rebuild and no production change.

## Decision
`PART11_RUN416_ORIGINAL_ARTIFACT_SHA256_VERIFIED__H5_613_VS_616_EXPLAINED_BY_FLOAT_PARSER_PRECISION__METRICS_RECONCILED__PERFORMANCE_STILL_NOT_ADMISSIBLE`

## 1. Continuity preflight and PASS reuse
- Re-read current Master Continuity Ledger through Part-10, Part-10 report and QA, and searched Library for Run #416 exact artifacts, the January-2026 frozen raw sessions and PIT MII evidence.
- Reused the existing Run #416 identity from the recovered-work index; no new workflow dispatch and no repeated Engine A–E/CORE-672 work.
- Library record identified Run ID `44744602064`, artifact ID `14632139339`, expected ZIP SHA-256 `b12ea634f24af8241ee9a901635dd743195f4b8a3a1511cc2ffe3c3246282082`.

## 2. Original artifact provenance and integrity
- Downloaded the original GitHub Actions artifact `precision-wires-adaptive-416` (artifact ID `14632139339`) from Run `44744602064`.
- GitHub artifact metadata: created `2026-11-20T13:38:39Z`; size 61,990,061 bytes; not expired at audit; source branch `main`; head commit `6572a69776272cbda3fde4fec457bddbf7c58ad5`.
- Independently computed downloaded ZIP SHA-256: `b12ea634f24af8241ee9a901635dd743195f4b8a3a1511cc2ffe3c3246282082`; exact match with GitHub artifact digest.
- Workflow job `136316543188` completed successfully. The final-selection step explicitly reported `PROVISIONAL_ONLY_FINAL_SELECTION_BLOCKED` due to `LIVE_INTRADAY_1M_FEED_MISSING`; therefore the run's Top-N files were research shortlists, not actionable finalists.
- Fetched the historical source at the Run #416 head commit. `pipeline/walk_forward_backtest.py` blob SHA-1 is `d085f7a2d35a88b4c4eaba65144a429a06961b09`, matching the current audited source identity.

## 3. H+5 mismatch root-cause reconciliation
The original ZIP contains:
- `outputs/backtest/walk_forward_predictions.csv` (3,000 Top-30 rows),
- `outputs/backtest/walk_forward_universe_probabilities.csv` (252,020 eligible-universe rows),
- `outputs/backtest/walk_forward_metrics.json`,
- source panel `data/processed/nse_eq_200_sessions.csv` (503,892 rows; 200 distinct sessions).

Raw-file SHA-256 values computed from the ZIP:
- ZIP: `b12ea634f24af8241ee9a901635dd743195f4b8a3a1511cc2ffe3c3246282082`
- predictions CSV: `8ed2d51044373c300ecc5f64e3103b246217794af849f494d80629c967195256`
- metrics JSON: `7f6fa6895c736798368411ab9963ea4ef2680ad663ef57f770925958d00a8482`
- universe CSV: `ec1361ce5275370ce1eb6fce97ba2cf86d4f7e39fc52b5b29fb435f537b43aec`
- processed source panel: `d6810409dbd800e5146e08a1eb1e8b48207354461876acb62cbb2f656fba51db`

The apparent 613-vs-616 difference is explained by CSV float parsing:
1. Default pandas CSV float parsing counts 616 rows with `FUT5_HIGH_PCT >= 20`.
2. The three disputed raw CSV fields are textually `19.999999999999996` for REPRO (2026-09-25), AVANCE (2026-10-29), and ANNAPURNA (2026-10-29). They are strictly below 20, not target hits.
3. Reading the same CSV with pandas `float_precision="round_trip"` preserves those exact values and counts 613.
4. The JSON's H+5 precision is 0.20433333333333334 × 3,000 = 613.
5. Therefore this is **not an underlying artifact row-count mismatch**. It is a parser-precision discrepancy in the earlier CSV reader. The exact H+5 numerator is 613, not 616.

## 4. Independent metric reconciliation
Recomputed Top-30 precision from predictions CSV using round-trip float parsing. Recomputed RAW_DATE_ONLY denominator by loading the original processed panel and applying the recorded source label calculation over the 100 cutoff dates. All 12 metrics match the JSON to floating-point tolerance (max delta < 1e-14).

| Target | Top-30 hits / rows | Precision | RAW_DATE_ONLY winners | Recall | Base rate | Lift |
|---|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 655 / 3,000 | 21.8333% | 23,639 | 2.7708% | 9.1612% | 2.3832× |
| +10% H+3 | 1,204 / 3,000 | 40.1333% | 10,460 | 11.5105% | 4.0537% | 9.9003× |
| +20% H+5 | 613 / 3,000 | 20.4333% | 2,093 | 29.2881% | 0.8111% | 25.1911× |

Population boundary:
- Precision numerator/denominator use the 3,000 selected Top-30 prediction rows.
- Recall/base-rate denominator uses 258,034 RAW_DATE_ONLY rows across the 100 cutoff dates, not the 252,020-row eligible-universe probability export.
- The eligible-universe export is a distinct population and must not be substituted as the RAW_DATE_ONLY denominator. This explains why an earlier cross-check against that export alone gave different recall/base-rate values.

## 5. Critical acceptance boundary
Although the arithmetic and artifact serialization now reconcile, these metrics are **not accepted predictive performance**:
- Run #416's label function still uses per-symbol `shift(-1)` and partial rolling windows, not exact exchange-wide T+1/T+3/T+5 joins.
- The 188/200 session-spine defect and historical PIT membership / ISIN continuity remain unresolved.
- This Run #416 source panel covers 2026-02-01 through 2026-11-20; it does not supply the January-2026 Week-2 frozen 30-session dataset.
- Hence January-2026 Week-2 official raw files remain 0/30, and that Fixed Rolling Backtest remains BLOCKED / NOT RUN.
- The reported rates above are reproduced historical artifact arithmetic only, not evidence-backed prospective 2%–20% mover accuracy or tradable returns.

## 6. Updated disposition and next work
- **Resolved:** Run #416 ZIP digest verified; H+5 613-vs-616 discrepancy explained; precision, recall, base-rate and lift metrics independently reconciled using the correct populations and round-trip float parsing.
- **Still blocked:** January-2026 Week-2 raw sessions, PIT MII/ISIN continuity, exchange-wide session spine, fully matured labels and source-vintage gates.
- **Next 100/100 action:** recover the date-selected official NSE All Reports response and original 30 January-2026 session files with receipts; establish dated PIT MII/identity; only after all gates PASS, authorize the exact-session label implementation/tests and frozen-window backtest.

## 7. Invariants
₹0 spend; official/free sources only; no external contact, paid API, guessed URL, mirror substitution, synthetic research rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling, workflow dispatch, merge or production integration. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
