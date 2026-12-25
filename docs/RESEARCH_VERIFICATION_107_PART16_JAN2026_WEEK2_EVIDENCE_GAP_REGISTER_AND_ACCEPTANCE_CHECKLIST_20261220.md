# PRECISION-WIRES V11.3 — Research Verification 107, Part-16
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Scope:** Permission-independent evidence gap register and acceptance checklist for the frozen January-2026 Week-2 Fixed Rolling Backtest. No data acquisition, no NSE requests, no code changes, no backtest.

## Decision
`PART16_JAN2026_WEEK2_EVIDENCE_GAP_REGISTER_AND_ACCEPTANCE_CHECKLIST_CREATED__BACKTEST_BLOCKED__NO_DATA_ACQUISITION_OR_CODE_CHANGE`

## 1. Continuity preflight and reuse
- Re-read current Master Continuity Ledger (pre-Part-16 blob SHA-1 `e89d17c3d3337469efe1f7a6e10a6b61c2f64ca3`), Part-15 report (blob `e14bdb3386d13d63a239e5999ae633700b1500e7`) and QA (blob `17b6be9d0d344f1b2234b4bc83b3181a6779e267`). Prior Part-15 decision and QA fields read back.
- Library search re-used Part-94 report, QA and manifest. No qualifying January Week-2 original raw payload or dated PIT MII/ISIN evidence was surfaced in this targeted search.
- Reused Part-10 exact-session label contract, Part-11 H+5 round-trip parser resolution (613), Part-12 NSE terms/use permission gate, Part-13 DATE1 fail-open static audit, Part-14 36-case network-free design and Part-15 traceability/rollback review.
- No Engine A–E / CORE-672 rebuild; no repeat of the 198/200 raw archive reconciliation or 613 parser work.

## 2. Critical scope distinction
Part-94's 198/200 verified union belongs to the separate canonical 200-session dataset spanning the previously audited February–November 2026 period. Its two UNKNOWN files are:
- `sec_bhavdata_full_01022026.csv` — 2026-02-01.
- `sec_bhavdata_full_08112026.csv` — 2026-11-08.
These do **not** fill or validate any of the January-2026 Week-2 evaluation window. The January fixed window remains 0/30 original raw files evidenced. Do not conflate the two populations.

## 3. Frozen evaluation window
- Total required observations: 30 distinct exchange sessions = 20 warm-up + 5 signal cutoffs + 5 forward maturity.
- Signal cutoffs remain frozen: 2026-01-05, 2026-01-06, 2026-01-07, 2026-01-08, 2026-01-09.
- Forward maturity sessions remain frozen: 2026-01-12, 2026-01-13, 2026-01-14, 2026-01-15, 2026-01-16.
- The exact 20 warm-up dates are not reconstructed or guessed in Part-16; they must be recovered from the frozen manifest and independently checked against a versioned official exchange calendar before acceptance.
- No cutoff/date substitution, rolling-window shift, holiday relabel, per-symbol session compression or evaluation-set tuning is permitted.

## 4. Evidence gap register
| ID | Gate / required evidence | Evidence available now | State | Closure requirement |
|---|---|---|---|---|
| G01 | Frozen 30-session manifest, exact 20 warm-up dates | Total and cutoff/maturity scope known; exact warm-up dates not re-established from manifest in this part | UNKNOWN | Read exact frozen manifest; preserve original hash and all 30 date keys |
| G02 | Original raw file for each of 30 sessions | 0/30 originals evidenced for this January window | UNKNOWN | Lawfully admissible originals with provenance, receipt, byte count, SHA-256, schema and embedded DATE1 |
| G03 | Raw source-date identity | Part-13 static audit found missing/unparseable DATE1 fail-open and filename-stamp substitution paths | NOT PASS | Strict all-row embedded date parity; filename never used as source-date evidence |
| G04 | Raw-to-manifest-to-calendar parity | Exact 30-way parity not established | UNKNOWN | Each raw date equals manifest date and pinned exchange-calendar session; duplicates/extras/missing dates explicitly reconciled |
| G05 | Versioned exchange-wide session spine | Not accepted | NOT ACCEPTED | Authoritative versioned calendar with special sessions and exact ordered T+1/T+3/T+5 mapping |
| G06 | Point-in-time MII membership | Dated Jan-2026 cutoff vintage not established | UNKNOWN | Cutoff-available membership snapshot, original source and publication/vintage timestamp |
| G07 | SYMBOL/SERIES/ISIN identity | Historical cutoff continuity not established | UNKNOWN | Dated PIT security master/crosswalk; no guessed symbol or ISIN mapping |
| G08 | Corporate actions / symbol continuity | Complete Jan-window identity/corporate-action evidence not established | UNKNOWN | Official effective-date evidence and deterministic adjustment/continuity policy |
| G09 | Source vintage and availability | Cutoff-time availability not established | UNKNOWN | Immutable source vintage and published/available timestamp strictly no later than cutoff |
| G10 | H+1/H+3/H+5 maturity | Exact-session label outputs not accepted | NOT ACCEPTED | Exact exchange-session joins; complete future horizon; missing symbol session => UNKNOWN/CENSORED |
| G11 | No-lookahead / training eligibility | Not established for this fixed window | UNKNOWN | Every training outcome fully matured and available strictly before the relevant cutoff |
| G12 | Population and metric parity | Part-11 parser issue resolved for its original artifact; fixed Jan-window populations not yet available | UNKNOWN | Separate RAW_DATE_ONLY / ELIGIBLE_UNIVERSE populations, integer conservation, Decimal/round-trip CSV/JSON parity |
| G13 | NSE data collection and simulation-use permission | Part-12 permission/use gate unresolved | BLOCKED | Applicable authoritative permission/use basis must be resolved before acquisition or simulation; no contact or request made |
| G14 | Fixed Rolling Backtest | No admissible inputs; not run | BLOCKED / NOT RUN | All mandatory evidence, identity, maturity, parity and permission gates PASS first |
| G15 | Prospective 2%–20% mover accuracy | No accepted Jan-window result | UNKNOWN / NOT ACCEPTED | Evaluate only after valid frozen replay; report sample size, confidence and limitations |

## 5. Acceptance checklist — do not run until every mandatory item passes
### A. Scope and provenance
- [ ] Recover frozen manifest and exact 20 warm-up date keys; preserve manifest SHA-256.
- [ ] Confirm 30 unique sessions against an authoritative versioned exchange calendar.
- [ ] Confirm lawful use/permission basis for acquisition and historical simulation before any NSE data access.
- [ ] For each raw original, preserve source name, origin/receipt, retrieval timestamp, byte count and SHA-256.

### B. Raw identity and quality
- [ ] Exactly one valid embedded DATE1 per raw file, every data row consistent.
- [ ] Embedded DATE1 = manifest date = calendar session; no filename-date substitution.
- [ ] Schema, symbol/series, OHLC, volume/delivery and row-level constraints pass.
- [ ] No hidden deduplication, date relabelling, forward-fill or proxy substitution.
- [ ] Missing/ambiguous evidence stays UNKNOWN; proven contradiction is FAIL.

### C. PIT universe and labels
- [ ] Dated MII membership is available at each cutoff.
- [ ] SYMBOL+SERIES+ISIN identity and corporate-action continuity are cutoff-correct.
- [ ] Source-vintage/publication time is available before cutoff.
- [ ] One exchange-wide session spine maps exact T+1/T+3/T+5.
- [ ] All horizons fully mature; incomplete symbol-session evidence becomes UNKNOWN/CENSORED.
- [ ] High-touch maximum and terminal T+h close remain distinct.
- [ ] Training labels are matured strictly before cutoff; no look-ahead.

### D. Metrics and release
- [ ] RAW_DATE_ONLY and ELIGIBLE_UNIVERSE populations remain separate.
- [ ] Integer population conservation and Decimal/round-trip CSV/JSON parity pass.
- [ ] +2%, +5%, +10%, +15%, +20% results are reported separately by horizon.
- [ ] Precision, recall, false positives, missed movers, sample sizes and confidence/limitations are disclosed.
- [ ] Gross target-touch is separate from cost-aware replay.
- [ ] All mandatory gates PASS; blockers empty; no UNKNOWN remains in a required input.
- [ ] Only then may the fixed-window backtest be considered, subject to separate authorization.

## 6. High-impact work queue (60–100 first)
| Priority | Work item | Impact | Part-16 disposition |
|---|---|---:|---|
| P1 | Resolve lawful data-use/permission gate | 100 | BLOCKER; no contact/request initiated |
| P2 | Recover frozen manifest's exact 20 warm-up dates and 30-key map | 100 | Checklist created; manifest evidence still required |
| P3 | Establish dated PIT MII and SYMBOL/SERIES/ISIN continuity | 100 | UNKNOWN; no substitute |
| P4 | Establish versioned exchange session spine and exact horizon joins | 100 | Acceptance criteria defined; not implemented |
| P5 | Obtain/validate admissible raw 30-session originals | 100 | 0/30 evidenced; no acquisition performed |
| P6 | Strict DATE1 fail-closed implementation and network-free tests | 100 | Design only; separate code/test authorization required |
| P7 | Matured-label, no-lookahead and Decimal parity verification | 100 | Blocked on upstream evidence |
| Deferred | Low-impact tuning or unrelated Engine A–E rebuild | 1–40 | Deferred / prohibited duplicate work |

## 7. Part-16 outcome and non-actions
- Evidence gap register and gate-by-gate acceptance checklist created.
- January window explicitly distinguished from Part-94's separate 198/200 February–November canonical archive.
- No exact warm-up dates invented.
- No Library or GitHub source evidence was promoted beyond what was actually retrieved.
- No NSE requests, scraping, downloads, endpoint probing, permission requests or external contact.
- No tests run, no code/config/workflow edits, no dispatch, merge, deployment or backtest.
- ₹0; no paid API; no synthetic research rows or fabricated timestamps.

## 8. Current decision
`PART16_EVIDENCE_REGISTER_COMPLETE__JAN2026_RAW_0_OF_30__PIT_IDENTITY_AND_SESSION_SPINE_UNKNOWN__NSE_USE_PERMISSION_UNRESOLVED__FIXED_BACKTEST_BLOCKED`

Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE remain unchanged. UNKNOWN is neither PASS nor FAIL.

## 9. Next permitted action
Read the exact frozen 30-session manifest and extract its 20 warm-up date keys without changing it; then build a date-key-only reconciliation checklist. Do not access/download NSE data or run the backtest while the permission gate remains unresolved.
