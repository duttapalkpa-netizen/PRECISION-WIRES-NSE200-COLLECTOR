# PRECISION-WIRES V11.3 — Research Verification 107, Part-48
**Date:** 21-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — fixed rolling backtest label maturity and no-lookahead integrity  
**Scope:** Research-only fold eligibility implementation, PF01–PF12 test strengthening, isolated offline execution. No production integration and no workflow dispatch.

## Decision
`PART48_RESEARCH_ONLY_PF01_PF12_OFFLINE_MIRROR_14_OF_14_PASS__POST_CUTOFF_REVISION_INVARIANCE_ADDED__NO_PRODUCTION_OR_WORKFLOW_DISPATCH`

## 1. Continuity preflight and reuse
- Read the Master Continuity Ledger through Part-47 (blob `72c9fe1bc9f74ad935a028995cf51c797f595a73`) and Part-47 report (blob `91ed85fffd80d3a4b29ae70efa6ebe1df2073fbf`).
- Reused Parts 14, 26, 42–47 and existing exact-session/maturity findings. No prior PASS archive, 200-session dataset, Engine A–E, CORE-672 or selector work was rebuilt.
- All changes remained on `research-only/part48-pf01-pf12`; no production walk-forward source, production selector, ranking score, pressure-fade rule, Engine A–E or CORE-672 file was modified.

## 2. Research-only implementation and test corrections
- The helper now requires an explicit timezone-aware `fold_cutoff_at` on the same date as `fold_cutoff`; label availability and feature/source vintage timestamps are compared to the exact timestamp, not merely the date.
- Post-cutoff revisions are excluded from the closed fold's eligible observation set. A future revision appended to a previously valid session therefore cannot retroactively change that fold's label. Unknown availability remains fail-closed.
- The test fixture now uses explicit weekday session dates: 02-Jan, 05-Jan, 06-Jan, 07-Jan and 08-Jan-2026; fold cutoff is 12-Jan-2026 15:30 UTC.
- PF11's late-publication fixture was corrected to be genuinely after the new cutoff.
- PF12 now appends both a future-session row and a same-session late revision and asserts the closed-fold result is identical.

## 3. Offline test execution
- Command: `PYTHONPATH=. python -m unittest -v qa.test_pf01_pf12_fold_eligibility`
- Runtime: Python 3.13.5.
- Result on the isolated local mirror of the research-only helper and test cases: **14 test methods passed, 0 failed, 0 errors, 0 skipped; exit code 0**.
- PF01–PF12 are represented; PF04 exercises four partial H+5 boundaries, PF11 checks late, same-day-late and unknown publication, and PF12 checks future-session plus same-session revision mutation.
- Network denial self-test PASS. Socket connection, urllib urlopen and requests session request entry points were patched to fail; no network call was made.
- Execution was local and offline. No GitHub Actions workflow was dispatched. The local test stdout SHA-256 is `4c36b42d0c0aac9cb059f13f02b307b6ea5e30373f1e16b77ebbe954a54cc573`.
- Transparency: the local run used an isolated mirror of the branch helper/test semantics, not a GitHub-hosted workflow run. The branch files were separately fetched and their Git blob IDs are recorded in the QA JSON. Do not treat this as a production-path test or a hosted CI run.

## 4. Findings and limitations
- The first local run after switching to the weekday session spine exposed a stale PF11 timestamp that was no longer after the revised cutoff. The fixture was corrected; the final local run passed.
- The post-cutoff revision test exposed a fold-invariance gap: counting a later revision as a duplicate could change a previously valid fold to INCOMPLETE_SOURCE. The research-only helper now filters out revisions published after the exact cutoff while preserving UNKNOWN for missing publication timestamps.
- PF01–PF12 validate the research-only helper contract. They do **not** exercise the production `walk_forward_backtest.py` path and do not establish that production labels are fixed.
- The weekday session fixture is deterministic test input only; it is not an NSE source artifact or a claim of full exchange-calendar validation.

## 5. Hard gates retained
- Fixed Rolling Backtest: **BLOCKED / NOT RUN**.
- PIT active/eligible membership and historical ISIN continuity: **0 accepted / BLOCKED**.
- NSE downstream simulation/backtest-use permission: **UNRESOLVED / HARD GATE**.
- No performance, precision, recall, hit-rate or profitability claim is accepted.
- No NSE acquisition/processing, external contact, paid service or spend; spend ₹0.
- No workflow dispatch, merge or production integration.

## 6. Next action
Perform read-back of the Part-48 report, QA JSON, changed research-only source/test blobs and updated continuity ledger. Then separately audit the helper's fail-closed behavior for duplicate pre-cutoff rows, unknown-timestamp revisions and horizon-specific row conservation. Production-path integration remains a separate authorization gate.
