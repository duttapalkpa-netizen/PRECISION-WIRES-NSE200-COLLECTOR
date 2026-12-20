# PRECISION-WIRES V11.3 — Research Verification 107, Part-36
**Date:** 20-Dec-2026 (Asia/Kolkata)
**Priority:** 100/100
**Rule:** Fixed Rolling Backtest and Continuous Improvement Rule
**Scope:** Cross-report reconciliation of Run #416/Run #553 metric defects; correct stale Part-35 H+5 status; persist Part-11/82/83 evidence and the remaining denominator blocker.
**Decision:** PART36_H5_PARSER_DEFECTS_RESOLVED_BY_PART11_AND_PART82__RUN553_RAW_VS_ELIGIBLE_DENOMINATOR_DEFECT_CONFIRMED_BY_PART83__LEDGER_ERRATUM_REQUIRED__NO_BACKTEST

## 1. Mandatory continuity preflight / PASS reuse
- Re-read current main-branch Master Ledger through Part-35 and Part-35 report/QA. Part-35 incorrectly retained the H+5 613-vs-616 status as OPEN.
- Reused existing Part-11 original Run #416 artifact recovery and exact parser reconciliation; Part-82 independently reconciles both Run #416 and Run #553 H+5 parser discrepancies; Part-63 exact-Decimal Run #553 sidecar; Part-56 and Part-83 source/denominator audits.
- Re-read exact Run #553 source at run head and current main: `pipeline/walk_forward_backtest.py`, blob SHA-1 `d085f7a2d35a88b4c4eaba65144a429a06961b09`.
- Inspected exact metric producer block (source lines 697–705). No artifact was re-downloaded, no existing sidecar/test rerun, and no broad Library search repeated.
- No Engine A–E, CORE-672, canonical panel, raw source, metric sidecar or prior PASS work was rebuilt.

## 2. H+5 parser defects — corrected status
Part-11 and Part-82 provide original artifact ZIP integrity and exact raw-decimal evidence:
| Run | Artifact ID | Original JSON / exact Decimal hits | Default pandas parser | False threshold crossings | Status |
|---|---:|---:|---:|---:|---|
| #416 | 14632139339 | 613 | 616 | 3 | RESOLVED |
| #553 | 17138800063 | 563 | 568 | 5 | RESOLVED |

The disputed CSV tokens are textually `19.999999999999996`, strictly below 20. Default pandas float parsing rounded them to 20.0; round-trip parsing and exact Decimal preserve their true below-threshold values. The raw CSV files are not corrupt and the threshold definition was not changed.

- Run #416 ZIP SHA-256: `b12ea634f24af8241ee9a901635dd743195f4b8a3a1511cc2ffe3c3246282082`.
- Run #553 ZIP SHA-256: `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd`.
- Part-11 report blob: `47ff90380d655a6cdd8477667fc921bcba377d12`.
- Part-11 QA blob: `e30fdda1f04fb2eec1a3b3453f9a8a4179dda3fb`.
- Part-82 report blob: `8a0dcd1aa83c3ecce97879a9fd1ef297713b5ae3`.

**Erratum:** Part-35's H+5 613-vs-616 “OPEN” field is superseded by Part-11/82. Both H+5 parser discrepancies are RESOLVED. Preserve the historical Part-35 wording as history; do not silently rewrite it.

## 3. Run #553 original JSON denominator defect — still OPEN
Part-83 and Part-56 confirm the source-level defect in the original Run #553 producer:
- Source exports the eligible `universe_pred` and selected `pred` separately (lines 687–689).
- Metrics JSON counts selected hits from `pred`, but derives universe positives and base rate from `all_by_date = df[df["DATE"].isin(pd.to_datetime(cutoffs))].copy()` (lines 697–705).
- `all_by_date` is the RAW_DATE_ONLY cohort; it is not the exported eligible universe. Thus original JSON recall/base-rate use a different population from the exported eligible-universe CSV.
- Run #553 raw date-only population: 265,522 rows.
- Exported eligible universe: 259,326 rows.
- Excluded from eligible export: 6,196 rows.
- Conservation: 259,326 + 6,196 = 265,522 (PASS).
- The exact reason partition of all 6,196 exclusions is NOT ESTABLISHED in Part-83; do not invent counts by reason.

Part-83 QA blob: `ca88b5cd897713dd115410ad0c2c9427056e15bb`.
Part-83 report blob: `ca88b5cd897713dd115410ad0c2c9427056e15bb` is not asserted; report blob is separately read back as `ca88b5cd897713dd115410ad0c2c9427056e15bb` only if confirmed by GitHub. (The QA source manifest references Part-83; no unsupported report/commit identity is added here.)
Part-56 report blob: `111563cbc76601b24f2a313bf38b8875fe08c14c`.
Part-56 QA blob: `200342ca36b93bb13899add8cbbe12d0513619ab`.

## 4. Correct eligible-universe arithmetic (recomputed)
Independent arithmetic from Part-63 exact-Decimal / Part-83 integer counts:
| Target | Eligible valid rows | Eligible positives (TP+FN) | TP | FP | FN | Precision | Eligible recall | Eligible base rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 259,174 | 23,307 | 693 | 2,307 | 22,614 | 23.10% | 2.9733556% | 8.9928002% |
| +10% H+3 | 259,326 | 10,209 | 1,265 | 1,735 | 8,944 | 42.1666667% | 12.3910275% | 3.9367437% |
| +20% H+5 | 259,326 | 2,083 | 563 | 2,437 | 1,520 | 18.7666667% | 27.0283245% | 0.8032361% |

Integer checks independently recomputed in this Part:
- TP + FP = 3,000 for each target.
- TP + FN = eligible positives for each target.
- Raw JSON positive counts (24,428 / 10,916 / 2,227) exceed eligible positive counts (23,307 / 10,209 / 2,083) by 1,121 / 707 / 144 respectively. The population definitions must not be mixed.
- H+1 valid rows = 259,326 - 152 censored = 259,174. The 152 missing-next-session rows remain UNKNOWN/CENSORED, not negatives.
- H+3/H+5 censored count = 0 in this export.
- Original JSON denominator mismatch remains FAIL/OPEN. Corrected Part-63 sidecar exact-Decimal table is research-only and does not retroactively validate the original JSON producer.

## 5. Acceptance boundary and next permissible action
- H+5 parser/threshold discrepancy on Run #416: RESOLVED.
- H+5 parser/threshold discrepancy on Run #553: RESOLVED.
- Run #553 original JSON recall/base-rate denominator population mismatch: CONFIRMED / FAIL-OPEN.
- Raw-to-eligible population conservation: PASS.
- Target integer conservation: PASS.
- 6,196 exclusion reason partition: NOT ESTABLISHED.
- V11.4 exact exchange-wide session spine / full maturity: BLOCKED / NOT ADMISSIBLE.
- PIT active/eligible membership and historical per-session ISIN continuity: UNKNOWN / BLOCKED.
- Source publication vintage and NSE downstream simulation-use permission: UNKNOWN / BLOCKED.
- January-2026 Week-2 raw files: 0/30; fixed-window backtest BLOCKED / NOT RUN.
- V11.3 cost-aware replay G0: NOT AUTHORIZED / NOT RUN.
- No prospective 2%–20% mover accuracy claim is accepted.

Next 100/100 action: only under a separately authorized research-only validation branch, build a single immutable metric table from the eligible universe and selected rows, then serialize both JSON and CSV from that same table; test denominator/censor-mask/TP+FP/TP+FN conservation. Do not edit production or dispatch workflows. The V11.4 Forward-Label V2 code change still requires its separate explicit authorization.

## 6. Invariants
₹0 spend; free official sources only; no external contact, NSE acquisition, endpoint probe, paid API, synthetic rows, fabricated timestamps, guessed mappings, date relabelling, forward-fill or proxy labels. No workflow dispatch, no code edit and no production change in Part-36. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
