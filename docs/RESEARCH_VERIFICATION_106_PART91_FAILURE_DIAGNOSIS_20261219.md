# Research Verification 106 — Part-91: Failure Diagnosis & Research Feedback Loop
Date: 2026-12-19 (Asia/Kolkata)
Base: Part-90 branch; research-only; no production changes.

## Objective
Convert observed backtest/audit failures into explicit research controls and prioritized experiments for evidence-backed NSE +2% to +20% mover detection. This is a diagnostic and remediation plan, not a claim that selector performance has improved.

## Evidence reviewed
- Part-90 January-2026 Week-1 workbook target-touch report and its stated limitations.
- Continuity ledger entries for Parts 63–90, especially session-spine, nightly backtest, Run #553 denominator, dual-population shadow, fixed rolling protocol and source-vintage requirements.
- Prior accepted/partial artifacts are retained; no Engine A–E or CORE-672 rebuild.

## Failure register (root cause, impact, research use)

### F-01 — Session-spine semantic corruption [Impact 100/100; OPEN/BLOCKING]
Evidence: the prior 200-date archive contained only 188 distinct embedded DATE1 values; 12 holiday labels repeated the prior valid session. Collector/QA accepted requested-date counts without enforcing requested date = embedded DATE1 and distinct observed-session count.
Risk: rolling windows, warm-up lengths and H+1/H+3/H+5 maturity can be shifted or falsely counted; labels and training/evaluation cutoffs can leak across dates.
Research use: apply an offline date-semantic gate to every retained dataset: unique DATE1 count, requested-date/DATE1 equality, official holiday exclusion, duplicate-key checks and chronological session index. Quarantine affected labels and never count a repeated holiday file as a session.
Acceptance: >=200 distinct verified sessions; every requested session maps to one matching embedded DATE1; no holiday duplicate; forward horizons calculated on the corrected observed-session spine. Do not claim the gate passes until raw evidence supports it.

### F-02 — Population/denominator mismatch [Impact 100/100; OPEN]
Evidence: Run #553 raw date-only cohort 265,522 vs exported eligible cohort 259,326 (6,196 excluded). Legacy JSON Recall/Base Rate reproduce from raw population 3/3, but eligible-universe parity is 0/3. Part-88 exact-Decimal and CSV/JSON sidecar checks passed, but the legacy JSON remains quarantined for eligible-universe reporting.
Risk: precision/recall/base-rate claims can be overstated or inconsistent when numerator and denominator populations differ.
Research use: every metric table must carry explicit population_id, universe definition, cutoff, denominator count and exclusions. Publish RAW_DATE_ONLY and ELIGIBLE_UNIVERSE side-by-side; enforce TP+FP=selected, TP+FN=eligible positives, and exact Decimal CSV/JSON parity.
Acceptance: no unlabeled aggregate metric; eligible metrics must reconcile from the eligible population; retain raw metrics only as separately labelled diagnostics.

### F-03 — PIT universe and identity gaps [Impact 100/100; OPEN]
Evidence: prior PIT audit recorded 2,767/2,803 matches with 36 identities unresolved; Part-90 January workbook does not establish PIT membership/ISIN continuity and used symbol-only matching.
Risk: survivorship bias, false symbol joins, missed delisted/renamed securities and wrong issuer mapping.
Research use: freeze per-cutoff security master and eligibility membership; join by ISIN plus effective dates, with symbol only as a validated alias. Put unresolved 36 and any new unmatched identities in an explicit quarantine table.
Acceptance: all included records have cutoff-valid membership and identity; unresolved identities excluded from eligible metrics and reported as UNKNOWN/excluded, never silently mapped.

### F-04 — Forward-label maturity and look-ahead leakage [Impact 100/100; OPEN]
Evidence: prior nightly review found contaminated session labels; maturity-date correction was required; H+3/H+5 partitions and forward-label-v2 leakage remain unresolved. Part-90 only confirms sufficient rows in workbook, not frozen PIT labels.
Risk: target outcomes may be attached to wrong sessions or information available after cutoff may enter features/selection.
Research use: build labels strictly from the corrected session spine; record cutoff, entry reference, horizon end session and maturity flag. Freeze features/candidates before each cutoff; assert all feature timestamps <= cutoff and outcome timestamps > cutoff.
Acceptance: H+1/H+3/H+5 independently matured, no overlap leakage across train/evaluation boundaries, and per-row audit trail. Unmatured observations remain UNKNOWN/censored.

### F-05 — Source-vintage/provenance incompleteness [Impact 90/100; OPEN]
Evidence: Part-90 workbook README describes merged sources but has no per-session original NSE URL/retrieval receipt/vintage; raw original daily files and their exact retrieval evidence are not attached to each calculated row.
Risk: cannot establish what data was available at the historical decision time; revisions or merged-file transformations may contaminate a point-in-time test.
Research use: retain raw official originals, exact URL, retrieval timestamp, filename date, embedded DATE1, schema, row counts and SHA-256 in immutable per-file manifest. Distinguish observation date from publication/retrieval date.
Acceptance: every evaluation input traces to an admitted official source/version; missing provenance blocks formal selector acceptance.

### F-06 — Gross target-touch is not executable performance [Impact 90/100; OPEN]
Evidence: Part-90 measures cutoff CLOSE to subsequent HIGH touch only; no entry timing, fees, slippage, liquidity, circuits, stop ordering or corporate-action adjustment.
Risk: gross touch rate may overstate realizable wins and cannot be called strategy profitability.
Research use: keep gross touch as a descriptive label only. A separately authorized research replay must define entry, stop, exit, costs, liquidity and circuit handling before calculating net outcomes. Never infer an executable fill from a daily high.
Acceptance: gross and cost-aware metrics shown separately; executable win rate remains UNKNOWN until fill assumptions/data and replay are validated.

### F-07 — Selector attribution absent in Part-90 [Impact 100/100; OPEN]
Evidence: no frozen PRECISION-WIRES candidate list/predictions for January cutoffs; all-EQ pooled baseline is not selected-signal precision/recall.
Risk: cannot tell whether the scanner found the movers, missed them, or selected false positives.
Research use: recover contemporaneous frozen candidate/prediction exports and exact selector version/config for each cutoff. Join only after F-01 through F-05 pass. Build a missed-mover table (eligible movers not selected) and selected-hit table by target/horizon.
Acceptance: pre-cutoff immutable prediction list and matching eligible universe; report TP/FP/FN/TN and precision/recall by +2/+5/+10/+15/+20 and H+1/H+3/H+5.

### F-08 — H+5 JSON/CSV discrepancy [Impact 90/100; OPEN/HISTORICAL]
Evidence: prior nightly review recorded 619 JSON-implied vs 622 CSV H+5 hits. Part-88 later validated exact Decimal parity for its Run #553 sidecar, but this does not automatically resolve the older artifact discrepancy.
Risk: inconsistent reporting and possible parser/aggregation defect.
Research use: isolate the exact historical artifact and recompute from row-level keys using one canonical integer count and Decimal rate; preserve source outputs and compare field-by-field.
Acceptance: exact row-key and count parity; otherwise quarantine affected H+5 aggregate. Do not generalize Part-88 PASS to unrelated artifacts.

## Priority order (High-Impact-First)
1. 100/100: Corrected session-spine and date-semantic audit on retained raw files.
2. 100/100: Eligible-population metric reconciliation and dual-population reporting contract.
3. 100/100: PIT universe/ISIN resolution, including the 36 unresolved historical identities.
4. 100/100: Forward-label maturity and no-look-ahead audit.
5. 100/100: Recover frozen selector predictions to enable missed-mover/selected-hit attribution.
6. 90/100: Per-session official source-vintage manifest completeness.
7. 90/100: H+5 historical artifact discrepancy re-audit.
8. 90/100: Separately scoped cost-aware replay only after entry/exit assumptions are approved.

## What is learned for 2%–20% mover research
- The Part-90 market-wide baseline shows target touches become more frequent as the horizon expands, but it does not measure scanner skill.
- The current evidence cannot yet distinguish scanner misses from universe/label/provenance defects. Therefore improve measurement integrity before changing any signal weights or filters.
- Once gates pass, stratify missed movers and selected hits by target/horizon, sector, liquidity, volatility/relative strength, catalyst class and engine attribution using only frozen pre-cutoff features. Any proposed filter change must be tested on a separate holdout, not tuned on the evaluation window.
- Do not change the production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 or Engines A–E.

## Part-91 decision
FAILURE_REGISTER_CREATED__ROOT_CAUSE_AND_RESEARCH_CONTROLS_SPECIFIED__NO_SELECTOR_PERFORMANCE_UPLIFT_CLAIM__NO_PRODUCTION_CHANGE.
UNKNOWN remains neither PASS nor FAIL. ₹0; official/free sources only; no synthetic data, fabricated timestamps, paid APIs, external contact, workflow dispatch, merge or production integration.
