# PRECISION-WIRES V11.3 — Failure & Lessons Learned Register
## ২৫ নভেম্বর ২০২৬

## New immutable lesson

### PW-LSN-20261125-001 — Prospective tracker holiday row-কে next trading session হিসেবে গণনা করে

**Status:** ROOT CAUSE CONFIRMED; FIX / REGRESSION TEST OPEN  
**Severity:** High — prospective maturity labels ও H+1 failure audit দূষিত হতে পারে  
**Scope:** Audit-only prospective watchlist tracker; Production Selector বা RANKING_SCORE নয়

**Evidence**
- Run #410: https://github.com/duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR/actions/runs/45490518576
- Run ID 45490518576; artifact ID 14966627305; artifact ZIP SHA-256: 6b1673af895214ae982fb445a62d5536dd2960eb062dc310b85f955b01c8af16. Downloaded ZIP hash GitHub artifact digest-এর সঙ্গে মিলে গেছে।
- Artifact latest_picks.csv SHA-256: aa0a685260f56cbf8355019ae5b6d5b6abf3ea7bb6e98f1417b2f999d63c28e6
- Artifact watchlist_ledger.csv SHA-256: 4c7d629634d945f65beebf73a5cd7f89d96cd5650f3a8d07a54f29a113ebdc13
- ২৩-Nov cutoff-এর ১০টি selector row / ৭টি unique symbol-এ MATURED_T1=True ও T1_HIGH_PCT populated; OUTCOME_LAST_DATE ফাঁকা। অথচ ২৪-Nov ছিল NSE holiday; পরবর্তী বৈধ session ২৫-Nov।
- একই artifact-এ LIVE_CUTOFF=2026-11-24, PICKS=10, LABELS=NOT_READ FROM_FUTURE; ২৪-Nov holiday cutoff-এর ১০টি row / ৯টি unique symbol invalid, current candidate হিসেবে গ্রহণ করা হয়নি।
- Code-level evidence: branch audit/prospective-selector-tracking-এর prospective_watchlist_tracker.py, Git blob SHA-1 f28f7c752c4eaadeb5583f4434190a124a4910d9। outcome() cutoff-এর পর symbol-এর sorted DATE rows থেকে পরের hটি row নেয়; official exchange-session/holiday calendar যাচাই করে না। H+1-এর OUTCOME_LAST_DATE persist করে না।

**Root cause**
- Holiday/session-calendar validation অনুপস্থিত — CONFIRMED.
- নির্দিষ্ট T1_HIGH_PCT কতটা duplicate-content row থেকে এসেছে, per-row price audit ছাড়া সেই অংশ আলাদা করে UNKNOWN.
- MATURED_T1=True কিন্তু OUTCOME_LAST_DATE blank — observed evidence inconsistency CONFIRMED.

**কেন আগের গবেষণা ধরতে পারেনি**
- Tracker row-count/order-কে trading-session maturity ধরে নিয়েছে; official exchange calendar ও source DATE semantic acceptance যুক্ত ছিল না।
- QA status 200 date labels গণনা করেছে; unique valid exchange sessions নয়।

**Prevention research question**
- কোনো horizon কি তখনই mature হবে, যখন cutoff-এর পর যথাক্রমে 1/3/5টি distinct official trading session সম্পূর্ণভাবে পাওয়া যায় এবং প্রতিটি outcome date official session spine-এর সঙ্গে মেলে?

**Free official-source reproducible test**
1. NSE holiday calendar-এর ২৪-Nov-2026 বন্ধের তারিখ session spine-এ non-trading হিসেবে চিহ্নিত।
2. ২৩-Nov cutoff-এর জন্য H+1=২৫-Nov, H+3=২৭-Nov, H+5=০১-Dec।
3. ২৪-Nov row কোনো horizon-এর মধ্যে গণনা করা যাবে না।
4. MATURED_T1/T3/T5=True হলে expected horizon-end date ও OUTCOME_LAST_DATE বাধ্যতামূলক এবং exact match হতে হবে।
5. Missing date, holiday, duplicate-content session বা incomplete horizon হলে PENDING/False থাকবে।
6. ২০-Nov ও ২৩-Nov-এর মতো holiday adjacency-সহ অন্তত দুই retained artifact-এ test পুনরায় চালাতে হবে।

**Out-of-sample / leakage controls**
- এটি data-correctness regression; predictive performance claim নয়।
- Cutoff-time features freeze; official exchange session calendar ছাড়া future row গ্রহণ নয়।
- একাধিক independent retained artifact-এ byte-reproducible ফল; production selector/ranking/threshold অপরিবর্তিত।

**Result / confidence**
- Tracker code omission ও holiday mismatch: CONFIRMED.
- Corrected tracker implementation: NOT_DONE.
- ২৩-Nov cohort H+1 outcome at ২৫-Nov 08:45 IST: PENDING; market close-এর আগে success/failure নয়।

**Carry-forward**
- ২৫-Nov close-এর পরে ২৩-Nov cohort-এর H+1 audit; তার আগে PENDING.
- Audit-only branch-এ calendar-aware tracker test proposal; production integration নয়।
- পুরোনো PW-LSN-20261123-001 (holiday/session spine) ও PW-LSN-20261124-002 (fail-closed source health)-এর সঙ্গে linked; duplicate lesson তৈরি নয়।

## Daily Failure & Missed-Winner scorecard — ২৫-Nov 08:45 IST

- ২৩-Nov cohort: ৭ unique selected symbols; valid matured outcomes: ০; confirmed FP: UNKNOWN/PENDING.
- ২৪-Nov holiday cutoff cohort: ৯ unique symbols excluded; no valid session outcome.
- Target-wise missed winners: UNKNOWN; canonical point-in-time full-universe decision ledger ও valid outcome date reconciliation অসম্পূর্ণ।
- Avoidable / unavoidable misses: UNKNOWN; hindsight-only causal claims গ্রহণ করা হয়নি।
- No new false-positive or missed-winner performance claim is made today.

## Carried-forward research lessons — immutable IDs retained

- PW-LSN-20261121-001: exact forward-session label defect; H+3/H+5 rolling-window semantics remain OPEN.
- PW-LSN-20261121-002: H+5 JSON/CSV count discrepancy; canonical row-ledger parity OPEN.
- PW-LSN-20261123-001: holiday/session spine and unique-date semantic validation OPEN.
- PW-LSN-20261124-002: GEO/live source readiness fail-closed gate OPEN.
- PW-LSN-20261124-003: high-touch vs close-to-close vs executable return distinction.
- PW-LSN-20261124-004: confidence intervals and denominator reconciliation evidence contract OPEN.
- PW-LSN-20261124-005: export-manifest filename/provenance distinction; original ZIP mapping remains BLOCKED.

## Today’s learning → research integration → next verification

1. Add official-session calendar validation to prospective tracker acceptance design.
2. Require OUTCOME_LAST_DATE for every matured horizon.
3. Reconcile the ২৩-Nov cohort only after ২৫-Nov close.
4. Keep +2/+5/+10/+15/+20 target labels separate; high-touch is not executable profit.
5. Keep all selector, ranking, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged pending user approval and leakage-safe out-of-sample validation.

**Controls:** ₹0; free official sources only; no synthetic rows or guessed timestamps; no new workflow dispatch or NSE acquisition; UNKNOWN never PASS.


---

## Nightly addendum — ২৫-Nov-2026

- **Existing immutable lesson updated, not duplicated:** PW-LSN-20261125-001 (holiday row incorrectly counted as next trading session). Today's nightly review rechecked the morning watchlist, Run #410 / artifact #14966627305 and the tracker maturity contract. No new post-close, calendar-correct H+1 artifact was surfaced; therefore the 23-Nov cohort (7 unique symbols / 10 signal rows) remains PENDING for H+1 outcome acceptance, despite the valid exchange close having occurred.
- **Expected vs observed:** expected H+1 outcomes with official session date and per-symbol source timestamp; observed no new reconciled post-close row ledger in the available Actions/artifact inventory. Root cause of tracker holiday-row defect remains CONFIRMED; individual stock hit/miss remains UNKNOWN.
- **Prevention / acceptance test:** exact official session spine; 23-Nov→25-Nov/27-Nov/01-Dec; 24-Nov excluded; every MATURED flag requires matching horizon-end date; reject missing/duplicate/non-session rows. Run on two retained artifacts, row-level deterministic output. Expected artifact calendar_aware_tracker_regression.json; acceptance OPEN / NOT_RUN.
- **Research integration:** carry the calendar-aware regression and 23-Nov H+1 post-close reconciliation in Observation-only backlog. No new lesson ID, no duplicate; no threshold/selector/production changes.
- **Linkage:** nightly report docs/NIGHTLY_ROTATION_BACKTEST_RESEARCH_REVIEW_20261125.md; report commit 24371d62112d6070977fda5bb242c1f5a0839575; report blob SHA-1 cdc3b9d1332733cbb0131f361251891bf829dc99; reused Run #410 / artifact #14966627305 / ZIP SHA-256 6b1673af895214ae982fb445a62d5536dd2960eb062dc310b85f955b01c8af16. No new workflow run or artifact; SHA-256 for the Markdown report itself was not independently computed.
- **Acceptance:** lesson evidence update PARTIAL; calendar-aware fix NOT_DONE; H+1 outcome reconciliation PENDING; no performance metrics promoted.


---

## Evening addendum — next-session watchlist (25-Nov-2026, 19:53 IST)

- Next official NSE equity session is 26-Nov-2026 (Thursday), checked against the official 2026 equity holiday calendar.
- Current official NSE live-equity page rendered its quote table as Loading and market snapshot values blank in this retrieval surface. Official JNPR, SKYWAYS and FINOPB quote pages also rendered no usable price/volume values. This is a retrieval/rendering limitation, not proof that NSE itself had no EOD data.
- Official NSE corporate-filings page listed 25-Nov entries for JNPR (order/contract), SKYWAYS (acquisition) and FINOPB (board-meeting outcome). These are filing leads only; no detailed latest filing payload + fresh EOD price/volume/RS/liquidity/circuit verification was available, so none was promoted to provisional or qualified candidate.
- After-close next-session report: docs/DAILY_UNIFIED_TOP5_NEXT_SESSION_20261126_20261125_AFTER_CLOSE.md; commit 983ae0dd22bafa04419bd383a5378b0a227523d3; report SHA-256 8b19a10b2d5ae050675bf74e764091de07c8b790f4e2637c51a3c97ae218ce6c.
- Run #410 / 45490518576; artifact 14966627305; previously verified ZIP SHA-256 6b1673af895214ae982fb445a62d5536dd2960eb062dc310b85f955b01c8af16. Reused; no duplicate download or new workflow dispatch.
- No qualified or provisional picks: 0/5; all five slots UNFILLED. No scenario prices calculated. 23-Nov cohort H+1 was due after 25-Nov close but remains PENDING/NOT_VERIFIED because the official 25-Nov EOD raw file and independently reconciled outcome ledger were not captured.
- Existing PW-LSN-20261124-002 updated with this official-page rendering/source-readiness occurrence; no new lesson ID. PW-LSN-20261125-001 carried forward: exact official-session maturity and OUTCOME_LAST_DATE test remain OPEN. No new predictive lesson inferred.
- Next verification: capture official 25-Nov CM-UDiFF EOD file via approved route, verify source date/bytes/hash, then reconcile 23-Nov cohort H+1 separately for high-touch, close-to-close and adverse excursion. ₹0; no production/selector/ranking changes; UNKNOWN never PASS.


---

## New user-directed research requirement — missed-winner discovery (25-Nov-2026)

- **Requirement:** every morning and nightly alert must audit the full eligible NSE universe for matured +2/+5/+10/+15/+20 winners that were not selected, not merely review the selected watchlist. Reconstruct cutoff-time evidence, trace existing filter/rank decisions, classify root cause VERIFIED / SUPPORTED / HYPOTHESIS / UNKNOWN, and carry evidence-backed lessons and leakage-safe tests into subsequent alerts.
- **Why current misses could not be named:** current decision records do not yet establish a reconciled point-in-time eligible-universe denominator joined to per-symbol selector decisions. The 25-Nov pre-market source path returned HTTP 403 / zero rows / zero symbols. The 23-Nov cohort remains H+1 PENDING because the tracker did not enforce the official holiday/session spine (24-Nov holiday) and no independently reconciled 25-Nov EOD outcome ledger was captured. Prior historical diagnostics remain NOT_VALIDATED due 187 unique content sessions vs 200 date labels and forward-label/denominator defects.
- **Root-cause confidence:** the missing decision-ledger/source/maturity limitations are CONFIRMED at report/code-contract level; exact stock names and exact CORE-672/filter failures are UNKNOWN. Do not invent hindsight explanations.
- **Bounded acceptance tests:** (1) point-in-time decision ledger audit with universe membership, per-filter state, rank, source timestamps and code/config hash; (2) calendar-aware exact H+1/H+3/H+5 session spine and OUTCOME_LAST_DATE; (3) universe-wide target/horizon missed-winner reconciliation; (4) cutoff-only root-cause reconstruction and lesson linkage. Expected artifacts: point_in_time_decision_ledger_audit.json, calendar_aware_tracker_regression.json, universe_missed_winner_reconciliation.json, missed_winner_root_cause_audit.json.
- **Carry-forward:** include open tests and existing lesson references in every subsequent morning and nightly alert. Immature outcomes remain PENDING. No single case changes production logic; require repeated out-of-sample evidence and explicit user approval.
- **Report linkage:** docs/MISSED_WINNER_DISCOVERY_AND_RESEARCH_INTEGRATION_20261125.md. Implementation, alert automation persistence and regression acceptance remain OPEN; no selector/ranking/CORE-672/Engine/IPO-PLX changes.


---

## Continuation 71 — 1-Dec-2026 knowledge integration (same immutable lesson ID)

### PW-LSN-20261125-001 — status reaffirmed OPEN / UNRESOLVED
- No duplicate lesson ID created. Existing holiday/session-root-cause evidence remains in force; implementation and regression acceptance are still OPEN.
- The 1-Dec user alert note reiterates that 200 date labels must not be represented as 200 valid NSE trading sessions; it reports 13 NSE holiday dates counted as sessions in an earlier audit. Treat this as an alert-derived observation until the raw audit artifact is independently re-read.
- `MATURED_T1/T3/T5=true` is insufficient when `OUTCOME_LAST_DATE` is absent. Such outcomes are NOT_ACCEPTED.
- Required acceptance: official NSE session spine; exact next 1/3/5 valid-session H+1/H+3/H+5 maturity dates; populated and matching `OUTCOME_LAST_DATE`; reproducible `calendar_aware_tracker_regression.json`; source/vintage, dataset/config/code hashes, denominator reconciliation and independent verification.
- Holiday, duplicate, missing, or non-session rows fail closed. No forward-fill or synthetic session dates.

### Linked full-universe discovery requirements (same existing lesson context; no new ID)
- Audit the complete eligible NSE EQ universe at the same point-in-time cutoff, not only the selected Top-5.
- Count unique symbols separately from signal rows.
- Keep intraday high-touch, close-to-close target hit and executable trade outcome as distinct measures.
- Without a full-universe inclusion/exclusion ledger and per-symbol decision trace, missed-winner attribution remains UNKNOWN.
- Expected artifacts: `point_in_time_decision_ledger_audit.json`, `universe_missed_winner_reconciliation.json`, `missed_winner_root_cause_audit.json`; calendar artifact remains `calendar_aware_tracker_regression.json`.

### 1-Dec mover leads — observation only
- RATNAVEER: 21-Nov official supply-commitment information is a SUPPORTED pre-move lead, not causal proof.
- MTARTECH: SpaceX/Bloom Energy-related news is reported as post-move discussion; predictive classification awaits full timestamp and exchange-clarification chronology.
- HEGAM, DHANBANK, AFCONS, SYNCOMF, TEJASNET and DENTA: no specific pre-move official catalyst confirmed in the supplied evidence. Retain UNKNOWN rather than infer one.
- These cases do not create production rules or alter thresholds.

### Engine and prospective-admission safeguards carried forward
- V11.4 Historical Behavioural Selector: NOT VALIDATED pending calendar/maturity and denominator reconciliation.
- V11.3 Cost-aware Trade Replay: UNKNOWN / NOT_AUTHORIZED pending user-approved execution assumptions and independent replay.
- GCR: UNKNOWN / BLOCKED; Macro-Geo P0 6/8 and synchronized vintage-aligned panel incomplete; no boost.
- 2-Dec alert: supplied note reports 0 qualified and 0 provisional candidates. Do not recycle the seven 30-Nov raw symbols without fresh evidence; do not fill five slots with stale/weak names.
- Every confirmed lesson must be converted into leakage-safe out-of-sample tests. No look-ahead; cutoff features frozen.

### Acceptance controls
- ₹0; free official sources only; no synthetic data, forward-fill, guessed mapping, fabricated timestamps or look-ahead leakage.
- Reuse PASS evidence; do not repeat unchanged work. Append to immutable lesson IDs; no duplicate.
- Audit runtime maximum 10 minutes.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E, IPO-PLX V2.0 and thresholds remain unchanged absent separate explicit approval.
- UNKNOWN is neither PASS nor FAIL. All listed artifacts/tests remain OPEN until reproducible evidence and independent verification are read back.
- Continuation report: `docs/RESEARCH_BACKLOG_CONTINUATION71_DAILY_ALERT_KNOWLEDGE_INTEGRATION_20261201.md`.


---

## 2026-12-02 — Run #414/427 maturity evidence update (existing PW-LSN-20261125-001)
- Run #414 ledger: 370 rows; T1 mature flags 351 with 343 blank OUTCOME_LAST_DATE; T3 flags 326 with 318 blank dates; T5 flags 298 with 290 blank dates.
- 27-Nov cohort: 10/10 T1 flags but 0/10 outcome dates. 30-Nov cohort: 10 signal rows / 7 unique symbols.
- Archive-only 01-Dec H+1 replay: ICIL +3.69% close; KRONOX +5.47%; SHALPAINTS +1.33% close despite +4.36% high; RSDFIN −5.04%; EBGNG −2.31%; ORTINGLOBE −3.53%; RMC −2.56%.
- Outcomes remain NOT_ACCEPTED without raw official source bytes, acquisition manifest and exact session/horizon dates.
