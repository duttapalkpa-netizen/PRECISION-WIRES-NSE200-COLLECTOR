# Nightly Rotation Backtest & Research Performance Review — 11-Dec-2026

## Execution status
**PARTIAL / BLOCKED — no new validation PASS.** Bounded evidence/continuity review only. No 120-minute workflow was dispatched; no NSE scraping/download, GCR work, production admission, or selector change was performed.

## Ultimate 2% / 5% / 10% / 15% / 20% Stock-Capture Alert
No independently reconciled, fully matured 11-Dec full-universe outcome panel or current morning alert cohort was located in the inspected sources. Verified hit counts, misses, eligible denominators, rates and signal-row counts are UNKNOWN / BLOCKED for +2/+5/+10/+15/+20. Intraday high-touch, close-to-close and executable outcomes are separately UNKNOWN. Historical diagnostics 5% H+1 653/2,991, 10% H+3 458/2,975 and 20% H+5 164/2,966 remain NOT VALIDATED because of known session/label/denominator defects. The previously noted 7-symbol shadow cohort (2% H+1 high-touch 4/7) is not promoted to current or historical validated performance.

## Preflight and continuity evidence
- Read docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md (pre-update blob SHA edf6fe3a82c65a67aca234f9038dd256ed146bb6).
- Reused 11-Dec RV105 Part-1 and duplicate-work audit entries. No repeated 20-Nov membership search, 56×12 contract inspection, 200-session replay, or prior PASS retest was performed.
- Read docs/FAILURE_LESSONS_LEARNED_20261125.md (blob SHA c4d2b14624505b7711b6147a71467995128b77ef) and docs/MISSED_WINNER_DISCOVERY_AND_RESEARCH_INTEGRATION_20261125.md (blob SHA 27dfc41312fe1126a3a6c8f2fd1411b12c02317f).
- Library search found the master archive and older NSE data, but did not surface a dated 11-Dec morning Top-5 report, 10-Dec nightly report, or new 11-Dec outcome/decision-ledger artifact. The /NSE folder's listed merged bhavcopy is dated 06-Oct-2026; stale for today's close.
- Dated 20-Nov active/eligible membership snapshot remains NOT_FOUND_IN_SEARCHED_SCOPE / UNKNOWN; it is not replaced by current security master or bhavcopy rows.
- Available GitHub connector actions exposed commit-associated workflow-run lookup and run-artifact lookup, but not repository-wide latest scheduled-run enumeration. No current scheduled run ID, artifact ID, logs or artifact SHA-256 could be independently verified. No run is claimed.
- No independent denominator reconciliation or fresh official EOD source receipt was available. Do not infer a zero-mover day.

## Three separate scorecards
| Track | Status | Result |
|---|---|---|
| V11.4 Historical Behavioural Selector | NOT VALIDATED / BLOCKED | Precision, recall, F1, target-hit rate, false positives, missed winners, CIs and target-specific denominators UNKNOWN. Known defects: 200 date labels vs 188 unique valid sessions; holiday duplicates and forward-label/maturity/denominator defects. |
| V11.3 Cost-aware Trade Replay | UNKNOWN / NOT_AUTHORIZED | No user-approved complete execution assumptions plus independently reconciled replay output. Net return, win rate, expectancy, costs, profit factor and drawdown not calculated. |
| GCR | PAUSED / BLOCKED (user-directed 10-Dec) | No GCR work performed. Preserve existing PASS artifacts, 63-country cohort/matrix, hashes and commits unchanged. Reopen only after both dated Codelco-specific primary transaction/allocation evidence or official traceable shipment ID, and closure of C508 raw-market-data acceptance gaps. |

## Morning cohort outcomes and comparable-day changes
- Exact 11-Dec morning alert symbols/cutoffs were not available in inspected Library/GitHub records; symbol-level 2/5/10/15/20 scenarios, adverse excursion, maturity and exclusions cannot be reconciled. BLOCKED, not failed or successful.
- Fixed-baseline vs rolling-window comparison NOT COMPUTABLE; no comparable reconciled sample/methodology with current vintage. No percentage-point or sample-size change claimed.
- H+3 State calibration remains UNKNOWN; last documented sample was 24 fully matured observations, below the fixed minimum of 50. Threshold unchanged.

## Best 3 Stocks per Target
Historical winners: +2/+5/+10/+15/+20 all UNKNOWN / NOT VALIDATED; no same-universe matured reconciled rankable panel.
Prospective candidates: no defensible timestamped 11-Dec full-NSE candidate snapshot/decision trace was available. No ranked names issued; do not substitute stale or guessed symbols. The 08:45 report itself was not found in the searched Library scope.

## Full-universe winner and missed-winner audit
- NSE EQ 11-Dec full-universe mover register BLOCKED: no 11-Dec official EOD raw payload/receipt, complete eligible-universe membership snapshot, or reconciled security/ISIN map in inspected evidence.
- False positives UNKNOWN; morning cohort unavailable and horizons not reconciled.
- Missed winners UNKNOWN; no complete point-in-time inclusion/exclusion ledger joined to independently verified outcomes.
- Filter/CORE-672/engine attribution UNKNOWN absent per-symbol cutoff decision trace. No filter is blamed.
- Catalyst chronology, corporate-action adjustment, surveillance, liquidity, delivery and high/close paths were not reconstructed. No cause inferred from post-move information.

## Prior lessons actively applied
| Lesson / control | Application | Result | Blocker / next action |
|---|---|---|---|
| PW-LSN-20261125-001 | Refused maturity flags without exact official session dates and OUTCOME_LAST_DATE | NOT_RUN / BLOCKED | Calendar-aware tracker regression requires dated source rows |
| PW-LSN-20261123-001 | Did not reuse date-row ordering as exchange-session order | NOT_RUN / BLOCKED | Official session spine and EOD receipt absent |
| PW-LSN-20261124-002 | Stale Oct-06 file not treated as current Dec-11 data | Applied; no performance PASS | Current dated official raw EOD payload required |
| PW-LSN-20261124-004 | No rates/CI without reconciled unique-symbol denominator | Applied; UNKNOWN | Full eligible membership + per-symbol outcomes required |
| PW-LSN-20261124-005 | No artifact acceptance without source/vintage/hash receipt | Applied; BLOCKED | New immutable receipt/manifest required |
| PW-LSN-20261124-003 | Kept high-touch, close and executable outcomes separate | Applied; UNKNOWN | Exact intraday/close and executable replay evidence absent |

## Highest-value next actions (bounded, observation-only)
1. Recover dated official NSE inputs. Acceptance: 11-Dec EQ EOD payload bytes, official source URL, retrieval timestamp/timezone, SHA-256, schema, row-level QA, plus dated eligible-security membership and symbol/ISIN reconciliation. Expected: nse_20261211_source_receipt.json + manifest. Blocker: no current payload/receipt in inspected scope.
2. Build one-cutoff point-in-time decision audit only after input gate passes. Acceptance: exactly one row per eligible symbol/cutoff, explicit inclusion/exclusion, selector decision/per-filter states, rank, source timestamps and code/config hashes; zero-row case emits BLOCKED_UNKNOWN. Expected: point_in_time_decision_ledger_audit.json. Blocker: membership snapshot and decision trace absent.
3. Run calendar-aware matured outcome reconciliation only after #1/#2. Acceptance: exact official H+1/H+3/H+5 sessions, OUTCOME_LAST_DATE, unique-symbol vs signal-row denominator parity, separate high/close/executable fields, independent hash read-back. Expected: calendar_aware_tracker_regression.json, universe_missed_winner_reconciliation.json, missed_winner_root_cause_audit.json. Blocker: inputs and matured horizon data absent.

## Scope additions justified by evidence
No new research subject added. Only documented gaps remain: dated eligible-universe membership, point-in-time decision ledger, official session/maturity spine, current official EOD source receipt, and denominator/label reconciliation.

## Daily Lessons-Learned & Research Integration Loop
- No new immutable lesson ID created: exact stock-level failure/miss evidence unavailable, so a symbol-specific lesson would be speculative.
- Existing lessons carried forward; no duplicate lesson created.
- No new research note added; membership, session/maturity, source-provenance and decision-ledger gaps remain open and already documented.
- Success/failure learning tests NOT_RUN/BLOCKED, not PASS/FAIL; no matured current cohort available.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 remain unchanged.
- No private raw market data or private artifacts pushed; this report contains status/continuity metadata only.