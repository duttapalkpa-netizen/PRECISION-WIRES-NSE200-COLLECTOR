# Point-in-Time Full-Universe Decision Ledger — Research Contract

Date: 10-Dec-2026  
Status: DESIGN + QA CONTRACT ONLY — NOT INTEGRATED

## Why this is needed
The current walk-forward pipeline builds the cutoff frame, then drops rows with missing `TOMORROW_EXPANSION_SCORE` and rows with `HISTORY_DEPTH_AT_T < 20`. It emits full-universe probabilities only for the remaining frame, and the 56×12 diagnostic rows are generated only for Top-30 picks. Thus current outputs cannot explain every security's inclusion/exclusion before ranking, nor prove every gate for every symbol.

## Required artifacts
1. `point_in_time_decisions.csv`: exactly one row per symbol in the point-in-time exchange universe per cutoff, including excluded and unresolved rows.
2. `point_in_time_filter_evidence.csv`: one row per decision row and configured hard-gate/filter ID, with PASS/FAIL/UNKNOWN/NOT_APPLICABLE, observed value, threshold/operator, reason, evidence source, source timestamp/vintage and SHA-256.
3. `point_in_time_run_manifest.json`: run ID, cutoff/session spine hash, universe/security-master hash, raw data/manifest hashes, code SHA, config SHA, selector/version, run timestamp and row counts.

## Decision-row fields
`cutoff_session, symbol, isin, security_master_snapshot_sha256, raw_dataset_sha256, source_manifest_sha256, source_vintage, decision_asof_utc, feature_max_source_timestamp_utc, code_sha, config_sha, selector_id, selector_version, identity_status, data_provenance_status, universe_status, eligibility_status, eligibility_reason_code, selection_status, rank, score, selection_reason_code`.

## Filter-evidence fields
`cutoff_session, symbol, filter_id, filter_status, observed_value, threshold, operator, reason_code, evidence_source_id, source_timestamp_utc, source_vintage, source_sha256`.

## State semantics
- `PASS`: the exact gate was evaluated and supporting evidence is retained.
- `FAIL`: the exact gate was evaluated and failed; preserve the observed value and threshold.
- `UNKNOWN`: evidence, source vintage, identity, or timestamp is missing/unverified. Never convert UNKNOWN to FAIL or PASS.
- `NOT_APPLICABLE`: only with an explicit reason code; never use it to hide missing evidence. For a required hard gate it remains unresolved and blocks selection unless a separately versioned configuration explicitly removes that gate from the required set.
- `SELECTED`: permitted only when identity, provenance, universe and eligibility gates all PASS, every required hard filter passes, and rank/score are present.
- `BLOCKED_UNKNOWN`: at least one required hard gate/filter remains UNKNOWN and no known hard-gate FAIL dominates.
- `NOT_SELECTED`: a known exclusion/failure or a valid ranking position below the configured selection limit. Reason code must distinguish these.
- All fields ending in `_utc` require an explicit UTC timestamp (Z / +00:00); a local offset is rejected until explicitly normalized.
- A feature timestamp later than decision_asof_utc is look-ahead and fails QA.
- One decision row per symbol/cutoff; one filter-evidence row per symbol/cutoff/filter ID. No duplicate keys, silent omissions or Top-N-only coverage.

## Separation from existing research invariants
- This is a research-only audit contract; it does not change Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E or IPO-PLX V2.0.
- CORE-672 diagnostics are not redefined as hard eligibility gates. The contract records only explicitly configured decision gates in the filter-evidence table; uncomputed diagnostics remain UNKNOWN in their own evidence scope.
- The current 188-session accepted observed history is not upgraded to 200. Do not compute or claim matured H+3/H+5 outcomes from the defective labels or missing sessions.
- The existing selected-cohort prospective tracker is not a substitute for a full point-in-time exchange-universe ledger.
- No workflow dispatch, NSE acquisition, paid source, synthetic market row, forward-fill, inferred timestamp or production merge is authorized.

## Bounded implementation order
1. Freeze the point-in-time universe source and identity snapshot per cutoff.
2. Capture each symbol before any `dropna`/history-depth filter; write explicit exclusion reasons.
3. Evaluate configured hard gates once, preserving PASS/FAIL/UNKNOWN and evidence lineage.
4. Rank only rows whose hard gates PASS; retain ranks and scores for all eligible rows, including below Top-N.
5. Validate full symbol coverage and filter evidence before any matured outcome join.
6. Join exact-session outcomes only after a valid session spine and corrected label implementation are accepted.

## Acceptance
The schema and validator can be regression-tested with synthetic metadata fixtures, but those tests are not market data. Full-universe coverage is NOT VALIDATED until the point-in-time security-master universe, all source rows and the complete per-symbol filter evidence are present and hash-reconciled.

## Regression checkpoint
- Nine deterministic local mirror cases passed: complete selected row, missing universe symbol, missing filter evidence, duplicate decision key, UNKNOWN hard-gate blocking, UNKNOWN remains distinct from FAIL, feature timestamp after decision cutoff, non-UTC timestamp rejection, and NOT_APPLICABLE hard-gate blocking.
- These local mirror tests are metadata fixtures, not market data. The committed repository test module was not executed in GitHub Actions and no workflow was dispatched.
