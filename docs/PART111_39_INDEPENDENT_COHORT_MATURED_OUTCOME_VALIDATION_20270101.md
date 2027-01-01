# PRECISION-WIRES V11.3 — PART-111/39
Date: 2027-01-01 (Asia/Kolkata)
Priority: 100/100 — independent matured-outcome and denominator-boundary validation
Mode: retained Library file only; ₹0; no new collection, backtest, replay, workflow dispatch, or production change.

## 1. Mandatory preflight
- Repository: PUBLIC; default branch `main`.
- Live Main Master Continuity Ledger read-back blob SHA-1: `5e877839892968a1bc45bb8e153ed35563fa551`; header remains `Last reconciled: 2026-12-20`. The canonical ledger tail does not contain the recent PART-111/38 entry; reconciliation is stale.
- Live G0 file `config/permissions/nse_research_permission.json` blob SHA-1: `ef9df10bd657a27adca5735e6e30a6572a2a5881`; decision `BLOCKED`, approval provenance `UNVERIFIED`, no issuer, authorized entity, datasets, purposes, retrieval modes, or workflow scope.
- PART-111/38 report blob SHA-1 `eaf78ac0de328c10e0a72fbac1a29cbf3c3ae52c` was read back. Its 18/18 identity join PASS is reused; not repeated.
- Part-34 and Part-35 admission gates were reviewed. PIT membership accepted 0, historical per-session ISIN continuity accepted 0, G0 BLOCKED, fixed rolling backtest BLOCKED / NOT RUN.

## 2. New reproducible research output
Independently re-derived matured 2%, 3%, and 5% high-touch and close-capture counts from numeric forward returns, split by the three existing cohorts, using only complete H+1/H+3/H+5 rows. Added two-sided 95% Wilson binomial intervals to show uncertainty, especially for small subgroups. No model parameters or thresholds were fitted.

Source: `PART-110-98_FORWARD_OBSERVATIONS.csv`
- Bytes: 307742
- SHA-256: `2ce3b875451ff529dc30fee6d8dbc601b59b62a97cb1bd971843e695d3522b43`
- Shape: 1269 rows × 26 columns
- Unique signal-date/symbol pairs: 423; distinct symbols: 383
- Duplicate `(signal_date, SYMBOL, horizon)` keys: 0
- Complete observations: H+1 422/423; H+3 414/423; H+5 407/423.
- Incomplete/censored rows: H+1 1; H+3 9; H+5 16; excluded, not imputed.

### All-cohort independent results
| Horizon | N | +2% high / close | +3% high / close | +5% high / close |
|---|---:|---:|---:|---:|
| H+1 | 422 | 223/422 (52.84%) / 86/422 (20.38%) | 154/422 (36.49%) / 57/422 (13.51%) | 69/422 (16.35%) / 24/422 (5.69%) |
| H+3 | 414 | 292/414 (70.53%) / 116/414 (28.02%) | 220/414 (53.14%) / 90/414 (21.74%) | 134/414 (32.37%) / 57/414 (13.77%) |
| H+5 | 407 | 312/407 (76.66%) / 128/407 (31.45%) | 260/407 (63.88%) / 107/407 (26.29%) | 173/407 (42.51%) / 75/407 (18.43%) |\n
The cohort-stratified CSV contains exact counts, percentages, Wilson 95% intervals and downside minimum-low distribution (median, p10, worst) for each cohort/horizon/target.

## 3. New data-quality correction / accuracy boundary
- All ten legacy threshold flags (2/5/10/15/20% high and close) match numeric returns on complete rows: 0 mismatches.
- A whole-file comparison shows 26 apparent mismatches for each legacy flag; all 26 rows are incomplete/censored. The partial numeric return fields in those rows must not be interpreted as matured labels. Restricting the acceptance check to complete rows removes every mismatch. This makes the completeness condition explicit and prevents false data-defect alarms or premature target labels.
- 3% high-touch and close-capture are newly derived from numeric returns; no source 3% flags are assumed.

## 4. False positives and missed winners — correct classification
- `complete rows - target close captures` is reported as candidate close non-capture only.
- Conventional FP requires a frozen per-symbol/date positive prediction and matured independent label. FN/missed winners requires the full dated eligible universe including selector negatives. Neither is present in this retained forward-observation file.
- Therefore TP/FP/FN/TN, conventional precision/recall and missed-winner rate remain `NOT_COMPUTABLE`, not zero and not PASS.
- The three cohorts are selected breakout cohorts, not a full point-in-time eligible universe. The outcomes are descriptive cohort statistics, not selector accuracy or a deployable edge.

## 5. Decision
`PART111_39_INDEPENDENT_COHORT_MATURED_OUTCOME_REDERIVATION_PASS_DESCRIPTIVE__2_3_5_PCT_H1_H3_H5__WILSON95_INTERVALS_ADDED__26_INCOMPLETE_ROW_FLAG_DIFFERENCES_EXPLAINED_AND_EXCLUDED__ZERO_COMPLETE_ROW_FLAG_MISMATCHES__FP_FN_PRECISION_RECALL_NOT_COMPUTABLE__G0_BLOCKED__NO_BACKTEST_NO_COLLECTION__INR0`

## 6. Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and separate GCR unchanged. No data collection, simulation, replay, backtest, code/production modification, or spend. ₹0.

## 7. Artifact integrity
| Artifact | SHA-256 |
|---|---|
| `PART111_39_EVIDENCE_REPORT.md` | `f11314fee4a6ddba8d1f06a315c2284a6d5995ce3e93ec8dee1cfec89aebdcc1` |
| `PART111_39_QA.json` | `22a8808363d294629a67afec6fedfc31d03091b9b60b785341846f0425a336ab` |
| `PART111_39_COHORT_MATURED_METRICS.csv` | `180826f012e23e0920f530fe7d1a1f1764a6acbb0dd3248bd5ef32822a5d03ac` |

GitHub read-back was verified for the report, metrics CSV and QA JSON. The master ledger append-only update was also read back from `main`.
