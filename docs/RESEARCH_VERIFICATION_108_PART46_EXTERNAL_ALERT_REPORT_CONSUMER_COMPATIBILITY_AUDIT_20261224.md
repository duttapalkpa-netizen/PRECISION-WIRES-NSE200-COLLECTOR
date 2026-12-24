# PRECISION-WIRES V11.3 — Research Verification 108, Part-46
**Date:** 24-Dec-2026 (Asia/Kolkata)
**Priority:** 100/100 Impact
**Scope:** Read-only, research-only inventory and compatibility audit of downstream report/alert consumers and their metric/schema contracts.
**Decision:** PART46_STATIC_PRODUCER_CONTRACT_FINDINGS_RECORDED__DOWNSTREAM_CONSUMER_INVENTORY_INCOMPLETE__RUNTIME_COMPATIBILITY_AND_OUTPUT_PARITY_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md` from `main`; blob SHA-1 `2e97705ade56d8f0ba1cba3c86c46711b7291153`. Header says last reconciled 20-Dec-2026; therefore the header is stale relative to the 24-Dec work stream and cannot be treated as a complete record of Parts 32–45.
- Reused documented Part-30 producer audit and Part-31 isolated adapter evidence; no repeat data rebuild, artifact download, metric recount or workflow run.
- The requested Part-45 report/QA could not be located by repository code search on the default branch. This is NOT proof that the files do not exist on another branch or in the Library. Part-45 PASS is therefore not independently re-adjudicated here.
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`, public, default branch `main`. This audit was isolated on `research/part46-external-consumer-compat-audit`; no main-branch change.

## 2. Consumer and output inventory (evidence-bounded)
| Producer/output | Known downstream use/consumer | Contract observations | Status |
|---|---|---|---|
| `pipeline/walk_forward_backtest.py` → `walk_forward_predictions.csv` | Historical Top-30 signal-row reporting and audit | Prediction rows are selected-set rows; they are not the full eligible universe or unique-stock denominator. | PARTIAL |
| Same producer → `walk_forward_metrics.json` | Daily Unified Top-5 / Nightly Rotation Backtest research reports | Contains aggregate precision/recall/base-rate/lift and state performance; source computes universe positives from date-only `all_by_date`, not the canonical eligible universe. | FAIL / BLOCKED |
| Same producer → `walk_forward_universe_probabilities.csv` | Full-universe calibration / denominator reconciliation | Separate full-universe probability population exists; exact downstream consumer list and parity not fully inventoried. | PARTIAL |
| Same producer → `diagnostic_separation_672.csv`, `diagnostic_winner_separation.csv`, `behavioral_dna_library.json`, `missed_winner_lab.csv`, `feature_ablation_effects.csv` | Research diagnostics and behavioural reports | Output schemas and all downstream readers not exhaustively traced. | UNKNOWN |
| `latest_picks.csv`, `watchlist_ledger.csv`, `qa_report.json` | Daily Unified Top-5 alert and nightly reporting | Historical reports document use, but a complete current consumer/source call graph and schema version matrix were not established. | PARTIAL |
| Macro-Geo archive report | Macro-Geo P0 collector and downstream hard-gate path | Historical producer/consumer mismatch (`observed_session_requests` vs `weekday_requests`) and repair/test history exist; current end-to-end consumer acceptance was not proven in this audit. | BLOCKED |

## 3. Verified high-impact incompatibilities
1. **Denominator population mismatch (source-level):** current fetched `pipeline/walk_forward_backtest.py` blob SHA-1 `d085f7a2d35a88b4c4eaba65144a429a06961b09` writes `walk_forward_metrics.json` using `all_by_date=df[df["DATE"].isin(pd.to_datetime(cutoffs))]`. Precision uses `pred`; recall/base-rate universe counts use `all_by_date`. This does not apply the Part-31 canonical eligible-universe adapter. Part-30 already recorded the same defect; it remains OPEN and is not a new fix.
2. **No confidence interval contract in the audited metrics producer:** the visible metrics object includes point estimates and state aggregates, but no cutoff-cluster confidence interval fields. Existing Part-24 lesson PW-LSN-20261124-004 records this as a known gap.
3. **Unknown/censored handling and unique-symbol denominators:** the visible aggregate producer does not serialize a complete explicit consumer-facing denominator/exclusion contract for every output. Row-level UNKNOWN preservation exists in the separate Part-31 research adapter, but adapter integration and runtime acceptance remain NOT_DONE.
4. **Schema and key compatibility:** historical Macro-Geo consumer key mismatch was recorded as `observed_session_requests` vs `weekday_requests`; the prior lesson says a code patch was committed but regression/end-to-end acceptance was pending. No current end-to-end proof was obtained.
5. **Output parity:** prior retained evidence includes JSON/CSV count discrepancies (including H+5) and a known 613-vs-616 mismatch in another report path. These are not cleared by the static source read. Exact parity for all consumer-facing JSON/CSV/Markdown outputs remains UNKNOWN/NOT_ACCEPTED.

## 4. Acceptance matrix
- External consumer inventory completeness: **BLOCKED** — all repository and connected/external consumers were not exhaustively discoverable from the available read-only evidence.
- Per-consumer input schema/version and required-field map: **NOT_DONE**.
- Denominator / exclusions / UNKNOWN semantics: **BLOCKED** — not uniformly specified and enforced across every consumer.
- JSON/CSV/Markdown output parity: **NOT_RUN / UNKNOWN**.
- Current alert/report render compatibility: **NOT_RUN / UNKNOWN**.
- Bounded offline consumer contract tests: **NOT_RUN**; no fixture was invented and no test result is claimed.
- Existing known producer denominator defect: **FAIL / OPEN**.
- Production, selector, ranking and engine invariants: **UNCHANGED**.

## 5. Required next actions
1. Obtain a complete source-backed inventory of every report, alert, workflow artifact reader and external consumer; include repository path, exact ref/SHA, owner, trigger, input file, schema version and output destination.
2. Build a per-consumer contract matrix: required/optional fields, types, nullability, units, cutoff semantics, unique-key definition, denominator population, exclusion reasons and explicit UNKNOWN/censored handling.
3. Define one canonical eligible row ledger as the source for every JSON/CSV/Markdown metric. Keep selected-set precision separate from eligible-universe recall/base-rate; reconcile unique symbols and signal rows separately.
4. Create bounded network-free fixtures for missing keys, null/UNKNOWN values, zero denominators, duplicate keys, empty inputs, schema version drift, and output parity. Run only after all consumer contracts are enumerated and tests are isolated.
5. Require exact integer parity and SHA-256 manifest checks across every emitted representation before any consumer compatibility PASS.

## 6. Safety and invariants
- No workflow dispatch/rerun, data download, external alert send, PR merge, main-branch write, production modification or deployment.
- No NSE email/application or external contact.
- Spend: ₹0.
- No synthetic market observations, guessed mappings, fabricated timestamps, forward-fill or look-ahead.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR remain unchanged.
- This is a bounded audit report, not a claim that Part-46 compatibility acceptance or the overall research objective is complete.
