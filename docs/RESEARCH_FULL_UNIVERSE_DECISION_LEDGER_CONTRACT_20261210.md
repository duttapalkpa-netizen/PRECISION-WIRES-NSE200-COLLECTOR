# PRECISION-WIRES Full-Universe Decision Ledger Contract — 10-Dec-2026

## Scope
Research-only schema and validation contract for point-in-time early-winner selection/rejection audit. This does not change or execute the production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, or walk-forward workflow.

## Source-code finding
Inspection of main `pipeline/walk_forward_backtest.py` shows that each cutoff frame is reduced to rows with non-null `TOMORROW_EXPANSION_SCORE` and `HISTORY_DEPTH_AT_T >= 20` before ranking. `walk_forward_universe_probabilities.csv` is written from this reduced frame, not from every security in the source panel. The top-30 prediction output explains selected rows; the missed-winner output is generated only after future outcomes are inspected. This is insufficient as a complete pre-outcome decision ledger for every eligible and excluded symbol.
The audit-only prospective tracker similarly stores chosen rows and their outcomes; it does not establish a full point-in-time inclusion/exclusion ledger for the entire candidate universe.

## Contract added
- One decision row per `CUTOFF_DATE × SYMBOL`, with immutable run/config/code hashes, point-in-time universe source/hash, raw price source/hash, publication and retrieval timestamps, security identity, tri-state data/feature/universe status, explicit eligibility, exclusion reason codes, scores, rank and selected flag.
- Separate long-form filter-evidence table keyed by run/cutoff/symbol/step/filter, preserving the existing 56×12 (672) structure and POSITIVE/NEGATIVE/UNKNOWN. UNKNOWN is not converted to FAIL.
- Fail-closed validators reject missing provenance, duplicate cutoff-symbol rows, excluded rows without reasons, included rows without rank/selection status, and filter classifications without evidence values.

## Important data limitation
A historical point-in-time eligible universe cannot be reconstructed from a current security master alone. The builder must require a dated/vintage NSE active-security membership source or retain membership as UNKNOWN; it must not silently equate all symbols in the processed bhavcopy with the full eligible NSE universe.

## Acceptance
- Schema/validator and deterministic regression tests added on research-only branch.
- No real historical decision rows generated: point-in-time membership vintage, verified 200-session spine, and valid outcome labels are not yet accepted.
- No ranking recalculation, production code modification, workflow dispatch, merge or production integration.
- This contract is an audit scaffold, not evidence that the main early-winner goal is complete.

## Next bounded task
Find and verify an already-retained, dated NSE active-security membership snapshot and its provenance. If none exists, mark universe membership UNKNOWN and document the exact source gap. Only after that and a valid session spine should an audit-only builder emit one row for every symbol/cutoff, including pre-ranking exclusions.
