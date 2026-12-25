# PRECISION-WIRES V11.3 — Research Verification 107, Part-28
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Rule:** Fixed Rolling Backtest and Continuous Improvement Rule — January 2026 Week-2  
**Scope:** Permission-independent evidence-gap register and exact-session acceptance checklist. Documentation/reconciliation only; no raw-data acquisition, code edit, test execution, workflow dispatch or backtest.

## Decision
`PART28_FIXED_WINDOW_GAP_REGISTER_AND_ACCEPTANCE_CHECKLIST_COMPLETE__JAN2026_RAW_PIT_PERMISSION_AND_MATURITY_BLOCKED__NO_BACKTEST`

## 1. Mandatory continuity preflight and PASS reuse
- Re-read the current Master Continuity Acceptance Ledger (pre-update blob `9561ff256b6cb95ef0e1f5879d29285edd0b4c94`), Parts 21, 23, 24, 15 and 27, plus the original Part-2 requirements manifest.
- Reused Part-23's recovered date-key specification and Part-24's 16/16 cross-artifact parity PASS. Reused Part-21's frozen-window/CI rule and Part-27's workflow safety boundary.
- Library semantic search was performed for January Week-2 raw originals, PIT MII/ISIN, receipts and prior evidence-gap/checklist artifacts. Results surfaced older master archive/Mother File and previously known material; no new admissible January raw/PIT/permission evidence was surfaced in the bounded result. Duplicate Library search was not repeated.
- No Engine A–E, CORE-672, canonical Feb–Nov panel, Part-19 workbook, Part-28 DATE1 guard or any prior PASS artifact was rebuilt or rerun.

## 2. Frozen evaluation population — specification PASS only
- Original Part-2 manifest: 20 warm-up + 5 signal cutoffs + 5 forward keys = 30 distinct requirement dates.
- Warm-up: 2025-12-05, 08, 09, 10, 11, 12, 15, 16, 17, 18, 19, 22, 23, 24, 26, 29, 30, 31; 2026-01-01, 02.
- Signal cutoffs: 2026-01-05 through 2026-01-09.
- Part-21 Amendment A1 forward candidates: 2026-01-12, 13, 14, 16, 19. 15-Jan remains explicitly recorded as the official Capital Market holiday and is not relabelled as a session. 19-Jan is still a candidate only until original raw DATE1 and the authoritative exchange-session spine establish it.
- The frozen 30-key design and Part-24 16/16 metadata parity are accepted as specification evidence; they do not establish that any raw session was observed or accepted.

## 3. Evidence-gap register
| Gate | Required evidence / acceptance | Current evidence state | Release effect |
|---|---|---|---|
| G01 Frozen date keys | Original manifest and A1 parity | PASS — specification only | Does not admit raw data |
| G02 Original raw files | Original bytes for every one of 30 corrected date slots, exact file identity and source receipt | 0/30 evidenced in January workstream | BLOCK |
| G03 Provenance/vintage | Official source URL, retrieval receipt/time, publication/vintage semantics, original filename | NOT VERIFIED | BLOCK |
| G04 Byte integrity | Byte count and SHA-256 per original file, reconciled to manifest | NOT RUN / NOT VERIFIED | BLOCK |
| G05 Schema and row QA | Full schema, all-row DATE1, row count, null/blank checks and duplicate composite-key checks | NOT RUN | BLOCK |
| G06 Session identity | Filename date = manifest date = every-row DATE1 = versioned official session spine | NOT VERIFIED; 19-Jan remains candidate | BLOCK |
| G07 PIT membership | Date-aligned CM-MII evidence at each cutoff | UNKNOWN | BLOCK |
| G08 Security continuity | Exact SYMBOL + SERIES + ISIN and corporate-action continuity at cutoff | UNKNOWN | BLOCK |
| G09 Data-use permission | Authoritative basis resolving NSE website-data downstream historical simulation/backtest use | UNRESOLVED / BLOCKED | HARD STOP before collection or processing |
| G10 Label maturity | Exact exchange-wide session spine and matured H+1/H+3/H+5 per symbol | NOT VERIFIED | BLOCK |
| G11 No-lookahead | Source publication/vintage and PIT membership available at cutoff; outcomes mature before training cutoff | NOT VERIFIED | BLOCK |
| G12 Population/metric parity | Separate RAW_DATE_ONLY and ELIGIBLE_UNIVERSE denominators; integer conservation; Decimal/round-trip CSV/JSON parity | NOT RUN for Jan window | BLOCK |
| G13 Final acceptance | All mandatory gates PASS, no UNKNOWN/FAIL, blockers empty, reproducible artifacts | NOT SATISFIED | NO RELEASE |

**Interpretation:** UNKNOWN is missing/incomplete evidence, not a proven defect and not PASS. FAIL requires an observed contradiction. Mandatory UNKNOWN or FAIL prevents acceptance. No gap is closed by substituting Feb–Nov data, current master snapshots, symbol-only joins, filenames as source-date evidence, proxies, forward-fill or synthetic rows.

## 4. Exact-session data acceptance checklist
### A. Before any raw acquisition or processing
1. Resolve G09 with authoritative, applicable downstream-use permission. Until then, do not request, download, scrape, probe or process NSE website data for this simulation. No external contact or paid route is initiated under the current project constraints.
2. Freeze the corrected 30-key manifest version and retain the 15-Jan holiday audit record; keep 19-Jan provisional until official session evidence is available.
3. For each date, require an admissible source identity and source receipt/publication-vintage record. A search result, circular, filename or consolidated workbook is not original raw payload evidence.

### B. Per-file acceptance (only after G09 is resolved)
4. Preserve original bytes; record source URL, receipt/retrieval time, original filename, byte count and SHA-256.
5. Validate schema and numeric fields independently from date identity.
6. Validate every non-empty row: one parseable DATE1, all rows same date, and exact equality with filename date and manifest trade_date. Never fill DATE1 from filename.
7. Validate row count, blank/null fields, duplicate composite keys, and raw-to-processed key/row conservation. Keep literal source markers intact.
8. Validate the date against a versioned authoritative exchange-session calendar. Special sessions require explicit official session evidence; holidays/weekends cannot be silently admitted.
9. Reconcile one-to-one: manifest entry ↔ original file ↔ embedded DATE1 ↔ exchange session ↔ processed date. Record missing, extra, duplicate and contradictory items separately.

### C. PIT identity and label maturity
10. Require cutoff-aligned CM-MII membership and exact SYMBOL+SERIES+ISIN identity; current master or symbol-only matching is insufficient.
11. Establish corporate-action and symbol/series continuity from admissible dated evidence; unresolved mappings remain UNKNOWN.
12. Build one exchange-wide ordered session spine. Map each cutoff to exact T+1, T+3 and T+5 dates; do not use per-symbol shift compression.
13. Missing symbol-session or incomplete horizon becomes UNKNOWN/CENSORED. No partial numeric label, forward-fill or proxy.
14. Keep high-touch maximum and terminal T+h close as distinct outcome definitions.
15. Enforce cutoff-time no-lookahead and use only fully matured outcomes in training/evaluation.

### D. Evaluation and release
16. Preserve separate RAW_DATE_ONLY, Top-30 precision and ELIGIBLE_UNIVERSE populations; reconcile eligible + excluded + UNKNOWN counts to the source population.
17. Calculate 2%, 5%, 10%, 15%, 20% targets separately for H+1/H+3/H+5, with precision, recall, false positives, missed movers, sample size and confidence/limitations.
18. Keep gross target-touch statistics separate from cost-aware trade returns; do not infer net profitability without separately authorized and frozen execution assumptions.
19. Reconcile CSV/JSON numerators, denominators and metrics under pinned Decimal/round-trip rules. Preserve the previously reconciled Part-11 H+5 numerator 613; do not reopen absent contradictory evidence.
20. Release only if every mandatory gate is PASS, no UNKNOWN/FAIL remains, blockers are empty and all manifests/reports/artifact hashes reconcile. Otherwise report BLOCKED/UNKNOWN, not a performance percentage.

## 5. Continuous Improvement Rule
1. **Observe:** record only source-backed data, date, cutoff, publication vintage and exact session identity.
2. **Classify:** assign PASS, FAIL or UNKNOWN; state root cause only when evidence supports it.
3. **Prioritize:** score outcome/data-integrity/leakage impact 60–100 first; defer 1–40 unless a mandatory risk or acceptance gate requires it.
4. **Correct:** propose the smallest isolated research-only correction with linked deterministic regression tests; no production changes are implied.
5. **Verify:** first verify permission and evidence admissibility; then run authorized network-free tests; only then consider raw processing and fixed-window evaluation.
6. **Learn:** append missed-mover, false-positive, data-failure and rejected-hypothesis lessons with exact evidence identifiers; never overwrite historical outcomes.
7. **Promote:** no candidate release or accuracy claim until every acceptance gate passes.
8. **No rebuild:** Engine A–E and CORE-672 remain unchanged. Production Selector, RANKING_SCORE and +1 PRESSURE_FADE remain unchanged.

## 6. Priority queue after Part-28
| Next task | Priority | Admission condition |
|---|---:|---|
| Recover an exact-identity January raw/PIT artifact already retained in Library/GitHub, only if a new precise path/name/receipt is surfaced | 100 | Do not repeat broad searches; no raw processing while G09 unresolved |
| Obtain authoritative permission evidence through an already available, user-authorized route | 100 | No external contact or paid route under current constraints |
| Once G09 is resolved, validate 30 original files and PIT identity against the frozen manifest | 100 | All per-file evidence and PIT source available |
| Exact-session H+1/H+3/H+5 maturity and no-lookahead QA | 100 | Raw, session spine and PIT gates pass |
| Fixed Rolling Backtest and target-wise metrics | 100 | All mandatory gates PASS |
| Isolated workflow implementation/runtime test | 80 | Separate explicit authorization for code edits/test execution/dispatch; do not use unsafe collector/prospective workflows |

No further broad Library search is justified without a newly surfaced exact artifact identifier. The existing isolated UDiFF workflow is narrow but not a unified Part-14 network-free harness; Part-27's unsafe workflows remain excluded. This Part-28 does not authorize code edits, tests, workflow dispatch or data acquisition.

## 7. Final status
- Part-28 documentation and cross-reference checklist: COMPLETE.
- Frozen 30-date specification / A1 parity: PASS (reused; specification only).
- January raw: 0/30 evidenced.
- PIT MII / SYMBOL+SERIES+ISIN: UNKNOWN.
- NSE downstream simulation-use permission: UNRESOLVED / BLOCKED.
- Exact-session matured H+1/H+3/H+5: NOT VERIFIED.
- Fixed Rolling Backtest: BLOCKED / NOT RUN.
- Prospective 2%–20% performance: UNKNOWN / NOT ACCEPTED.
- No NSE request/download/scraping/endpoint probe, raw processing, test execution, workflow dispatch, code edit, backtest, external contact or spend occurred.

## Invariants
₹0; official/free sources only; no paid APIs; no external contact; no synthetic market rows, fabricated timestamps, guessed mappings, date relabelling, forward-fill, proxy labels or cross-window substitution. UNKNOWN is neither PASS nor FAIL. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
