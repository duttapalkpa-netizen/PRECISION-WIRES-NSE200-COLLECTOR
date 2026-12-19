# PRECISION-WIRES Research Verification 106 — Part-87
Date: 19-Dec-2026 (Asia/Kolkata)
Title: Fixed Rolling Backtest & Continuous Improvement Rule
Scope: Research-only protocol specification and readiness gate. No model training, backtest execution, producer change, workflow dispatch, merge or production integration.

## 1. Mandatory continuity preflight and reuse
- Re-read main-branch Master Continuity Ledger through Part-85, Part-85 report/QA/manifest, Part-86 producer-shadow proposal/QA/manifest, and the exact Run #553 source-head evidence.
- Reuse Run #553 / artifact #17138800063 / run #50098090645 and immutable source hashes; do not reacquire or rebuild the 200-session archive, processed panel, Engine A–E or CORE-672.
- Part-85 established raw-date-only 265,522 rows vs eligible-universe 259,326 rows (6,196 exclusions); legacy JSON Recall/Base Rate match raw population 3/3, but eligible-universe parity is 0/3. Part-86 is specification only; its runtime shadow output and regression tests remain unexecuted.
- Main ledger still records the NSE session-spine issue: 200 requested date labels contain only 188 unique observed DATE1 sessions and 12 holiday duplicates. Therefore the historical rolling backtest is NOT_READY / NOT_ACCEPTED.

## 2. Fixed Rolling Backtest rule (frozen protocol)
A. Fixed dataset and calendar
1. Freeze one canonical, immutable dataset vintage with at least 200 distinct, verified NSE trading sessions. Every row's internal DATE1 must equal its requested/manifest session; holiday/weekend duplicates are rejected.
2. Freeze a dated point-in-time eligible-universe membership snapshot and symbol/ISIN identity map for each cutoff. No present-day membership backfill, survivorship substitution or inferred identity.
3. Freeze raw-file manifest, source URLs, retrieval/publication/vintage timestamps, row counts, schema versions and SHA-256 before computing outcomes.
4. A cutoff is valid only with the required 20 prior verified sessions and all relevant future sessions available. H+1/H+3/H+5 outcomes must be fully matured; censored observations remain UNKNOWN and are excluded from positive/negative denominators, never coerced to zero.

B. Rolling schedule and no-look-ahead
1. Use a pre-registered ordered set of 100 consecutive eligible cutoff sessions, fixed once the accepted session spine exists. Do not slide, replace or cherry-pick cutoffs after seeing results.
2. At each cutoff T, train/calibrate only on records whose labels were fully matured and whose source vintage was available by T. Apply the frozen selector/model to T's eligible universe; store predictions, scores, ranks, feature snapshot and hashes.
3. Keep each cutoff's predictions immutable. Future outcome labels are joined only after the relevant horizon matures. No same-cutoff or future data may enter features, thresholds, ranking, membership or calibration.
4. Report H+1, H+3 and H+5 separately. Do not mix horizons or treat H+5 as mature merely because H+1 is mature.
5. Targets are +2%, +5%, +10%, +15% and +20%; report target/horizon combinations separately. A target hit is a high/low touch statistic, not proof of executable profit.

C. Required metric contract
For each target × horizon × cutoff × population_id:
- Record population_rows, valid_label_rows, censored_unknown_rows, positive_count, selected_rows, TP, FP, FN, TN where defined, precision, recall, base_rate, hit-rate, missed-winner count and denominator field names.
- Publish RAW_DATE_ONLY and ELIGIBLE_UNIVERSE separately; eligible-universe metrics are the selection-performance population. Never combine their numerators or denominators.
- Enforce TP+FP=selected_rows; TP+FN=positive_count; valid_label_rows+censored_unknown_rows=population_rows when all terms are known; 0<=TP<=min(selected_rows,positive_count).
- Calculate rates from integer numerators/denominators using Decimal; emit decimal strings; generate JSON and CSV from one immutable table and require exact parse-back equality.
- UNKNOWN/censored stays UNKNOWN. If a denominator is unknown or zero, the rate is null/UNKNOWN, not zero.
- Report sample size and uncertainty intervals; show per-cutoff and pooled values, and do not pool across incomparable populations or vintages.

D. Fixed baselines and cost-aware separation
- Preserve the exact historical baseline and the frozen candidate selector as separate tracks. Do not tune the selector on the evaluation cutoffs.
- Report gross target-touch outcomes separately from cost-aware replay. Net trade P&L requires explicit approved entry, exit, stop, slippage, fees, taxes, circuit/limit and fill assumptions; absent those, executable profitability is UNKNOWN.
- Keep precision, recall, base rate, false positives, false negatives, missed winners and sample size visible for each target/horizon. No single aggregate score may hide a failed target.

## 3. Continuous Improvement Rule
1. After each fully matured rolling batch, run a deterministic error audit: false positives, false negatives/missed movers, censored cases, source gaps, sector/market regime, liquidity and identity failures.
2. Prioritize only evidence-backed issues scored 60–100/100 for expected impact on 2%–20% mover identification. Defer 1–40 items unless needed to close a material risk or evidence gap; score 41–59 for review, not automatic implementation.
3. Every proposed change gets a hypothesis, affected metric/target/horizon, baseline, sample size, expected direction, risk, source evidence and rollback criterion.
4. Evaluate one change at a time in a new research-only branch against the same frozen cutoffs and baseline. Keep an untouched control; never overwrite prior outputs.
5. Promote a research change only if pre-registered acceptance criteria pass on matured, leakage-free data and no critical target/horizon regresses beyond its stated tolerance. Otherwise reject or keep UNKNOWN.
6. Do not tune thresholds on the same evaluation set used to claim improvement. Any later holdout must be separately frozen before testing.
7. Keep an append-only improvement log with issue ID, impact score, evidence, code/commit SHA, dataset and manifest SHA-256, cutoff range, run/artifact IDs, metric deltas, QA, decision and next action.

## 4. Readiness / acceptance gates
- G1 session spine: >=200 distinct verified NSE sessions; DATE1=requested date; no duplicate holiday substitutions. CURRENT: BLOCKED (188 unique observed sessions in the audited 200-date archive).
- G2 point-in-time universe and identity: dated membership and ISIN continuity per cutoff. CURRENT: NOT_ESTABLISHED for this proposed run.
- G3 source vintage/provenance: immutable raw files, source terms, timestamp semantics and hashes. CURRENT: PARTIAL / NOT_ACCEPTED for a fresh rolling run.
- G4 label maturity: all selected cutoff/target/horizon labels mature; censor mask explicit. CURRENT: NOT_READY for a new full fixed rolling run.
- G5 population parity: Part-86 shadow sidecar implemented and tested; raw and eligible populations separately named; exact integer/Decimal and CSV/JSON parity. CURRENT: PROPOSAL_ONLY.
- G6 leakage audit: training labels mature before each cutoff; no future source vintage or membership leakage. CURRENT: NOT_RUN.
- G7 metric acceptance: all required target/horizon/population denominators reconcile; uncertainty and sample sizes present. CURRENT: NOT_RUN.
- G8 cost-aware replay: assumptions explicitly approved and reconciled. CURRENT: NOT_AUTHORIZED / NOT_RUN.
- G9 reproducibility: report, QA, manifest, code/data hashes, run/job/artifact IDs and independent read-back. CURRENT: NOT_RUN for Part-87 protocol execution.

A backtest may be labelled VALIDATED only when all applicable gates pass. A successful workflow, parser test, artifact upload, or partial metric check cannot substitute for full acceptance. Until then, no prospective 2%–20% mover accuracy or profitability claim is permitted.

## 5. Part-87 result
- Fixed Rolling Backtest & Continuous Improvement Rule: SPECIFIED (research-only).
- Actual rolling backtest execution: NOT_RUN; correctly blocked by session-spine and producer-population gates.
- Part-86 runtime shadow implementation: NOT_DONE.
- No workflow dispatched, no new NSE acquisition, no production change, no merge and no Engine A–E/CORE-672 rebuild.
- Spend: ₹0; free official sources only.

Decision: PART87_FIXED_ROLLING_BACKTEST_AND_CONTINUOUS_IMPROVEMENT_PROTOCOL_SPECIFIED__EXECUTION_BLOCKED_PENDING_SESSION_SPINE_PIT_UNIVERSE_AND_PART86_SHADOW_QA__NO_PRODUCTION_CHANGE
