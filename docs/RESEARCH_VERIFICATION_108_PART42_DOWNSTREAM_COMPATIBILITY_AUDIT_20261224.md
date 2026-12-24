# Research Verification 108 — Part-42: Downstream Compatibility & Acceptance Audit
Date: 24-Dec-2026 (Asia/Kolkata)
Priority: 100/100 Impact
Base: `research/part41-producer-metric-boundary-20261224`
Branch: `research/part42-downstream-compatibility-audit-20261224`

## Decision
PART42_RESEARCH_ONLY_DOWNSTREAM_JSON_CSV_COMPATIBILITY_CONTRACT_PASS__17_OF_17_ISOLATED_FIXTURE_TESTS_PASS__PART31_DEPENDENCY_PRESENT_IN_PART42_BRANCH__PRODUCTION_NOT_INTEGRATED

## 1. Continuity and exact scope
- Re-read Part-41 report, QA, integration result, patch proposal, Part-41 branch ledger and exact source files.
- Reused the Run #553 immutable artifact and Part-40/41 reconciled counts. No artifact re-download, no raw-session rehash, no new market-data acquisition, no Engine A–E / CORE-672 rebuild.
- The Part-41 research helper imports `research.part31_eligible_universe_adapter`. Part-42 explicitly verifies that this dependency is present in the Part-42 branch at the exact Part-31 Git blob SHA-1 `7d11f4a833cc6507aa0591706c63e16b26470c91`. This closes a branch-packaging/import dependency gap for a standalone Part-41 handoff; it does not alter adapter logic.

## 2. Downstream consumer inventory
Repository code search and source inspection identified:
1. `pipeline/walk_forward_backtest.py`: producer writes `outputs/backtest/walk_forward_metrics.json`, `walk_forward_predictions.csv`, `walk_forward_universe_probabilities.csv`, diagnostic CSV, behavioral DNA JSON and missed-winner CSV. Part-41 proposal changes only metric JSON fields plus additive sidecars; no prediction/universe/diagnostic output contract is changed.
2. `research/part57_run553_artifact_audit.py`: reads `precision`, `recall`, `base_rate` as target-keyed JSON maps.
3. `research/part58_run553_artifact_validator.py`: reads the same three target-keyed maps using `.get(metric, {}).get(target)`.
4. `research/part63_run553_metric_sidecar.py`: reads the same maps for parity comparison. The existing top-level map names and target keys must therefore remain unchanged.
5. `research/part69_run553_horizon_grid.py` and `pipeline/v11_3_cost_aware_backtest.py`: consume the row-level predictions/universe CSVs, not the metrics JSON. Those CSV paths and schemas are not modified by the proposed metric boundary.
6. Historical Daily Unified Top-5 / Nightly review documents cite the metrics JSON values as report evidence; these are stored reports, not executable consumers. Repository search did not establish a complete external alert-client inventory; any external consumer remains UNKNOWN until inspected.

## 3. Compatibility contract
- Preserve existing top-level keys: `engine`, `sessions_requested`, `sessions_tested`, `candidate_rows`, `top_n`, `ranking`, `probability_targets`, `precision`, `recall`, `base_rate`, `lift`, `state_performance` and other unrelated producer metadata.
- Preserve target-keyed maps `T5_H1`, `T10_H3`, `T20_H5` under precision/recall/base_rate/lift.
- Preserve state-performance and winner-separation objects byte-for-value at the Python object level; the helper uses a shallow top-level copy and replaces only the four named metric maps, adding `eligible_universe_metric_audit`.
- Additive fields must not remove or rename legacy keys. Sidecars are additive; legacy output filenames remain.
- Keep `walk_forward_predictions.csv`, `walk_forward_universe_probabilities.csv`, `behavioral_dna_library.json`, `diagnostic_separation_672.csv`, and `missed_winner_lab.csv` unchanged by this narrow metric patch.
- Cost-aware replay reads the prediction CSV, so the metric JSON boundary alone does not alter its input interface.
- Preserve UNKNOWN/censored label semantics and exact Decimal threshold behavior through Part-31.

## 4. Test results
- Combined Part-31 adapter, Part-41 boundary and Part-42 downstream compatibility contract: 17/17 PASS, 0 FAIL, 0 errors, process exit 0 in an isolated Python test harness.
- All tests use small synthetic contract fixtures only; no market observations or backtest were used.
- Part-42 adds five compatibility tests for legacy top-level keys, target-map shape, preservation of state/unrelated metadata, additive audit + canonical sidecar row count, and no mutation of prediction input.
- This is an isolated local test execution, not a GitHub Actions CI run, not a real consumer integration run, and not proof of every external alert client.

## 5. Compatibility disposition
- Research-only JSON/CSV interface contract: PASS for inspected in-repository consumers.
- Part-31 adapter dependency included in Part-42 branch: PASS (exact Git blob SHA-1 above).
- Real consumer end-to-end integration: NOT_RUN.
- External alert/report consumer inventory: UNKNOWN / NOT_COMPLETE.
- Part-41 patch proposal applied to `pipeline/walk_forward_backtest.py`: NO.
- Workflow dispatch, PR, merge, deployment: NO.
- Production change: NO.

## 6. Project gates and invariants
- G0 project-specific NSE permission: BLOCKED_NOT_ESTABLISHED.
- Original MSD/55276 and MSD/56654 technical annexures: NOT_RETRIEVED.
- PIT accepted rows: 0; historical per-session ISIN continuity accepted: 0.
- Canonical raw sessions: 198/200; January 2026 Week-2 raw session evidence: 0/30.
- Matured H+1/H+3/H+5 evidence and fixed rolling backtest: BLOCKED / NOT_RUN.
- Core prospective 2%–20% stock-capture objective: NOT_VALIDATED.
- No NSE contact, new NSE data acquisition, endpoint/extranet access, raw MII processing, backtest, workflow dispatch, PR/merge, production change or spend. ₹0.
- No synthetic market data, guessed mapping, fabricated timestamp, forward-fill, date substitution or look-ahead.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged.

## 7. Part-43 next highest-impact action
Prepare a bounded non-production integration harness that invokes the Part-41 metric boundary at the exact proposed producer insertion point using the retained Run #553 artifact inputs, asserts all legacy JSON keys and downstream reader expectations, and compares corrected metric maps/sidecars to Part-40/41 canonical counts. Do not modify the production pipeline or dispatch the collection workflow. External consumers remain an explicit pre-merge blocker.

Final decision: Part-42 closes the inspected in-repository interface-contract and dependency-packaging checks. It does not close real end-to-end consumer integration, external client inventory, NSE permission/PIT/session/maturity gates, or the core stock-capture objective.
