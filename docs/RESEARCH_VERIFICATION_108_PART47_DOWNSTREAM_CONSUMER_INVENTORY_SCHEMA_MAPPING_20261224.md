# PRECISION-WIRES V11.3 — Research Verification 108, Part-47
**Date:** 24-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 Impact  
**Scope:** Repository-backed downstream report/alert consumer inventory and input/output schema mapping. Read-only source audit; no runtime workflow execution.  
**Decision:** PART47_CORE_WATCHLIST_CONSUMER_CHAIN_MAPPED__SCHEMA_CONTRACTS_PARTIALLY_SPECIFIED__EXTERNAL_CONSUMERS_AND_END_TO_END_PARITY_UNKNOWN

## 1. Continuity preflight and branch provenance
- Re-read docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md on main; blob SHA-1 2e97705ade56d8f0ba1cba3c86c46711b7291153. Its latest appended research section is Part-31 (24-Dec); it does not contain Parts 32–46 from the active conversation stream. This discrepancy is retained as a continuity synchronization blocker; no missing entries were invented.
- Read back Part-46 report on research/part46-external-consumer-compat-audit, blob SHA-1 6de79693c3248375e825a2bb0023bf234c6f5937.
- Main tree commit e39e5026f4ace578cac128bef335536722b5ae1a: 1,454 tracked files, 52 workflow YAML files, tree not truncated.
- Audit branch audit/prospective-selector-tracking tree d063905d27fa186135d45320723b5713499ae401: 154 tracked files; contains the active watchlist workflow, selector, tracker, tests and existing watchlist ledger.
- Created this report on isolated branch research/part47-downstream-consumer-inventory, based on Part-46 research branch. No main branch changes.

## 2. Repository-level consumer inventory

| ID | Consumer / producer component | Exact input contract (observed) | Output contract (observed) | Status |
|---|---|---|---|---|
| C01 | .github/workflows/prospective_watchlist_tracking.yml on audit branch (blob 2b841ac3939503ae726de5b694d956ee4f0e0f06) | Permission-gated NSE history, official security master/session spine, processed dataset, quarterly/news/macro source products; then executes QA, walk-forward, selector, tracker. | Artifact prospective-watchlist-audit; paths enumerated in §3. | MAPPED; execution deliberately NOT_RUN |
| C02 | qa/validate_dataset.py main (blob 35bc5d1961fe726ccb005751f4de1ce4d3b20ae5) | Raw data/raw/sec_bhavdata_full_*.csv, sessions.txt, processed nse_eq_200_sessions.csv; checks required OHLC/volume/delivery fields. | data/qa/qa_report.json: status, raw_files, sessions, processed_dates, symbols, delivery coverage %, final-selection readiness booleans, issues[]. | MAPPED; known semantic-session gap remains |
| C03 | pipeline/walk_forward_backtest.py main (blob d085f7a2d35a88b4c4eaba65144a429a06961b09) | data/processed/nse_eq_200_sessions.csv; requires market feature columns incl SYMBOL, DATE, OHLC, TTL_TRD_QNTY, DELIV_PER. | walk_forward_predictions.csv, walk_forward_metrics.json, walk_forward_universe_probabilities.csv, behavioral_dna_library.json, diagnostic_separation_672.csv, diagnostic_winner_separation.csv, missed_winner_lab.csv, feature_ablation_effects.csv. | MAPPED; denominator producer defect OPEN |
| C04 | pipeline/live_prospective_selector.py audit branch (blob 6d6cb56b80f4fca3abc984b7ed7c6c75ebbf89d0) | Processed NSE panel; features derived through walk-forward engine; history depth >=20; training labels only if full forward horizon ends before cutoff. | outputs/prospective/latest_picks.csv: CUT_OFF, SYMBOL, SELECTOR, WATCH_RANK, BASE_RANK, SELECTION_SCORE_VALUE. Two selectors; 10 rows maximum, duplicate key CUT_OFF+SYMBOL+SELECTOR forbidden. | MAPPED; output is label-free, not a final actionable alert |
| C05 | prospective_watchlist_tracker.py audit branch (blob d211c32d2781c3523a78d5c8b53faa1993c5a0a8) | Picks CSV above; processed prices DATE/SYMBOL/CLOSE_PRICE/HIGH_PRICE; official NSE session CSV + provenance manifest. | outputs/prospective/watchlist_ledger.csv; key CUT_OFF+SYMBOL+SELECTOR; stores rank/score/source SHA-256, T1/T3/T5 highs, H1/H3/H5 hit flags, maturity booleans and horizon-end dates. | MAPPED; strict calendar gate present |
| C06 | pipeline/hidden_winner_watchlist.py audit branch (blob 13b2e3df3630602fc47828fcdee61c675c382cde) | outputs/backtest/walk_forward_universe_probabilities.csv; required CUT_OFF, SYMBOL, RANKING_SCORE, FUT3_HIGH_PCT, FUT5_HIGH_PCT. | hidden_winner_watchlist_daily.csv, hidden_winner_watchlist_historical_picks.csv, hidden_winner_watchlist_latest.csv, hidden_winner_watchlist_summary.json. | MAPPED; diagnostic output not production selector |
| C07 | pipeline/watchlist_selector_experiment.py audit branch (blob 6711e7fe6bac90c6e9865ad3cff6d64138256c1d) | Walk-forward universe probabilities and target labels; historical cutoffs split into development and exploratory periods. | watchlist_selector_experiment_historical.csv, watchlist_selector_experiment_daily.csv, watchlist_selector_experiment_latest.csv, watchlist_selector_experiment_summary.json. | MAPPED; exploratory, not confirmatory |
| C08 | pipeline/final_selection.py main (blob 8bf216c866030d92f8066e9183c9636880577910) | outputs/finalists/v11_3_risk_adjusted.csv; QA report delivery_ready_for_final_selection; outputs/diagnostics/diagnostics_672.csv; live intraday CSV with SYMBOL/TIMESTAMP/CLOSE/DAY_VWAP/DAY_RVOL/ORB_HIGH_15; live_1m_status.json. | ranked_candidates_all.csv, provisional_top30.csv, provisional_top10.csv, provisional_top3.csv, final_selection_status.json; output is explicitly provisional if any blocker exists. | MAPPED; no direct alert delivery found |
| C09 | research/part57_metric_contract.py; research/part58_metric_population_contract.py; research/part59_shadow_metrics.py | Explicit row-level populations with CUT_OFF+SYMBOL, target outcomes, selected subset, canonical eligible set; Part-57 aggregate integer contract. | Metric rows and CSV/JSON pair (Part-57), eligible-population metric rows (Part-58), raw-vs-eligible shadow comparison (Part-59). | MAPPED; not integrated into original producer |
| C10 | docs/DAILY_UNIFIED_TOP5_*; docs/NIGHTLY_ROTATION_BACKTEST_* | Historical workflow artifacts, QA outputs, selector rows and independently reconciled metrics, as described in dated report documents. | Dated Markdown research reports in docs/; no executable report-renderer/notification sender was identified in inspected tracked paths. | HUMAN/RESEARCH REPORT PATH; runtime automation UNKNOWN |

## 3. Audit workflow artifact surface
The audit-branch workflow explicitly uploads these consumer-facing families:
- QA and source provenance: qa_report.json, raw NSE files, sessions.txt, acquisition diagnostics/manifest, acquisition manifest validation, official security master + manifest, official NSE trading sessions + manifest.
- Prospective: calendar_aware_tracker_status.json, watchlist_ledger.csv, latest_picks.csv, reproducibility report.
- Historical selector: walk-forward metrics, selector experiment summary, paired 20-cutoff report/daily CSV, Sep-16 anchor report/daily CSV, multiwindow report/daily CSV, strict-30 report/daily CSV, target-5 H+1 report/daily/picks CSV.
- News and catalyst: stock-news collection report, 24h join readiness, raw events/coverage, cutoff join, quarterly disclosures/raw responses/validation/metrics/features/event study/research report/filing extraction report/target5 catalyst join and report.
- Macro-Geo: hard-gate report, P0 repair report, P0 collection manifest, source coverage JSON/CSV, event-study report/summary/windows, external Brent/USD-INR/FPI-DII/corporate-event input CSVs.
The workflow declares if-no-files-found: warn; therefore an artifact upload step can succeed while optional/missing paths are absent. Artifact existence alone does not establish that every report exists.

## 4. Schema contract and critical compatibility findings
1. Workflow branch drift is material. Main workflow blob 01c738873881e49a2701e5c2d0417cb37cf44d40 has a push trigger, a 120-minute timeout, two checkouts (main permission gate then audit branch) and a narrower artifact list. Audit-branch workflow blob 2b841ac3939503ae726de5b694d956ee4f0e0f06 has no push trigger, 10-minute timeout, one audit-branch checkout, more explicit provenance and Macro-Geo hard-gate steps, and a much wider artifact list. Treat the audit branch workflow as the scoped execution definition; do not assume main workflow has equivalent behavior.
2. Alert schema is not a trade schema. latest_picks.csv contains six ranking/identity fields only. It does not contain official quote timestamp, executable entry, stop, liquidity/circuit/surveillance status, catalyst provenance or calibrated probability contract. It must remain a research watchlist, not a released trade instruction.
3. Ledger schema is calendar-aware but not fully self-describing. The key and maturity fields are present; no schema_version field is emitted. The source hash links back to the pick file. Outcome rows with incomplete expected sessions remain not matured; UNKNOWN must not be coerced to miss.
4. Walk-forward metrics schema has denominator incompatibility. Main producer uses selected pred for precision but raw date-only all_by_date for recall/base-rate. Part-30/31 audits have already recorded the eligible-universe mismatch and canonical adapter; do not duplicate or claim repair. Part-57/58/59 adapter code is not imported by this producer.
5. Final Selection schema differs from live prospective selector. It expects v11_3_risk_adjusted.csv plus separate QA/diagnostic/intraday status inputs. It emits provisional rank CSVs and status JSON; no evidence that these are joined into the daily watchlist output or external alert sender.
6. No external delivery consumer established. Repository code search for webhook, SMTP/email, Telegram, Slack, Discord and outbound requests.post returned no relevant application sender. This is bounded repository evidence only; connected apps, GitHub notification settings, external consumers and user devices are outside the repo and remain UNKNOWN.
7. No versioned schema registry found in audited paths. Field sets are encoded in producer/consumer source, so contract drift is not centrally machine-enforced.

## 5. Compatibility matrix
| Contract | Result | Reason |
|---|---|---|
| Main vs audit workflow artifact/path compatibility | FAIL / DRIFT | Different triggers, timeout, steps and artifact lists |
| latest_picks → tracker required-column compatibility | STATIC PASS | Required six fields align with tracker reads; no runtime invocation |
| tracker session-spine / manifest contract | STATIC PASS | Required provenance, official NSE domain, SHA-256, unique ordered DATE enforced |
| tracker maturity / UNKNOWN semantics | STATIC PASS WITH LIMIT | Missing expected horizon sessions remain not matured; schema has booleans/nulls but no explicit schema_version |
| walk-forward metrics → eligible metric adapter | FAIL / NOT_INTEGRATED | Original producer still uses raw date-only denominator |
| hidden-winner / experiment readers → walk-forward universe output | STATIC PARTIAL | Required fields align; runtime/edge-case parity not executed |
| final_selection → risk-adjusted/QA/672/live inputs | STATIC PARTIAL | Field gates mapped; upstream producer chain and runtime join not proven |
| artifact completeness | UNKNOWN | upload uses warn for missing files; no current artifact run inspected |
| external consumer / delivery parity | UNKNOWN | no sender or external consumer contract found in repository search |
| JSON/CSV/Markdown exact parity | NOT_RUN | No fresh fixture or end-to-end rendering run |

## 6. Acceptance boundaries and next mandatory task
- Part-47 inventory of the core tracked watchlist/report chain is complete to the extent evidenced by main + audit branch trees and fetched source blobs.
- The repository-wide external consumer inventory is not complete: consumers outside GitHub, connected apps and manually authored Markdown reporting cannot be proven from repository code.
- Next task: Part-48 bounded network-free schema-contract regression tests for the static PASS contracts (latest_picks→tracker, tracker calendar/maturity semantics, hidden-winner and experiment reader required fields). Do not include producer denominator integration, external sending, workflow execution or production promotion in this test scope.
- Before tests can be accepted, use isolated temporary fixtures only; no market data rows, no NSE retrieval, no workflow dispatch. Any test requiring real source files or a live external consumer must remain NOT_RUN/UNKNOWN.

## 7. Safety and invariants
- No workflow dispatch, NSE download, external alert send, PR merge, main-branch write, production modification or deployment.
- ₹0 spend; no paid API or external request.
- No fabricated observations, timestamps, mappings, forward-fill or look-ahead.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged.
