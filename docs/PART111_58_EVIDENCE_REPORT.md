# PRECISION-WIRES V11.3 — PART-111/58
Date: 2027-01-02 (Asia/Kolkata) | Cost ₹0
Scope: retained PART-111/51 aggregate feature metrics only; no new NSE data, workflow dispatch, backtest/replay, or production change.

## Preflight
- Main Continuity Ledger freshly fetched from main; blob 96d7202601f677ebaf50a03e03f87c6690e01b20. Latest recorded entry is PART-111/56.
- G0 permission register blob ef9df10bd657a27adca5735e6e30a6572a2a5881: BLOCKED; approval provenance UNVERIFIED; issuer, authorized entity, datasets, purposes, retrieval modes and workflow scopes empty.
- Existing Library source PART111_51_VOLUME_PRICE_BREAKOUT_METRICS.csv retrieved; 7,866 bytes; SHA-256 de49f0315c87021fe4ee0133c6b1f63027dab61f5d3b7e482c37bc82d2a812ac.
- No collection, endpoint probe, workflow dispatch, replay/backtest, production edit or spend.

## New research output
- Reconciled 54 feature-rule/target/horizon rows across 9 cells (+2/+3/+5%; H+1/H+3/H+5; 6 rules per cell).
- All 54 confusion-matrix identities passed: TP+FP+FN+TN=n; TP+FN=universe_winners; FP+TN=n-universe_winners; TP+FP=feature_positive_rows.
- Recomputed precision, recall, base rate and lift from integer counts; maximum absolute difference from stored metrics: 4.93e-7.
- Exact within-cell precision/recall Pareto frontier: 22/54 combinations efficient; 32 dominated.

## Selected findings
- +2% H+1: PRICE_STRUCTURE recall 23.47% vs VOLUME_EXPANSION 18.54%; VOLUME_PRICE_STRUCTURE precision 49.13% / recall 7.43%; VOLUME_CONFIRMED_BREAKOUT precision 52.09% / recall 2.91%.
- +3% H+1: PRICE_STRUCTURE recall 24.30%; VOLUME_EXPANSION recall 20.51%; VOLUME_PRICE_STRUCTURE precision 33.68% / recall 8.59%; confirmed breakout precision 36.48% / recall 3.44%.
- +5% H+1: PRICE_STRUCTURE recall 27.17%; VOLUME_EXPANSION recall 24.65%; VOLUME_PRICE_STRUCTURE precision 16.84% / recall 11.46%; confirmed breakout precision 19.64% / recall 4.94%.
- No single feature rule maximizes both precision and recall. Several confluence/breakout rules are dominated in H+3/H+5 cells.

## Limitations
Aggregate confusion matrices do not contain candidate-level feature intersections. Therefore no OR/AND ensemble, candidate reranking, incremental capture, or stock-specific missed-winner correction can be inferred. This is not independent holdout validation. No before/after comparison or executable-trade outcome test was run. Accuracy improvement NOT PROVEN; no production threshold change recommended.

## Reproducibility
- Script SHA-256 e96e43ca5686ab2fc5035bbde79699f69e216f6e06285140684c7009564266d4
- Full frontier CSV SHA-256 6251d94afc108838c08c1771d5f10fdc463ff094feeb34b46e6e32e4de9bbc6c
- Efficient-only CSV SHA-256 48b17bfdeb48738742f12e93fec7c5b0f837e83423d8edce2c62ffe63e1465d5
- Two clean reruns byte-identical; all 54 integrity checks passed.

## Acceptance
- New Pareto frontier diagnostic PASS; confusion and metric reconciliation PASS 54/54; deterministic reproduction PASS.
- Predictive accuracy improvement NOT PROVEN; PIT/ISIN NOT ESTABLISHED; G0 BLOCKED; production acceptance NOT ACCEPTED.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged. Cost ₹0.

Decision: PART111_58_54_ROW_RECONCILIATION_PASS__22_PARETO_EFFICIENT_RULE_CELLS__PRECISION_RECALL_TRADEOFF_CONFIRMED__NO_ACCURACY_LIFT_PROOF__G0_BLOCKED__INR0
