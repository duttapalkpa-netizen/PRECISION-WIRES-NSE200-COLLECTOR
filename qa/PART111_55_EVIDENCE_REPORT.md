# PRECISION-WIRES V11.3 — PART-111/55
Date: 2027-01-01 (Asia/Kolkata) | Cost: INR 0

## Preflight
- Main Ledger freshly fetched: blob `02a79957ac0e8e8c3055254e13a07d1070753ab2`; PART-111/54 is present.
- G0 permission register blob `ef9df10bd657a27adca5735e6e30a6572a2a5881`: `decision=BLOCKED`; approval provenance `UNVERIFIED`; datasets, purposes, retrieval modes and workflow refs empty.
- Existing Library source PART111_53_DAILY_CUTOFF_METRICS.csv retrieved; no new NSE collection, endpoint probe, workflow dispatch, backtest/replay, production edit or spend.

## New research output: cross-horizon label monotonicity and confusion-matrix integrity
Source contains 7,200 cutoff-rule rows, 100 cutoffs, targets 2/3/5%, horizons H+1/H+3/H+5 and 8 rules. Input SHA-256: `f4c7511eed3ffb573a26671d63e586130c0547b57cf8d7dd9225d2fc4f917332`.

Confusion accounting checks:
- positive_identity: 7,200/7,200 pass; 0 fail.
- negative_identity: 7,200/7,200 pass; 0 fail.
- signal_identity: 7,200/7,200 pass; 0 fail.
- population_identity: 7,200/7,200 pass; 0 fail.

For a high-touch maximum-high label, the count of positive names should be non-decreasing as the observation horizon extends from H+1 to H+3 to H+5. To avoid duplicate rule rows, the check uses V12 once per target and cutoff:

- +2%: 100 cutoffs; non-monotonic cutoffs 0; positive totals H+1/H+3/H+5 = 104,556/182,652/208,157.
- +3%: 100 cutoffs; non-monotonic cutoffs 0; positive totals H+1/H+3/H+5 = 62,048/129,534/165,769.
- +5%: 100 cutoffs; non-monotonic cutoffs 0; positive totals H+1/H+3/H+5 = 23,259/59,457/94,600.

## Interpretation and limits
- The existing aggregate table passes the four arithmetic confusion-matrix identities for every row.
- Positive counts are non-decreasing across H+1/H+3/H+5 for all 100 cutoffs at each of +2%, +3% and +5%. This supports internal horizon-label consistency at the aggregated cutoff level; it does not prove row-level label correctness, PIT/ISIN identity, or independent outcome maturity.
- The pooled 72 rule/target/horizon summaries are provided as a compact FP/FN/precision/recall reference. They are descriptive re-aggregations of PART-111/53, not new independent observations.
- No model correction, feature change, threshold selection, before/after validation, or measured accuracy gain was performed. Therefore accuracy improvement is **NOT PROVEN**. A genuine improvement test requires candidate-level predictions and labels on a frozen, independent evaluation split, plus authorized data scope.

## Acceptance
- New reproducible QA diagnostic: PASS (arithmetic and monotonicity checks).
- Predictive accuracy improvement: NOT PROVEN.
- Production acceptance: NOT ACCEPTED; no production changes.
- G0: BLOCKED; no new collection.
- PIT/ISIN: NOT ESTABLISHED.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged.