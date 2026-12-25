# PRECISION-WIRES V11.3 — Research Verification 107, Part-14
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Scope:** Research-only design review of a network-free unit-test specification and a fail-closed patch plan, based on Part-13 static audit. No production code changes, no tests executed, no workflow dispatched.

## Decision
`PART14_NETWORK_FREE_TEST_SPEC_AND_FAIL_CLOSED_PATCH_PLAN_REVIEWED__DESIGN_ONLY__NO_CODE_CHANGE__NSE_PERMISSION_UNRESOLVED__BACKTEST_BLOCKED`

## 1. Continuity preflight and evidence reused
- Read current GitHub Master Continuity Ledger (pre-Part-14 blob SHA-1 `b529d76495a739a1ccff0ba3d554810caff59296`) and fetched Part-13 report (blob `299d843bae2e47b34bcf4304b1fd00ad06b63341`) and QA (blob `a95806a45889a8e1d37a069f5731b245a2bb12b1`).
- Reused Part-10 exact-session contract, Part-11 round-trip float reconciliation (H+5 numerator 613), Part-12 NSE permission gate and Part-13 source review. No repeat of the 188/200 raw-file audit, 613 parser reconciliation, Engine A–E or CORE-672.
- Source identities remain those audited in Part-13: collector `1450b0ad5f577187c426f4be42cf9e65fce1d816`; builder `a5677a5f3d8a32f20e2e97a6593269f1127eb1d8`; dataset QA `35bc5d1961fe726ccb005751f4de1ce4d3b20ae5`; label pipeline `d085f7a2d35a88b4c4eaba65144a429a06961b09`.
- Frozen Jan-2026 Week-2 window remains 20 warm-up + 5 cutoffs (05–09 Jan) + 5 forward sessions (12–16 Jan) = 30 sessions. Official raw files 0/30; PIT MII/ISIN not established; fixed backtest BLOCKED/NOT RUN.
- NSE automated-collection and simulation-use permission remains unresolved. No NSE request, endpoint probing, data collection, permission request or external contact was performed.

## 2. Network-free unit-test specification (design only)

### 2.1 Test boundary and isolation
- Tests MUST execute entirely offline against in-memory byte strings, temporary directories and explicitly synthetic **test fixtures only**. Fixtures are never research observations, training data, backtest rows or evidence of NSE behaviour.
- Network access MUST be made impossible, not merely unused: patch/replace `requests.Session`, `requests.get`, `urllib.request.urlopen`, socket connection entry points and project HTTP adapters with fail-fast sentinels that raise an assertion if invoked. Tests must not call DNS, NSE hosts, public endpoints, GitHub APIs or workflow dispatch.
- Use deterministic fixed dates and a tiny explicitly declared exchange-calendar fixture. No system-current-date dependency, random fixture values, sleep, retries, or external package download.
- Assert that test setup and teardown leave production files, repository worktree, environment network configuration and workflow state untouched. The tests are not to be implemented or run in Part-14.

### 2.2 DATE1 parsing and raw-payload identity cases
| ID | Synthetic fixture / condition | Required assertion |
|---|---|---|
| D01 | Valid single embedded DATE1 equals requested date | Accept date identity only; schema checks remain separate |
| D02 | DATE1 column absent | Reject payload; classify source-date evidence UNKNOWN; never insert filename date |
| D03 | DATE1 present but all blank/whitespace | Reject / UNKNOWN; no requested-stamp substitution |
| D04 | DATE1 values all unparseable | Reject / UNKNOWN |
| D05 | Mixed valid and blank/unparseable DATE1 rows | Reject entire file; do not silently drop or fill rows |
| D06 | One embedded date differs from requested date | Hard reject date mismatch |
| D07 | More than one distinct embedded date | Hard reject mixed-date payload |
| D08 | Header has leading/trailing whitespace or known UDiFF spelling | Normalize header name only; preserve original date values and still enforce D02–D07 |
| D09 | Date string is ambiguous/locale-dependent | Reject / UNKNOWN unless an explicitly documented strict format parses unambiguously |
| D10 | Expected stamp supplied to full-delivery validator but embedded date differs | Validator must reject; expected-date argument must be semantically used |
| D11 | Legacy-format payload has no independently verifiable source date | Reject / UNKNOWN for date-gated ingestion; legacy schema validity cannot imply date validity |
| D12 | Correct date but invalid schema/numeric fields | Reject on schema gate; date PASS cannot override other gates |

### 2.3 Cache, builder and manifest reconciliation
| ID | Condition | Required assertion |
|---|---|---|
| C01 | Cached bytes match requested filename but embedded DATE1 differs | Cache miss/reject; never trust filename |
| C02 | Cached bytes match hash but embedded date is missing | Hash integrity PASS does not make date identity PASS; reject/UNKNOWN |
| C03 | Filename date, manifest date, embedded date and calendar session all agree | Date identity eligible to pass |
| C04 | Filename date differs from manifest date | Reject manifest/file identity |
| C05 | Embedded date differs from either filename or manifest | Reject |
| C06 | Requested date is not a valid exchange session in frozen calendar | Reject as non-session; do not relabel previous-session data |
| C07 | Duplicate prior-session payload appears under holiday filename | Preserve duplicate/date conflict and reject; do not deduplicate into apparent valid session |
| C08 | Same exchange session appears twice under different files | Fail uniqueness gate; report both source identities |
| C09 | Manifest entry has no raw file, or raw file has no manifest entry | Incomplete population; UNKNOWN/BLOCKED, no silent omission |
| C10 | Processed DATE is proposed from filename before raw-date validation | Builder must not publish; source identity must pass first |
| C11 | Raw-to-processed row counts/keys do not conserve | Fail QA; no hidden deduplication that erases date conflicts |
| C12 | Calendar contains an explicitly declared special session | Accept only when the fixture's versioned calendar explicitly marks it as a session |

### 2.4 Exact exchange-session labels and maturity
| ID | Condition | Required assertion |
|---|---|---|
| L01 | Complete symbol observations at exchange sessions T, T+1 | H+1 maps to exact next exchange session |
| L02 | Complete T+1, T+2, T+3 | H+3 maps to exact third exchange session |
| L03 | Complete T+1…T+5 | H+5 maps to exact fifth exchange session |
| L04 | Symbol missing T+2 but has T+3 | Do not compress T+3 into T+2; affected horizon UNKNOWN/CENSORED |
| L05 | Partial future horizon at dataset end | No numeric label; UNKNOWN/CENSORED until full maturity |
| L06 | T+1/T+3/T+5 session absent from the exchange-wide spine | Hard gate; no per-symbol shift fallback |
| L07 | High-touch maximum future close vs terminal T+h close | Store/compute as distinct outcome definitions; never conflate |
| L08 | Label uses observation published after cutoff | No-lookahead test must fail |
| L09 | Training sample includes an outcome not fully matured before cutoff | Reject sample / leakage |
| L10 | PIT SYMBOL+SERIES+ISIN mapping absent or ambiguous at cutoff | Identity UNKNOWN; exclude from accepted label population |
| L11 | Corporate action or symbol continuity evidence is missing | Do not infer continuity; affected observation UNKNOWN |
| L12 | Reordered or duplicated symbol-session rows | Deterministic key reconciliation; duplicates fail, order cannot alter labels |

### 2.5 Numeric parity, denominator conservation and status semantics
- Parse/serialize numeric outputs using an explicitly pinned round-trip/Decimal policy. Values such as `19.999999999999996` must remain below 20; no binary-float rounding-up.
- Reconcile CSV and JSON numerator, denominator, threshold, precision, recall, base rate and lift exactly under the declared numeric policy. Retain Part-11's established H+5 numerator 613; do not reopen that resolved parser issue absent new contradictory evidence.
- Enforce integer conservation: eligible + excluded + UNKNOWN partitions reconcile to the declared source population; no denominator substitution between Top-30 precision population, RAW_DATE_ONLY population and eligible-universe export.
- UNKNOWN, FAIL and PASS are three distinct states. Missing evidence is UNKNOWN/BLOCKED, not a pass and not automatically a proven data defect. Explicit contradiction/invalidity is FAIL. Release is denied for either mandatory UNKNOWN or FAIL.

### 2.6 Test suite acceptance
- Every case D01–D12, C01–C12 and L01–L12 has a deterministic test name, fixture, expected state, and assertion.
- Test harness proves network sentinels are active by invoking a sentinel directly and asserting it raises; actual collector/network code is never invoked.
- Test run report must include Python/runtime/dependency versions, command, exit code, test count, pass/fail/error/skip counts, stdout/stderr digest and source commit. No PASS may be claimed until a separately authorized implementation and test run actually occur.
- Unit-test PASS is necessary but insufficient: source permission, PIT identity, raw-data completeness, exchange-calendar and downstream-use gates remain independent.

## 3. Fail-closed patch plan (proposed, not authorized or implemented)

### Phase 0 — authorization and baseline freeze
1. Keep current default-branch source blobs and Part-13 audit identities pinned.
2. Do not collect or simulate with NSE website content while Part-12 permission/use gate remains unresolved.
3. Require separate explicit user authorization before any code edit, test execution against project code, workflow dispatch, merge or production integration.
4. No changes to Engine A–E, CORE-672, Production Selector, RANKING_SCORE or +1 PRESSURE_FADE.

### Phase 1 — strict source-date parser contract
1. Add a single pure parser that accepts only documented source date fields and strict formats; it returns either one normalized source date or a typed UNKNOWN/invalid result.
2. Missing, blank, unparseable, mixed or ambiguous source dates must never be filled from requested filename stamp.
3. Require every non-empty source row to carry a parseable date and all rows to agree with the one requested/manifest date.
4. Keep filename stamp as an expectation only, never as evidence of source date.

### Phase 2 — validators and cache gate
1. Make full-delivery validator compare embedded date to expected date, not just schema/sample numeric fields.
2. Make legacy validator return date identity separately; legacy schema PASS cannot satisfy date gate without embedded date evidence.
3. Route cached files through the same byte-hash, schema, strict source-date and expected-date validation as fresh files.
4. Separate status fields: hash_integrity, schema_validity, source_date_identity, manifest_parity and calendar_session_validity. Do not collapse into one boolean.

### Phase 3 — builder and dataset QA
1. Builder may derive processed DATE only from validated embedded source date after all source rows agree.
2. Do not overwrite DATE1 with filename stamp; do not deduplicate away conflicting dates or repeated-session evidence.
3. QA must reconcile every manifest entry ↔ filename ↔ raw embedded date ↔ versioned exchange calendar ↔ processed session.
4. Require one-to-one unique session membership and row/key conservation; report missing, extra, duplicate and contradictory files explicitly.
5. Calendar version/source and special-session declarations must be pinned in the manifest.

### Phase 4 — exact-session label engine
1. Construct one exchange-wide ordered session spine from the accepted versioned calendar.
2. Map each cutoff to exact T+1/T+3/T+5 session keys; join per symbol on exact dates, never per-symbol shift compression.
3. Missing symbol-session or incomplete horizon yields UNKNOWN/CENSORED, never partial numeric label.
4. Preserve distinct high-touch maximum and terminal T+h outcomes.
5. Enforce cutoff-available PIT SYMBOL+SERIES+ISIN and source-vintage evidence; train only on fully matured labels available strictly before cutoff.

### Phase 5 — offline verification and release gates
1. Run the fully network-blocked unit suite only after separate authorization; capture deterministic logs and hashes.
2. Run mutation/negative tests proving each fail-open route rejects, including missing date, cache bypass, builder substitution and duplicate holiday payload.
3. Run independent population, session-spine, maturity, no-lookahead, identity and Decimal parity QA.
4. Require all mandatory gates PASS, blockers empty, no UNKNOWN, manifest/source-vintage parity and reproducible read-back before considering a research-only candidate release.
5. Any failure returns BLOCKED; do not auto-retry network, substitute data, or dispatch workflow.

## 4. Stop conditions / explicit non-actions
- Part-14 did not edit source, tests, workflow YAML, configuration, secrets or production selector.
- No tests were executed; this is a reviewed specification and plan, not a runtime PASS.
- No GitHub Actions workflow was dispatched; no branch merge or deployment occurred.
- No NSE HTTP request, scraping, endpoint probing, file download or permission request occurred.
- No backtest, candidate release or prospective 2%–20% accuracy claim is authorized.
- ₹0 spend; no paid APIs; no external contact; no synthetic research rows, fabricated timestamps, guessed mappings, forward-fill or date relabelling.

## 5. Current status and next gate
| Gate | Status |
|---|---|
| Ledger + Part-13 report/QA read-back | PASS |
| Unit-test specification | DESIGNED / REVIEWED; NOT IMPLEMENTED |
| Fail-closed patch plan | DESIGNED / REVIEWED; NOT IMPLEMENTED |
| Network-free runtime tests | NOT RUN |
| Production code | UNCHANGED |
| NSE collection/simulation permission | UNRESOLVED |
| Jan-2026 raw originals | 0/30 |
| PIT MII/ISIN continuity | NOT ESTABLISHED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| Prospective 2%–20% mover accuracy | UNKNOWN / NOT ACCEPTED |

**Next permitted work:** retain this design as the review baseline. Any implementation/test execution requires separate explicit authorization and a resolved applicable permission gate. No production change is implied by this document.

## Invariants
₹0; free/official sources only; no external contact; UNKNOWN is neither PASS nor FAIL. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE remain unchanged.
