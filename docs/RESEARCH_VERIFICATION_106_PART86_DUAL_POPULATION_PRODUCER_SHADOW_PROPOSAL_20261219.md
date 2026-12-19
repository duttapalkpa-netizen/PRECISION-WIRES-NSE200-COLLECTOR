# PRECISION-WIRES Research Verification 106 — Part-86
Date: 19-Dec-2026 (Asia/Kolkata)
Scope: Isolated research-only producer shadow proposal for Run #553 denominator reporting.
Status: PROPOSAL ONLY — no producer code, runtime output, workflow, merge or production change.

## 1. Continuity and source basis
- Based on main-branch Master Continuity Ledger Part-85, exact Run #553 source-head audit, Part-63 exact-Decimal sidecar and Part-84 real-artifact validation.
- Run #553: run ID 50098090645; artifact ID 17138800063; source head bb9ff16e40ad2d2df855bad48f2e0d8d2567c5dd; producer blob d085f7a2d35a88b4c4eaba65144a429a06961b09.
- Original artifact ZIP SHA-256: b1b9a46ed1c9eee0a93c63fe9f963062b38886ec98aade9e51654d21a806a9bd.
- Processed panel SHA-256: bfe1c0ae7d89c977d3ec32f85af83379ff85394473f2ce5b1ce99e94acfd32dd.
- Reuse the Part-85 populations and counts; do not rebuild the panel or rerun Engine A–E/CORE-672.

## 2. Proposed shadow output
The proposal adds a separately named research-only sidecar; it does not replace or rewrite the original Run #553 JSON. Each target is reported twice, with explicit population identity:
1. RAW_DATE_ONLY — source-compatible denominator population, retained to explain/reproduce the legacy JSON.
2. ELIGIBLE_UNIVERSE — selector-eligible exported universe, the population required for eligible-universe performance reporting.

Each row must carry target, horizon_sessions, threshold_pct, population_id, population_rows, valid_label_rows, censored_unknown_rows, positive_count, selected_rows, TP, FP, FN, precision, recall, base_rate, recall_denominator_field, base_rate_denominator_field, denominator_definition and source-head provenance. Rates are exact decimal strings.

## 3. Audited count fixture (reused, not newly generated)
| Target | Population | Rows | Valid labels | Censored UNKNOWN | Positives | Selected | TP | FP | FN |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| +5% H+1 | RAW_DATE_ONLY | 265522 | 265361 | 161 | 24428 | 3000 | 693 | 2307 | 23735 |
| +5% H+1 | ELIGIBLE_UNIVERSE | 259326 | 259174 | 152 | 23307 | 3000 | 693 | 2307 | 22614 |
| +10% H+3 | RAW_DATE_ONLY | 265522 | UNKNOWN | UNKNOWN | 10916 | 3000 | 1265 | 1735 | 9651 |
| +10% H+3 | ELIGIBLE_UNIVERSE | 259326 | 259326 | 0 | 10209 | 3000 | 1265 | 1735 | 8944 |
| +20% H+5 | RAW_DATE_ONLY | 265522 | UNKNOWN | UNKNOWN | 2227 | 3000 | 563 | 2437 | 1664 |
| +20% H+5 | ELIGIBLE_UNIVERSE | 259326 | 259326 | 0 | 2083 | 3000 | 563 | 2437 | 1520 |

For raw H+3/H+5, valid-label and censor fields remain UNKNOWN until separately evidenced. Raw FN values are arithmetic complements raw positives − selected TP, labelled raw-population shadow counts, not fully matured/eligible-universe FN.

## 4. Denominator and metric definitions
- precision = TP / selected_rows.
- recall = TP / positive_count for the row's explicitly named population.
- eligible-universe base_rate = positive_count / valid_label_rows: H+1 23307/259174; H+3 10209/259326; H+5 2083/259326.
- legacy raw-date base_rate = raw positive_count / population_rows, preserving the original producer's definition for forensic comparability. It is not silently relabelled as a valid-label base rate; H+1 raw denominator includes 161 censored rows.
- If a denominator is UNKNOWN, its rate is UNKNOWN/null, never zero.
- Raw and eligible populations must never be merged into one aggregate or share an unlabeled denominator.

## 5. Required exact assertions before any future implementation
1. TP + FP = selected_rows for each target and population.
2. TP + FN = positive_count where FN is defined for that population.
3. 0 <= TP <= positive_count; 0 <= TP <= selected_rows.
4. valid_label_rows + censored_unknown_rows = population_rows whenever both are known.
5. eligible_rows <= raw_date_rows; raw_date_rows − eligible_rows = 6196.
6. Raw positives equal 24428, 10916, 2227; eligible positives equal 23307, 10209, 2083.
7. Decimal rates are calculated from integer numerator/denominator using Decimal, serialized as strings; CSV and JSON are generated from the same in-memory rows and parse back to exact equality.
8. Each rate carries numerator field, denominator field, population_id and denominator_definition.
9. A raw-date metric cannot pass eligible-universe parity; Part-85 state remains legacy raw reproduction 3/3 and eligible Recall/Base Rate parity 0/3 until a separately validated shadow is implemented and tested.
10. No UNKNOWN is coerced to zero or negative; no look-ahead, fabricated timestamp, synthetic row, forward-fill or guessed mapping.

## 6. Acceptance boundary
- Part-86 is documentation/specification only; no executable producer change.
- A future isolated implementation must use a distinct research branch and produce a new shadow sidecar only.
- Required QA: population isolation, denominator selection, exact Decimal calculation, integer conservation, UNKNOWN/censor handling and CSV/JSON round-trip parity.
- Required artifact audit: source-head identity, source/input SHA-256, output SHA-256, row counts, schema, report, QA and manifest read-back.
- Production fix, original JSON rewrite, V11.4 Forward-Label V2, workflow dispatch, PR merge and V11.3 G0 remain outside scope and require explicit user approval.

## 7. Decision
PART86_RESEARCH_ONLY_DUAL_POPULATION_PRODUCER_SHADOW_PROPOSAL_DOCUMENTED__NO_IMPLEMENTATION__NO_PRODUCTION_CHANGE

₹0 spend; free official sources only. Engine A–E, CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and Production Top-30 unchanged. UNKNOWN is neither PASS nor FAIL.
