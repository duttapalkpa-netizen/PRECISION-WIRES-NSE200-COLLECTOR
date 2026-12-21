# PRECISION-WIRES V11.3 — Research Verification 107, Part-49
**Date:** 21-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — Fixed Rolling Backtest and Continuous Improvement Rule  
**Scope:** Read-only integrity audit of Part-48 research-only fold eligibility helper: duplicate pre-cutoff rows, unknown/malformed availability revisions, row-conservation observability, and deterministic next-test boundary. No source/test code edits, test execution, workflow dispatch, production integration, NSE access or backtest.

## Decision
`PART49_RESEARCH_HELPER_DUPLICATE_AND_UNKNOWN_REVISION_BEHAVIOUR_STATICALLY_REVIEWED__ROW_CONSERVATION_NOT_IMPLEMENTED__DIRECT_TESTS_PENDING_SEPARATE_AUTHORIZATION__FIXED_BACKTEST_BLOCKED`

## 1. Mandatory continuity preflight and PASS reuse
- Re-read main Master Continuity Ledger at blob `72c9fe1bc9f74ad935a028995cf51c797f595a73`, through Part-48; checked Part-48 research branch ledger blob `c667706987feea8ccab1d7a77a9225d14a972d2d`.
- Re-read Part-47 report blob `91ed85fffd80d3a4b29ae70efa6ebe1df2073fbf`, Part-48 implementation report blob `4a007f53406697d29abedbcbb895472575b7de2d`, Part-48 isolated offline report blob `2eacb8844211fc8c5fdb03b9a085916740f1ea0e`, and both Part-48 QA JSONs.
- Re-read exact Part-48 helper blob `a23695f415dc2901562e6a00c42886229a35fe46` and test blob `94b23c913b7a977c27f680b5e36253aab9030b17`.
- Library semantic search reused Mother File Continuation 1–53, Research Verification 106 Part-94 raw-session recovery and Part-34 symbol/series/ISIN reconciliation. No accepted raw archive, prior PASS, 200-session panel, Engine A–E, CORE-672 or selector work was rebuilt.
- New branch: `research-only/part49-fold-integrity-audit`, based on Part-48 branch head `43e987e5755137a551eb0471ce5cf9a02c0b9db8`.

## 2. Part-48 helper behaviour — static source review
Exact inspected helper: `pipeline/fold_label_eligibility_research.py`, blob `a23695f415dc2901562e6a00c42886229a35fe46`.

### Duplicate expected-session rows
- The helper collects all rows whose `session_date` is in the exact expected-session set.
- A row with a valid availability timestamp at or before the fold cutoff is included in the per-session count.
- If an expected session has two or more eligible pre-cutoff rows, the count is not exactly one; the helper returns `INCOMPLETE_SOURCE`, reason `MISSING_OR_DUPLICATE_EXPECTED_SESSION`, and leaves `target=null`.
- This is fail-closed; identical duplicate rows are not silently deduplicated.
- A post-cutoff revision is ignored before eligible counts are computed. A single valid pre-cutoff row plus a later revision therefore retains the closed-fold label, as already exercised by PF12.
- No direct Part-48 test separately asserts two pre-cutoff rows for the same expected session, nor duplicate content conflict semantics.

### Unknown or malformed availability revision
- `_timestamp()` returns null for missing, blank, malformed, or timezone-naive timestamp strings.
- During the first pass over expected-session rows, any such timestamp causes immediate `AVAILABILITY_UNKNOWN` with null target, even if another row for that session has a valid pre-cutoff timestamp.
- This is conservative and prevents an unknown revision from being silently ignored or used to overwrite a known observation.
- The current PF11 tests a single row with unknown availability, not an unknown-timestamp revision coexisting with a valid row, and not malformed/naive timestamp variants.
- A known post-cutoff revision is ignored. An unknown revision cannot safely be classified as pre- or post-cutoff and remains UNKNOWN.

### Row-conservation observability
- The helper evaluates one fold/horizon and returns one state/target/reason object.
- It does not accept a complete candidate population with stable row IDs, emit per-input dispositions, or calculate counts for eligible, immature, incomplete, unknown, post-cutoff, identity/action/source quarantine and out-of-scope rows.
- Consequently, this helper alone cannot demonstrate integer conservation such as `input_candidates = eligible + all mutually-exclusive exclusion buckets`.
- Rows outside the exact expected-session set are intentionally ignored to preserve closed-fold invariance. A caller-level audit must count them as out-of-scope/after-cutoff rather than silently dropping them from a wider candidate ledger.
- This is a scope/observability limitation, not proof that any current production dataset rows were lost.

## 3. Additional static edge findings
- A row with a missing, malformed or non-string `session_date` does not match the expected-session set and is ignored by this single-fold helper. It must be captured by an upstream stable-key/input-validation layer if full candidate conservation is required.
- Duplicate pre-cutoff rows are quarantined as a whole expected session; the helper does not choose a “latest” row, which is appropriate absent a separately validated revision-order contract.
- The helper accepts `high_return_pct` through Python `float()`; booleans are float-coercible. A future input-contract test should explicitly reject boolean/non-numeric outcome types rather than interpret them as returns.
- `expected_sessions` are caller-supplied. This helper validates count, uniqueness and ascending order, but does not independently prove the list is the official exchange-wide session spine. Do not promote helper PASS into exchange-calendar validation.

## 4. Part-49 direct test matrix — specified, NOT implemented or run
| ID | Fixture | Required outcome |
|---|---|---|
| DUP01 | Two distinct pre-cutoff rows for one expected session | `INCOMPLETE_SOURCE`, null target |
| DUP02 | Byte/value-identical duplicate pre-cutoff rows | Still `INCOMPLETE_SOURCE`; no silent deduplication |
| DUP03 | One pre-cutoff row plus one known post-cutoff revision | Same result as the closed-fold pre-cutoff baseline |
| DUP04 | Two pre-cutoff rows plus a later revision | Remain incomplete; later revision cannot repair conflict |
| UNK01 | Valid pre-cutoff row plus same-session revision with missing timestamp | `AVAILABILITY_UNKNOWN`, null target |
| UNK02 | Valid pre-cutoff row plus malformed timestamp revision | `AVAILABILITY_UNKNOWN`, null target |
| UNK03 | Naive timestamp without timezone | `AVAILABILITY_UNKNOWN`, null target |
| UNK04 | Unknown timestamp on another expected session | Whole horizon remains UNKNOWN, not numeric |
| ROW01 | Stable candidate IDs with all reason buckets | Every input row has exactly one disposition |
| ROW02 | Reconcile eligible + mutually-exclusive exclusion buckets | Exact integer conservation; zero unexplained rows |
| ROW03 | Out-of-expected-session/future rows | Count as out-of-scope; no change to closed-fold label |
| KEY01 | Missing/non-string session date or stable row key | Explicit invalid-key quarantine, not silent disappearance |
| VAL01 | Boolean, NaN, infinity, malformed and null return values | No numeric label; reason-coded invalid outcome |
| VAL02 | Numeric finite return below/at/above threshold | Correct 0/1 only after maturity and all validations |

Synthetic fixtures are allowed only inside isolated unit tests. They are not market observations, training rows, backtest evidence, watchlist candidates or performance denominators.

## 5. Acceptance contract for a later authorized test-only implementation
1. Keep the Part-48 pure helper and existing PF01–PF12 suite unchanged unless a separately reviewed defect requires a minimal correction.
2. Add direct tests for duplicate pre-cutoff rows and unknown-timestamp revisions first; retain UNKNOWN as neither PASS nor FAIL.
3. Implement row-conservation in a separate caller-level audit/reconciliation layer, not by pretending the one-row helper already has population accounting.
4. Require stable candidate/security/session/revision identifiers and mutually-exclusive disposition buckets; publish input count, each bucket count, eligible count, and unexplained count.
5. Keep out-of-scope future rows counted outside the fold population while proving they cannot mutate a closed fold.
6. Reject malformed keys and boolean/non-finite outcomes explicitly.
7. Keep official exchange session-spine validation, PIT active/eligible membership, historical ISIN continuity, and source-vintage provenance as independent gates.
8. Do not wire the research-only helper into production or alter `walk_forward_backtest.py` without separate production approval.

## 6. Current project blockers — carried forward, not repeated
- Fixed Rolling Backtest: BLOCKED / NOT RUN.
- PIT active/eligible membership and historical ISIN continuity: 0 accepted / BLOCKED; Part-34's 2,958/3,001 exact current-master symbol+series matches are not dated membership or historical ISIN continuity.
- NSE downstream simulation/backtest-use permission: UNRESOLVED / HARD GATE.
- Part-94 raw archive: 198/200 independently verified; two original raw files remain UNKNOWN. Do not substitute expected hashes for raw bytes.
- Session-spine semantic acceptance and lawful data-use permission remain separate from raw-byte hash integrity.
- No 2%–20% precision, recall, hit-rate, profitability or candidate-release claim is accepted.
- Part-48's 14/14 offline mirror test result is reusable as a local research-only result, not a hosted GitHub Actions run or production-path validation. Earlier push runs showing failure with zero jobs are not PF test failures and do not establish test success either.

## 7. Non-actions and invariants
- Part-49 is read-only static audit and documentation only: source edits 0; test edits 0; tests executed 0.
- Workflow dispatch 0; backtest 0; NSE requests/downloads/processing 0; external contact 0; spend ₹0.
- No main merge, PR, production integration, candidate release or selector change.
- Production Selector, `RANKING_SCORE`, `+1 PRESSURE_FADE`, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
- No synthetic research rows, fabricated timestamps, guessed mappings, proxy promotion, forward-fill or imputation. UNKNOWN is neither PASS nor FAIL.

## 8. Next highest-impact action
After explicit test-only authorization, add the narrow isolated duplicate/unknown-revision regression assertions (DUP01–DUP04, UNK01–UNK04), then build a caller-level row-conservation specification and tests. Do not start the Fixed Rolling Backtest until the independent session-spine, PIT/ISIN and NSE downstream-use permission gates are accepted.

## 9. Final decision
Part-49 confirms by static inspection that duplicate pre-cutoff observations fail closed and unknown/malformed availability causes UNKNOWN. However, direct edge-case regression assertions are absent, and row-conservation is not implemented by the one-fold helper. The work is recorded as an audit finding, not a code/test PASS. Fixed Rolling Backtest remains BLOCKED / NOT RUN.
