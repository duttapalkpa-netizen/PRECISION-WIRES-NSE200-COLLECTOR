# PRECISION-WIRES Research Verification 106 — Part-89
Date: 19-Dec-2026 (Asia/Kolkata)
Title: Weekly Rolling Backtest Rule, January 2026 Week-1 Feasibility Gate, and Part-88 Read-back Audit
Scope: Research-only. No production change, workflow dispatch, merge, engine rebuild or new NSE acquisition.

## 1. Mandatory continuity preflight
- Re-read main continuity ledger through Part-88 and the Part-88 report on its isolated branch.
- Reused Part-33 canonical 200-session manifest and QA from Library; did not rebuild the archive or repeat accepted session work.
- Part-33 manifest establishes 200 unique session dates from 2026-02-01 through 2026-11-20. Therefore the available canonical archive has no January 2026 sessions.
- Existing Part-88 findings remain: raw-date-only 265,522 vs eligible 259,326; 6,196 difference; legacy JSON Recall/Base Rate reproduce only on raw population; eligible population shadow remains the valid research-only comparison.

## 2. New Fixed Weekly Rolling Backtest & Continuous Improvement rule
Every current research task is paired with one historical weekly evaluation window, selected in chronological order by year → month → calendar week. Each weekly run is a separate, immutable research record:
1. Define window as calendar week (Monday–Sunday) and include only actual NSE trading sessions proven by official raw files. Record the exact session dates; do not infer holiday/session status.
2. Require at least 20 verified prior NSE sessions for feature warm-up, point-in-time eligible universe and symbol/ISIN continuity at each cutoff.
3. Require official raw source files, retrieval/vintage provenance, filename-date/embedded DATE1 agreement, per-file SHA-256 and session-spine uniqueness.
4. Score only signals formed at or before each cutoff. Freeze model/selector version, ranking, thresholds and candidate list before evaluating outcomes; no look-ahead or evaluation-window tuning.
5. Mature H+1/H+3/H+5 separately and preserve censored labels as UNKNOWN. Report +2/+5/+10/+15/+20 target × horizon combinations separately where source labels support them.
6. Separate RAW_DATE_ONLY and ELIGIBLE_UNIVERSE denominators. Require integer conservation and exact Decimal CSV/JSON parity.
7. Report gross target-touch metrics separately from cost-aware executable replay. Do not infer profit from a target touch.
8. Append weekly successes, failures, UNKNOWNs, root causes and one evidence-backed improvement proposal to the research ledger. Change one research-only component at a time; compare on frozen cutoffs and never tune on the evaluation week.
9. Keep a rolling chronological archive of weekly windows; do not replace a failed/blocked week with a later easier week. A missing data week stays BLOCKED until evidence is acquired.
10. High-Impact-First: prioritize 60–100/100 impact; defer 1–40 unless a material evidence/risk gate depends on it.

## 3. January 2026 — Week 1 execution feasibility
- Requested window: 2026-01-01 through 2026-01-07 (calendar week slice; actual NSE sessions must be established from official raw files).
- Required data: official per-session NSE raw files for every session in the window; >=20 preceding verified sessions from December 2025; PIT universe/security master and ISIN mapping; forward data sufficient to mature H+1/H+3/H+5.
- Available canonical manifest starts 2026-02-01. No January 2026 file entries were found in the inspected canonical manifest.
- Result: NOT RUN / BLOCKED. No signal count, hit rate, precision, recall, false-positive rate, target success or failure count can be truthfully calculated from the available archive.
- This is a data-availability failure, not a strategy-performance failure. Performance status is UNKNOWN, not FAIL.
- Improvement learned: weekly windows must have a preflight data-coverage gate before signal evaluation. A week with missing prior-history or forward-maturity data is quarantined, not backfilled with later data, synthetic rows or proxy series.

## 4. Part-88 independent read-back audit
- Re-fetched all seven Part-88 branch files from GitHub. GitHub blob SHA-1 read-back was obtained for report, code, test, CSV, JSON, QA and manifest.
- Local working-copy Git blob SHA-1 matched the GitHub CSV blob exactly: 9f38fd73f1a8325e00ee8d64e1c31ea34fbbebe6.
- Local working-copy blob IDs for report/code/test/JSON/QA/manifest did not match the fetched GitHub blob IDs. The local copies therefore cannot be used as byte-identical substitutes for those committed read-backs.
- Independent SHA-256 recomputation against the exact GitHub-read-back bytes for all seven files remains NOT VERIFIED. The Part-88 locally recorded SHA-256 values remain historical evidence, not a new independent read-back result.
- No existing PASS is revoked; the independent hash audit is OPEN pending exact-byte materialization/recalculation.

## 5. Decision and gates
- Weekly rule: ADOPTED AS RESEARCH-ONLY PROTOCOL.
- January 2026 Week-1 rolling backtest: BLOCKED / NOT RUN due missing January source files and prior-session evidence in the inspected canonical archive.
- Part-88 independent exact-byte SHA-256 read-back: PARTIAL; CSV Git-blob identity matched; six other local-vs-GitHub blob comparisons did not match; independent SHA-256 remains NOT VERIFIED.
- Fixed 100-cutoff rolling backtest remains NOT_READY until session spine, PIT universe/ISIN continuity, forward-label maturity, leakage and exact-metric gates pass.
- No workflow dispatch, merge, production change, selector/ranking change, Engine A–E or CORE-672 rebuild. ₹0; official/free sources only. UNKNOWN is neither PASS nor FAIL.

Decision: PART89_WEEKLY_ROLLING_RULE_ADOPTED__JAN2026_WEEK1_BLOCKED_MISSING_SOURCE_COVERAGE__PART88_EXACT_READBACK_HASH_AUDIT_PARTIAL__NO_PRODUCTION_CHANGE
