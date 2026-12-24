# Part-41 Research-Only Producer Integration Patch Proposal

Status: REVIEWED / TESTED OFFLINE / NOT APPLIED TO PRODUCTION

## Existing defect boundary

The audited `pipeline/walk_forward_backtest.py` currently computes selected hits from `pred`, but computes target positives and base-rate denominator from `all_by_date`, the raw date-only cohort. That mixes populations: selected predictions are drawn from the eligible `universe_pred` population, while recall/base-rate use a broader raw population.

## Required producer insertion

Add the research helper import:

```python
from research.part41_producer_metrics_boundary import merge_corrected_metrics
```

After the base `metrics` dictionary is initialized (where `precision`, `recall`, `base_rate`, and `lift` are empty dictionaries), replace the legacy `all_by_date` target loop with:

```python
metrics, eligible_metric_csv, eligible_metric_json = merge_corrected_metrics(
    metrics,
    universe_pred.to_dict("records"),
    pred.to_dict("records"),
)
```

At the output-writing section, add:

```python
(OUT / "walk_forward_eligible_universe_metrics.csv").write_text(eligible_metric_csv)
(OUT / "walk_forward_eligible_universe_metrics.json").write_text(eligible_metric_json + "\n")
```

Keep the existing `walk_forward_metrics.json` write; it will now serialize the corrected `precision`, `recall`, `base_rate`, `lift`, and the explicit `eligible_universe_metric_audit` block. All unrelated engine metadata and state-performance fields are preserved by the helper.

## Preconditions and acceptance gates before any production integration

1. The exact Part-31 adapter and Part-41 helper are reviewed as source files in the target commit; imports must resolve in CI.
2. Run the four Part-41 unit tests and exact-artifact integration test in CI; require all PASS.
3. Verify output schema compatibility with every existing downstream consumer of `walk_forward_metrics.json`.
4. Verify CSV/JSON sidecar retention and artifact upload paths.
5. Run a bounded research-only workflow on the exact retained Run #553 artifact and compare all integer counts; require exact equality.
6. Only after the user explicitly authorizes a separate change may a PR/merge or production workflow execution be considered.

## Explicitly not done

No patch was applied to `pipeline/walk_forward_backtest.py`; no workflow YAML, production selector, ranking score, Engine A–E, CORE-672, IPO-PLX V2.0, or GCR code was modified. This proposal is not a production fix and does not close G0/PIT/ISIN/session/maturity gates.
