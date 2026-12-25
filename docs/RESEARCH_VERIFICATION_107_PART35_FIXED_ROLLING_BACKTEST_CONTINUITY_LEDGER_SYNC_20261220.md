# PRECISION-WIRES V11.3 — Research Verification 107, Part-35
**Date:** 20-Dec-2026 (Asia/Kolkata)
**Priority:** 100/100
**Rule:** Fixed Rolling Backtest and Continuous Improvement Rule
**Scope:** Append-only Master Continuity Ledger synchronization through Part-34; freeze the next admissibility work queue without repeating prior PASS work.
**Decision:** PART35_LEDGER_SYNC_THROUGH_PART34_PASS__FIXED_ROLLING_ADMISSION_GATES_RETAINED_BLOCKED__NO_BACKTEST

## 1. Mandatory continuity preflight and exact head
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch main.
- Before update, branch head was 507bface1485ac9d28738566dbedb188e4547102.
- Master Ledger pre-update blob: ab600e87b3332eb27c43d277a4e7752704b85be0; 5,076 lines; header said Last reconciled 2026-12-05.
- Part-34 report blob: 32b2106a8af1a3b8faca49bbc995a723f1836c9f.
- Part-34 QA blob: c2c2f87b93677021e10e3a9617c34bd50197b040.
- Part-33 report, runtime addendum and QA were rechecked in the prior Part-34 preflight; their commits and 6/6 runtime-helper assertions remain unchanged.
- Reused Part-8, Part-28, Part-31/32/33, Part-34 and Part-81 evidence. No Engine A–E, CORE-672, 200-session panel, raw files, symbol crosswalk, or prior PASS test was rebuilt.

## 2. Append-only ledger synchronization
The Master Ledger was updated by preserving its full pre-existing 5,076-line content and appending:
1. Part-34 continuity/PIT membership audit record.
2. Part-35 ledger synchronization and fixed rolling admission decision record.

The header was advanced to 2026-12-20 (Asia/Kolkata). Existing history was not deleted or rewritten. The appended entries explicitly retain the distinction between:
- Part-33 isolated runtime helper checks (6/6 PASS; not GitHub Actions/CI, not raw-data QA, not production integration);
- Part-34 identity crosswalk (2,958/3,001 exact matches; 43 unmatched; 20-Nov anchor only);
- raw-session union (198/200; two sessions UNKNOWN);
- active/eligible PIT membership (0 accepted);
- historical per-session ISIN continuity (0 accepted);
- NSE website-data downstream simulation/backtest permission (UNRESOLVED/BLOCKED);
- fixed rolling backtest and performance metrics (BLOCKED/NOT RUN).

No previous PASS or source-history label was overwritten. The ledger remains append-only.

## 3. Fixed Rolling Backtest and Continuous Improvement — controlling gates
The existing fixed-window protocol is retained without date/window substitution:
- Year order: 2026, then 2025, 2024 and earlier, publishing each annual scorecard before advancing.
- Each weekly evaluation window requires 20 exact verified warm-up sessions, frozen signal cutoffs and enough exact forward sessions for fully matured H+1/H+3/H+5.
- The January-2026 Week-2 frozen window remains 05–09 Jan cutoffs, with its 20 warm-up and five forward-session candidates as recorded in Part-2/8/28. No date was altered.
- Original source bytes, exact source identity/receipt, publication vintage, byte count, SHA-256, embedded DATE1, schema, row and duplicate-key QA are mandatory.
- PIT membership and SYMBOL+SERIES+ISIN continuity must be cutoff-aligned. A later anchor snapshot is insufficient.
- A canonical exchange-wide session spine must map exact T+1…T+h. Per-symbol shift compression and partial horizons are inadmissible.
- Only MATURED_VALID observations enter metric denominators. Missing sessions are UNKNOWN/CENSORED, never forward-filled or proxied.
- Separate RAW_DATE_ONLY and ELIGIBLE_UNIVERSE populations; reconcile eligible, excluded and unknown counts.
- Report 2%, 5%, 10%, 15%, 20% target-touch by H+1/H+3/H+5, with precision/hit rate, recall where definable, FP/FN, sample sizes and confidence/limitations. Gross touch and cost-aware net replay remain separate.
- CSV/JSON metrics must derive from one canonical row-level prediction ledger with exact integer conservation and Decimal parity.
- No evaluation-set tuning. Any approved research-only correction must be validated on untouched later cutoffs and regression checks before separate approval.

## 4. Current gate register — no change in acceptance
| Gate | Evidence state | Effect |
|---|---|---|
| Canonical raw-session integrity | 198/200 verified; 2026-02-01 and 2026-11-08 UNKNOWN | BLOCK |
| January-2026 Week-2 originals | 0/30 evidenced | BLOCK |
| PIT active/eligible membership | UNKNOWN; 0 accepted | BLOCK |
| Historical per-session ISIN continuity | UNKNOWN; 0 accepted | BLOCK |
| NSE downstream simulation/backtest permission | UNRESOLVED / BLOCKED | HARD STOP |
| Source publication/vintage at cutoff | NOT VERIFIED | BLOCK |
| Exact-session H+1/H+3/H+5 maturity | NOT VERIFIED | BLOCK |
| V11.4 session-spine static code gap | HIGH-IMPACT / NOT PASS (Part-8/81) | BLOCK affected claims |
| H+5 613-vs-616 historical artifact parity | OPEN; exact immutable reproduction not completed | BLOCK metric acceptance |
| V11.3 cost-aware replay G0 assumptions | NOT AUTHORIZED | BLOCK |
| Fixed Rolling Backtest | BLOCKED / NOT RUN | NO metrics |

The 198/200 result concerns the retained Feb–Nov canonical archive; it does not fill January's 0/30 gap. Hash/date integrity does not establish use permission, PIT membership or label maturity.

## 5. Continuous Improvement priority queue
Only 60–100 impact work is scheduled. The next admissible sequence is:
1. **100/100 — Permission gate:** identify an already-authorized, authoritative basis for NSE downstream historical simulation/backtest use. Under current ₹0/no-contact constraints, do not initiate external contact, purchase or NSE website acquisition while unresolved.
2. **100/100 — Exact evidence recovery:** only when a new exact artifact identifier/path is surfaced, verify the two raw-session originals and January's 30 required files using existing manifests; do not repeat broad searches or probe known-failed endpoints.
3. **100/100 — PIT/session identity:** recover authentic date-aligned MII master vintages and cutoff-level SYMBOL+SERIES+ISIN evidence; preserve raw status semantics and unresolved exceptions.
4. **100/100 — Maturity/session spine:** verify canonical session order, exact forward dates, no-lookahead, full horizon maturity and censored missing symbol-sessions.
5. **100/100 — Metric discrepancy:** if immutable Run #416/#553 row-level artifacts are available, reproduce the H+5 613-vs-616 discrepancy exactly; do not alter the reconciled numerator without contradictory source evidence.
6. **100/100 — Backtest:** only after all preceding mandatory gates PASS; then publish year-by-year target/horizon scorecards.
7. **80/100 — Research-only code correction:** Part-81/Part-8 require separate explicit authorization before any V11.4 session-spine code implementation or workflow/test execution. This Part-35 request is not treated as that specific authorization. No code was edited and no workflow dispatched.

## 6. Acceptance and invariants
- Full prior ledger content preserved; Part-34 and Part-35 records appended.
- Ledger synchronization through Part-34: PASS, subject to final GitHub read-back.
- Prior PASS work repeated: 0.
- Engine A–E / CORE-672 / Production Selector / RANKING_SCORE / +1 PRESSURE_FADE changes: 0.
- Backtest runs: 0; performance metrics computed: 0; no accuracy claim.
- ₹0 spend; free official sources only; no paid APIs, external contact, NSE acquisition, scraping or endpoint probing.
- No synthetic rows, fabricated timestamps, guessed mappings, date relabelling, forward-fill, proxy labels or unsupported promotion. UNKNOWN is neither PASS nor FAIL.

## 7. Final decision
Part-35 completes the Master Ledger synchronization through Part-34 and persists the fixed rolling admission/continuous-improvement gates. It does not claim the backtest is complete or successful: all material data-use, raw evidence, PIT identity, session-spine and maturity gates remain blocked. The next task must address a genuinely new admissible evidence source or exact retained artifact, not repeat completed PASS work.
