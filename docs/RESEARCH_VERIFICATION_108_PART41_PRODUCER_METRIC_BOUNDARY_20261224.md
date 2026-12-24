# Research Verification 108 — Part-41: Run #553 Producer Metric Boundary & Integration Gate
Date: 24-Dec-2026 (Asia/Kolkata)
Priority: 100/100 Impact
Base commit: 5a46ab4c99476d8da96a46ab919c01f0c3062f93
Branch: research/part41-producer-metric-boundary-20261224

## Decision
PART41_RESEARCH_ONLY_PRODUCER_BOUNDARY_IMPLEMENTED__4_OF_4_UNIT_TESTS_PASS__RUN553_ORIGINAL_ARTIFACT_INTEGRATION_PASS__PRODUCTION_PATCH_NOT_APPLIED

## 1. Continuity preflight and reuse
- Re-read the Part-40 continuity ledger, report, exact Run #553 artifact evidence, and Part-31 adapter. Reused Parts 30, 31, 39 and 40; no repeated 200-session raw-file audit, no Engine A–E / CORE-672 rebuild, and no new market-data acquisition.
- Original source under audit: `pipeline/walk_forward_backtest.py`, Git blob SHA-1 `d085f7a2d35a88b4c4eaba65144a429a06961b09`.
- Exact Part-31 adapter retained unchanged: Git blob SHA-1 `7d11f4a833cc6507aa0591706c63e16b26470c91`; SHA-256 `bf7b1912b0ab4e141b50781cd3218cf50bf898d2a4ea317351b51988bcbc523e`.

## 2. Root-cause boundary
The original producer calculates selected hits from `pred`, but calculates target positives and base-rate denominator from raw date-only `all_by_date`. `pred` is a selected subset of `universe_pred`; the two populations are not interchangeable. Precision matched because selected TP and selected count were consistent. Recall and base rate were wrong because their denominator population was wider than the eligible universe.

## 3. Part-41 research-only implementation
- Added `research/part41_producer_metrics_boundary.py`, a narrow helper that accepts already-produced eligible-universe and selected rows and delegates row-level identity, Decimal threshold, censoring, subset, and conservation checks to the exact Part-31 adapter.
- Helper replaces only `precision`, `recall`, `base_rate`, and `lift`, and adds an explicit `eligible_universe_metric_audit` block. Unrelated producer metadata and state-performance fields are preserved.
- CSV and JSON sidecars are serialized from the same canonical metric rows. Zero divisors become JSON null; no NaN/Infinity is emitted.
- Added a source patch proposal describing the exact import, replacement of the legacy raw-cohort metric loop, sidecar output and mandatory pre-merge acceptance gates.
- No changes to `pipeline/walk_forward_backtest.py`, workflow YAML, production selector, ranking, or engines.

## 4. Offline test results
- Part-41 focused unit tests: 4/4 PASS, 0 FAIL, exit code 0.
- Tests cover same eligible-population denominators, censored UNKNOWN, merge preservation of unrelated metrics, zero-denominator nulls, duplicate key rejection and selected-label mismatch rejection.
- Exact Run #553 integration against the original retained workflow artifact: 259,326 eligible rows, 3,000 selected rows; selected subset/label parity PASS; all target integer counts and conservation independently reproduced.
- Original precision parity PASS for all targets; original recall/base-rate mismatch reproduced for all targets. This confirms the root cause in the original producer.
- Artifact run `50098090645`, artifact ID `17138800063`, ZIP size 63,733,200 bytes, SHA-256 `b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd` (matches Part-40 immutable identity).

## 5. Exact reconciled outcomes
| Target | Eligible rows | Valid labels | Censored UNKNOWN | Positives | Selected | TP | FP | FN | Precision | Recall | Base rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | 259,326 | 259,174 | 152 | 23,307 | 3,000 | 693 | 2,307 | 22,614 | 23.10% | 2.97% | 8.99% |
| +10% H+3 | 259,326 | 259,326 | 0 | 10,209 | 3,000 | 1,265 | 1,735 | 8,944 | 42.17% | 12.39% | 3.94% |
| +20% H+5 | 259,326 | 259,326 | 0 | 2,083 | 3,000 | 563 | 2,437 | 1,520 | 18.77% | 27.03% | 0.80% |

TP+FP equals selected rows and TP+FN equals eligible positives for every target. H+1's 152 censored rows remain UNKNOWN, not negatives.

## 6. Production integration status
- A reviewed integration patch proposal is saved, but it has NOT been applied.
- Downstream schema compatibility has not yet been tested against every consumer.
- No PR, merge, workflow dispatch, production run, or deployment was initiated. Separate user authorization is required before any production integration.
- Thus Part-41 closes the root-cause diagnosis and creates a tested research-only integration boundary, but does not claim the live producer is fixed.

## 7. Remaining project blockers
G0 project-specific NSE permission remains BLOCKED_NOT_ESTABLISHED; original MSD/55276 and MSD/56654 annexures remain NOT_RETRIEVED; PIT accepted rows 0; historical per-session ISIN continuity 0; canonical raw sessions 198/200; January 2026 Week-2 raw evidence 0/30; maturity and fixed rolling backtest BLOCKED/NOT_RUN; prospective 2%–20% stock-capture objective NOT_VALIDATED.

No NSE contact/download, endpoint or extranet access, raw MII processing, production change, workflow dispatch, merge or spend. ₹0. No synthetic market rows, guessed mappings, fabricated timestamps, forward-fill, look-ahead or date substitution. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.
