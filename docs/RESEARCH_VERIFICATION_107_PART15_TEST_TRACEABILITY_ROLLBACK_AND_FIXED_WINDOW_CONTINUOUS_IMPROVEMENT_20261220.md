# PRECISION-WIRES V11.3 — Research Verification 107, Part-15
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Scope:** Independent cross-review of Part-14's network-free unit-test specification and fail-closed patch plan; traceability, acceptance states, rollback/stop conditions, and fixed-window Continuous Improvement Rule. Design/review only.

## Decision
`PART15_PART14_TEST_TRACEABILITY_AND_ROLLBACK_REVIEW_COMPLETE__DESIGN_ONLY__NO_TEST_RUN_OR_CODE_CHANGE__JAN2026_FIXED_BACKTEST_BLOCKED`

## 1. Mandatory continuity preflight
- Re-fetched current Master Continuity Ledger; pre-Part-15 blob SHA-1: `d3a11cc7010e1d718068c71782199a7b8fc5dad3`.
- Re-fetched Part-14 report blob SHA-1 `1b037433a263d49a0b2cca1c6614ce0942c328c9` and QA blob SHA-1 `41d055a8104998e0bb660b16ef4c0fc6a932b1a2`; all three read-backs contained the expected Part-14 decision.
- Reused Part-94 raw archive reconciliation: 198/200 canonical raw sessions verified; two remain UNKNOWN. Reused Parts-10–14 label, permission, parser and fail-closed design findings. No 200-session rebuild, no Engine A–E/CORE-672 rebuild, no repeat of the 188/200 or 198/200 byte audits, and no repeat of Part-11's H+5=613 parser reconciliation.
- January-2026 Week-2 remains frozen: 20 warm-up + 5 cutoffs (05–09 Jan) + 5 forward-maturity sessions (12–16 Jan) = 30 sessions. The Jan-window raw files remain 0/30; PIT MII/ISIN continuity and exact exchange-session spine are not established.
- NSE automated-collection and simulation-use permission remains unresolved. No NSE requests, data acquisition, endpoint probing, external contact or workflow dispatch.

## 2. Part-14 test-specification cross-review

### 2.1 Traceability and required outcome mapping
| Test IDs | Contract under review | Patch-plan phase | Required result on violation |
|---|---|---|---|
| D01 | Single valid DATE1 equals requested/manifest date | Phase 1, then Phase 2 | Date identity may PASS; schema remains independent |
| D02–D05 | Missing, blank, unparseable or mixed blank/date rows | Phase 1 | UNKNOWN/REJECT; no filename substitution |
| D06–D07 | Mismatched or multiple embedded dates | Phase 1–2 | FAIL / hard reject |
| D08–D09 | Header normalization and ambiguous date syntax | Phase 1 | Normalize header only; ambiguous value UNKNOWN/REJECT |
| D10–D12 | Expected-date validator, legacy date absence, schema failure | Phase 2 | Independent date/schema states; mandatory gate blocks |
| C01–C02 | Cache date mismatch or missing date despite matching hash | Phase 2 | Cache reject; hash PASS cannot override date UNKNOWN |
| C03–C05 | Filename/manifest/raw-date parity | Phase 2–3 | Exact identity required; contradiction FAIL |
| C06–C08 | Calendar validity, holiday duplicate and duplicate session | Phase 3 | Reject / unique-session gate FAIL |
| C09–C11 | Missing/extra manifest files, premature builder date, row/key loss | Phase 3 | UNKNOWN/BLOCKED or FAIL on proven contradiction |
| C12 | Explicit special-session calendar fixture | Phase 3 | Accept only with pinned calendar evidence |
| L01–L03 | Exact T+1/T+3/T+5 mapping | Phase 4 | Exact session-key match only |
| L04–L06 | Missing middle session, partial maturity, missing exchange spine | Phase 4 | UNKNOWN/CENSORED; no horizon compression |
| L07 | High-touch vs terminal T+h outcome | Phase 4 | Distinct fields and independent outcomes |
| L08–L09 | No-lookahead and matured-only training | Phase 4 | FAIL / leakage block |
| L10–L11 | PIT SYMBOL/SERIES/ISIN and corporate-action continuity | Phase 4 | UNKNOWN; no guessed identity |
| L12 | Reordered/duplicate symbol-session rows | Phase 4 | Order invariant; duplicate key fails |
| Numeric/population assertions | Decimal parity, denominator conservation and threshold precision | Phase 5 | FAIL / BLOCKED on mismatch |
| Network sentinel assertions | No socket/HTTP/DNS path in unit-test execution | Phase 0, 5 | Any attempted network access fails test immediately |

### 2.2 Review clarifications added
1. **Three-valued state model:** PASS = evidence satisfies the gate; FAIL = evidence contradicts/violates it; UNKNOWN = evidence absent, incomplete or not interpretable. Mandatory UNKNOWN blocks release but must not be relabelled FAIL.
2. **Separate validation dimensions:** raw hash integrity, schema validity, source-date identity, manifest parity and exchange-calendar validity must remain separate fields. One PASS cannot mask another UNKNOWN/FAIL.
3. **All-row date assertion:** date validation applies to every data row, not a sample. A 100-row schema sample may be retained for a bounded schema check but cannot establish full-file date correctness.
4. **No silent mutation:** header normalization may normalize column labels; it must not rewrite raw DATE1 values, fill missing dates, discard conflicting rows or relabel data.
5. **Cache is not a trust boundary:** cached bytes must pass the same strict source-date, schema, expected-date, manifest and calendar gates as fresh bytes. A matching hash proves byte identity only against the referenced digest.
6. **Population conservation:** retain separately named populations for Top-30 precision, RAW_DATE_ONLY recall/base-rate and eligible-universe outputs. No denominator substitution; excluded and UNKNOWN rows must reconcile.
7. **Calendar provenance:** the exchange-session calendar must be versioned and sourced. A synthetic calendar fixture is permitted only in isolated unit tests, never as evidence for the real Jan-2026 session spine.
8. **High-touch vs terminal close:** these are separate outcome definitions. The chosen metric must be named in output; no mixing in one target-hit numerator.
9. **Network isolation:** patching only `requests.get` is insufficient. All socket/HTTP adapters used by the project must be fail-fast blocked; test harness must not import a path that silently makes live network calls.
10. **Mutation proof:** once implementation is separately authorized, negative/mutation checks must demonstrate that each known Part-13 fail-open route is rejected. No mutation or test was run in Part-15.

## 3. Fail-closed patch plan traceability and rollback conditions
| Phase | Expected change boundary | Mandatory acceptance | Stop/rollback condition |
|---|---|---|---|
| 0 Authorization/baseline | Pin audited blobs and isolate research branch only after authorization | Permission/use gate resolved; baseline hashes captured | No authorization or unresolved permission: do not edit/run |
| 1 Source-date parser | Pure parser; strict documented formats; no filename fallback | D01–D09 pass; missing/mixed/ambiguous source date rejected | Any fabricated/substituted date or ambiguous acceptance: stop |
| 2 Validators/cache | Full, legacy and cache validators share date identity gate | D10–D12, C01–C02 pass; independent status fields | Cache bypass or expected_stamp unused: stop and revert isolated patch |
| 3 Builder/QA | Date derived only from validated source; one-to-one session reconciliation | C03–C12 pass; row/key and session conservation | Filename-derived DATE, hidden dedup, unexplained row loss: stop |
| 4 Exact-session labels | Exchange-wide spine and exact T+1/T+3/T+5 joins | L01–L12 pass; maturity/no-lookahead/PIT gates | Shift compression, partial numeric horizon, identity guess: stop |
| 5 Offline release QA | Network-blocked suite, parity, population and reproducibility report | All mandatory gates PASS; zero blockers and zero UNKNOWN | Any test failure, UNKNOWN, parity gap or network attempt: BLOCKED; no release |

Rollback here means reverting only an authorized isolated research-branch patch to the recorded pre-change blob, then verifying the branch diff and source hashes. It does **not** authorize default-branch writes, production deployment, workflow dispatch or data acquisition. If rollback cannot be independently verified, freeze the branch and report BLOCKED; do not force-push or overwrite evidence.

## 4. Fixed Rolling Backtest and Continuous Improvement Rule — frozen January 2026 Week-2

### 4.1 Frozen evaluation design
- Keep the exact chronological window unchanged: 20 verified warm-up sessions, five signal cutoffs (05–09 Jan 2026), five forward-maturity sessions (12–16 Jan 2026).
- Do not slide cutoffs, replace dates, select a more favourable week, tune thresholds on evaluation outcomes, or compress missing sessions.
- Require original raw bytes and provenance for every required session; exact byte-size, SHA-256, embedded DATE1, schema, manifest and calendar reconciliation.
- Require cutoff-available point-in-time membership and SYMBOL+SERIES+ISIN continuity, plus source-vintage/publication-time evidence.
- Require fully matured exact-session H+1/H+3/H+5 outcomes; no partial horizon and no look-ahead.
- Preserve distinct RAW_DATE_ONLY and ELIGIBLE_UNIVERSE populations and reconcile integer conservation. CSV/JSON metrics must match under the pinned Decimal/round-trip policy.
- Report target-hit rates separately for +2%, +5%, +10%, +15%, +20% and each horizon. Gross high-touch target hit is not a cost-adjusted profitable trade return. Cost-aware replay remains a separate track requiring its own explicit assumptions and authorization.
- Report precision, recall, false positives, missed movers, sample size, maturity counts and confidence/limitations; if the gate fails, report BLOCKED/UNKNOWN rather than forcing candidate names or rates.

### 4.2 Continuous-improvement loop
1. **Observe:** capture only verified source data, cutoff, source vintage and exact session identity.
2. **Classify:** tag every issue as PASS, FAIL or UNKNOWN; record root cause only when supported by evidence.
3. **Score:** prioritize 60–100/100 impact on mover detection, data integrity or leakage prevention; defer low-impact work unless it protects a mandatory gate.
4. **Correct:** prepare a minimal isolated change proposal with linked regression tests; no production edit without separate approval.
5. **Verify:** network-free tests first; then independently authorized data/permission gates; only then consider a frozen evaluation run.
6. **Learn:** append the outcome, rejected hypothesis, missed-mover lesson and exact evidence identifiers to the ledger; never rewrite historical results.
7. **Promote:** candidate release only when all required data, identity, maturity, parity and permission gates PASS. Otherwise remain blocked.

### 4.3 Current blockers and no-go decision
- Part-94 broader canonical raw set: 198/200 verified; two dates remain UNKNOWN: 2026-02-01 and 2026-11-08. This is separate from the Jan-2026 Week-2 evaluation window.
- Jan-2026 Week-2 raw originals: 0/30.
- PIT MII/ISIN continuity: NOT ESTABLISHED.
- Exchange-wide exact-session spine: NOT ACCEPTED.
- NSE collection and simulation-use permission: UNRESOLVED.
- Fixed Rolling Backtest: BLOCKED / NOT RUN.
- Prospective 2%–20% mover accuracy: UNKNOWN / NOT ACCEPTED.

**Decision:** Do not execute the January-2026 Fixed Rolling Backtest, do not collect NSE data, and do not implement the patch in this part. Continue with offline design/review only until the independent permission and evidence gates are resolved.

## 5. Part-15 deliverables and execution boundary
- Part-14's 36 test cases have been cross-mapped to patch phases, expected outcomes and stop conditions.
- Clarifications added for all-row DATE1 validation, three-state semantics, independent validation dimensions, cache parity, population conservation, calendar provenance, outcome separation, network isolation and mutation proof.
- Patch phases now have explicit acceptance and rollback/stop conditions.
- Fixed Rolling Backtest and Continuous Improvement Rule has been restated as a frozen, no-lookahead, matured-only, evidence-gated process.
- No tests implemented or executed; no production or research source code changed; no workflow dispatch, merge, deployment, NSE request/download or external contact.

## 6. Invariants
₹0; free/official sources only; no paid API; no external contact; no synthetic research rows, fabricated timestamps, guessed mappings, forward-fill, filename-date substitution or proxy substitution. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.

## 7. Next permitted priority
Prepare a permission-independent evidence gap register and exact-session data acceptance checklist for the frozen Jan-2026 window, without downloading or processing restricted NSE website content. Reassess acquisition only if applicable authoritative use permission becomes available. Any code edit/test run still requires separate explicit authorization.
