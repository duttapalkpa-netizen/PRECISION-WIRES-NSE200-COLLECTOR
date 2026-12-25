# PRECISION-WIRES V11.3 — Nightly Rotation Backtest & Research Performance Review
Date: 2026-12-10 (Asia/Kolkata) | Review cutoff: 21:57 IST
Overall: **PARTIAL / BLOCKED — no verified performance PASS**
Mode: Observation-only; ₹0; free official sources only.

## 1. Ultimate 2% / 5% / 10% / 15% / 20% Stock-Capture Alert

| Target | Horizon | Matured unique hits | Missed unique symbols | Evaluated eligible unique symbols | Capture rate | Signal rows / status |
|---|---|---:|---:|---:|---:|---|
| +2% | H+1 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN / BLOCKED |
| +5% | H+1 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN / BLOCKED |
| +10% | H+3 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN / BLOCKED |
| +15% | H+5 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN / BLOCKED |
| +20% | H+5 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN / BLOCKED |

No accepted same-cutoff full-universe denominator joined to independently reconciled matured outcomes is available for 10-Dec. Intraday high-touch, close-to-close and executable trade win are each UNKNOWN and separate. Unique symbols versus signal rows cannot be reconciled. Historical diagnostics 653/2,991 (+5 H+1), 458/2,975 (+10 H+3), 164/2,966 (+20 H+5) remain **NOT VALIDATED**. The earlier seven-symbol shadow result (2% 4/7 H+1 high-touch) is not generalized.

## 2. Preflight, continuity and evidence reuse

- Re-read Master Continuity Ledger; latest appended section is Research Verification 112. Ledger blob SHA-1 at preflight: `e8e1f09cca78b30b11bf596c14dcdfdad02bdd51`.
- Re-read latest retained nightly comparator (07-Dec), 10-Dec early-winner label integrity audit, GCR pause/core-research handover, missed-winner protocol report and Failure & Lessons Register.
- No dated repository file for `DAILY_UNIFIED_TOP5_SWING_WATCHLIST_20261210.md` or a newer nightly report was found in the searched default-branch index. The morning 10-Dec alert cohort and symbol/cutoff rows are unavailable for outcome review.
- Reused, without repeating, the 10-Dec actual 200-file NSE archive replay: Run #45027842316 / artifact #14757294944; ZIP SHA-256 `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`. It established 200/200 raw byte/hash matches but only 188 distinct embedded DATE1 dates; 12 official holiday-date payloads duplicate the preceding session. The 200-session acceptance remains BLOCKED.
- Reused Research Verification 112 point-in-time decision-ledger contract: isolated branch `research/point-in-time-decision-ledger-contract-20261210`, latest recorded commit `4f4582c967ccb8f4cf91e1aec46a1f07a94d13d7`; schema/validator/contract exist, nine deterministic local mirror tests passed 9/9, but full-universe ledger data has not been built and committed tests were not run in GitHub Actions.
- No new workflow was dispatched; no 120-minute workflow was run; no new validation job launched (0/10). The 10-Dec scheduled-run inventory could not be independently enumerated from the available run-list interface; no run/artifact is claimed for this review.

## 3. Three independent performance tracks

| Track | Status | Accepted metrics |
|---|---|---|
| V11.4 Historical Behavioural Selector | **BLOCKED / NOT VALIDATED** | Precision, Recall, F1, target-hit rate, false positives, missed winners and CIs UNKNOWN. Default-branch label code still uses trailing/partial rolling future windows for H+3/H+5 highs and maximum future close rather than exact terminal T+h close. Session spine, full-universe denominator and decision trace unresolved. |
| V11.3 Cost-aware Trade Replay | **UNKNOWN / NOT_AUTHORIZED / NOT_RUN** | No user-approved entry/exit/stop/circuit/position-size/overlap/cost assumptions plus independently reconciled replay. No net return, win rate, expectancy, costs, profit factor or drawdown. |
| GCR | **PAUSED / BLOCKED** | User-directed pause remains in force. No GCR research or integration performed. Preserve prior GCR PASS artifacts and immutable 63-country cohort/matrix unchanged. |

H+3 State calibration remains UNKNOWN until at least 50 fully matured observations are independently accepted; threshold unchanged.

## 4. Morning watchlist outcomes and comparable change

10-Dec morning alert file/cohort not found in the searched repository; no symbol/cutoff-level 2/5/10/15/20 outcomes, adverse excursion, or mature/excluded counts can be asserted. Latest dated nightly comparator located is 07-Dec; no 08-Dec or 09-Dec nightly report found. No valid fixed-baseline versus rolling-window comparison, percentage-point delta, sample-size delta or CI.

The concrete 10-Dec change is a strengthened label-integrity diagnosis: 200 raw files remain byte/hash-valid but only 188 distinct embedded source dates; 12 holiday duplicates. This is a data-quality status change, not performance improvement. Deterministic label/ledger fixture tests are not market observations.

## 5. Best 3 Stocks per Target

**Historical winners:** +2%, +5%, +10%, +15%, +20% — **UNKNOWN / BLOCKED**; no accepted matured full-universe labels and denominator.

**Prospective next-session candidates:** no evidence-backed ranking admitted. Fresh complete NSE EQ universe snapshot, accepted as-of prices/volume/delivery, current sector evidence and per-symbol point-in-time decision trace are unavailable in reviewed evidence. Do not recycle stale names or fabricate five candidates. No target probabilities or scenario prices supplied.

## 6. Full-universe mover discovery and missed-winner audit

**10-Dec NSE EQ 2%–20% mover register: BLOCKED / NOT RUN.** Missing: accepted 10-Dec final NSE EQ EOD raw payload + source receipt/hash; complete eligible EQ universe/security-master snapshot with series/ISIN; separate SME/other-series coverage; volume/delivery/circuit/surveillance/corporate-action fields; same-cutoff full-universe decision and filter-evidence rows.

User-reported 07-Dec movers (SAKSOFT, CARRARO INDIA, APCOTEX INDUSTRIES, INTELLECT DESIGN ARENA, VASCON ENGINEERS, KPIT TECHNOLOGIES, TATA ELXSI) remain unverified leads, not an independently reconciled full-universe register. Their reported moves and causes are not promoted to validated outcomes. Cutoff-time decision traces and verified official price/high/close paths are unavailable; root cause UNKNOWN. No filter/ranking blame assigned.

False positives: UNKNOWN (no accepted matured selected cohort). Missed winners: UNKNOWN (no complete universe decision ledger/outcome join). Same-cohort failure-versus-miss contrast: NOT POSSIBLE.

## 7. Earlier lessons applied

| Lesson | Applied control | Result / blocker | Next action |
|---|---|---|---|
| PW-LSN-20261121-001 | Reject partial H+3/H+5 labels and max-future-close labels | FAIL / OPEN: default source remains defective | Isolated exact-forward label regression |
| PW-LSN-20261123-001 | Require source DATE1 parity and distinct official session spine | FAIL / OPEN: 188 unique embedded dates / 200; 12 holiday duplicates | Obtain missing lawful original sessions or retain BLOCKED |
| PW-LSN-20261125-001 | Require exact horizon-end date and full-universe decision coverage | OPEN: selected-cohort tracker is not full-universe ledger | One-cutoff audit extractor |
| PW-LSN-20261202-001 | Require symbol/series/ISIN parity | NOT_RUN / OPEN: no current accepted identity artifact | Security-master reconciliation |
| PW-LSN-20261121-003 | Require raw official EOD bytes, URL, retrieval timestamp and SHA-256 | PARTIAL: old archive hashes reused; current 10-Dec EOD receipt absent | Approved-source manifest |

## 8. Highest-value next actions (maximum 3)

1. **Correct-label isolated regression (≤10 min).** Acceptance: exact T+1…T+h official sessions; incomplete horizons null/IMMATURE; close-to-close uses terminal T+h close; no partial-window maturity. Expected: `forward_label_regression.json`. Blocker: current main-branch function defective; official session spine unresolved.
2. **One-cutoff full-universe decision-ledger extractor (≤10 min).** Acceptance: one row per eligible symbol and one evidence row per configured filter; reconcile universe counts, symbol/ISIN, timestamps/vintage, code/config hashes and explicit UNKNOWN before any drop/filter. Expected: `point_in_time_decision_ledger_audit.json`. Blocker: accepted point-in-time universe/security-master snapshot and full source trace absent.
3. **Official EOD provenance + universe reconciliation (≤10 min).** Acceptance: source URL, retrieval timestamp/timezone, raw bytes, SHA-256, schema/date parity, series/ISIN row QA; only then join to decision ledger. Expected: `nse_eod_source_manifest.json`, `security_master_universe_reconciliation.json`, `universe_missed_winner_reconciliation.json`. Blocker: permitted original 10-Dec raw EOD payload/receipt absent.

No additional methodology scope is justified beyond these proven gaps.

## 9. Today’s learning → research integration

- New immutable lesson: **none**. Findings update existing session-spine, forward-label, maturity, source-provenance and identity lessons; no duplicate IDs.
- Existing lessons carried: PW-LSN-20261121-001 (default-branch label defect); PW-LSN-20261123-001 (188/200 embedded dates); PW-LSN-20261125-001 (full-universe decision-ledger coverage absent); PW-LSN-20261202-001 (identity parity not run).
- Research note added: none; retain existing bounded acceptance tests. No threshold, selector, ranking, CORE-672, engine or production change.
- Success-learning: no matured independently reconciled selected successes; NOT_RUN.
- Failure-learning: label/session/coverage failures documented; individual stock causal attribution UNKNOWN.
- Next: isolated exact-forward label regression, one-cutoff decision-ledger extraction, then accepted official EOD reconciliation. Carry open lessons into next morning/nightly checklist.

## 10. Integrity and acceptance

No new workflow run, artifact ID, market metric denominator or dataset claimed. No artifact ZIP created. ₹0; free official sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps or look-ahead. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. Observation-only. GCR PAUSED / BLOCKED; both reopening conditions remain mandatory.

**Final status: PARTIAL / BLOCKED — no performance PASS.**

## Evidence references
- Master Continuity Ledger preflight blob SHA-1: `e8e1f09cca78b30b11bf596c14dcdfdad02bdd51`.
- 10-Dec early-winner label integrity audit blob SHA-1: `eeca7f79cabf31f8ea417c1419c53b23d0bb12fb`.
- GCR pause/core handover blob SHA-1: `68b5bb922dd60879fe1dfc80cee55f0435ebdd19`.
- Latest prior nightly report found (07-Dec) blob SHA-1: `97ebefe5396d040ad8bb0928b545db11c655d513`.
- Reused archive: Run #45027842316, artifact #14757294944; ZIP SHA-256 `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`.
- Point-in-time decision-ledger contract branch commit: `4f4582c967ccb8f4cf91e1aec46a1f07a94d13d7`.
