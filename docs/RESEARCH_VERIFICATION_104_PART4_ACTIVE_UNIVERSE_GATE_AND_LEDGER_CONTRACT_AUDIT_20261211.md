# Research Verification 104 Part-4 — Active-Universe Membership Gate & Ledger Contract Consistency (11-Dec-2026)

## 1. Preflight and PASS reuse
- Re-read current Master Continuity Ledger (blob SHA before this report: 700feab19f0c98d965e44dedd7e6fc6b02399e40), RV104 Part-4 PIT recovery report, 10-Dec Nightly review, RV121 corrected 20-Nov PIT validation, and both decision-ledger contract documents plus branch code/tests.
- Reused the 20-Nov PIT Security Master evidence unchanged: archive SHA-256 941f5c46fc6d6c9c505a152a747bb025134f789265893cfa86e52ef332f32d59; embedded GZIP SHA-256 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d; decompressed CSV SHA-256 63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad; 48,153×120; 3,742/3,742 same-date Bhavcopy identity match. No retest.
- Reused canonical panel identity from Run #416: dataset SHA-256 d6810409dbd800e5146e08a1eb1e8b48207354461876acb62cbb2f656fba51db; 503,892 normalized rows / 2,999 symbols as recorded in prior archive evidence. Do not infer point-in-time active-universe membership from these panel rows.
- Reused contract branch commit 4f4582c967ccb8f4cf91e1aec46a1f07a94d13d7; no branch change, workflow dispatch or production modification.

## 2. Dated active-security membership search
Target: a 20-Nov-2026 vintage NSE active/eligible security membership source with source provenance and symbol/series/ISIN keys.
- Targeted Library + conversation searches covered: NSE active securities list 20-Nov-2026, securities available for trading, active-security membership, NSE_CM_security_20112026.csv.gz, and dated Equity/SME membership snapshots.
- No 20-Nov-2026 dated active-security membership snapshot or source manifest surfaced in the targeted search results.
- A Library result NSE MASTER DATA 3(2).xlsx is dated 05-Oct-2026 and is a daily market-data workbook containing mixed EQ/BE/SM/GS series and OHLCV/delivery columns. It is not a 20-Nov active-membership snapshot and is rejected as a substitute.
- Archived conversation/library search results contain the NSE current “Securities available for Trading” page and Equity/SME CSV links, but no dated 20-Nov-2026 snapshot bytes, publication timestamp, retrieval receipt or SHA-256. A current page is not historical proof for the 20-Nov cutoff.
- The 20-Nov PIT CM security master has 48,153 security rows and excellent identity QA, but the corrected RV121 report validates parser/schema and Bhavcopy identity; it does not establish which rows were active/eligible for trading at that historical cutoff. 3,742 Bhavcopy rows are observed same-day records, not proof of the full eligible exchange universe.

## 3. Contract branch inspection — inconsistency found
The branch adds overlapping contract surfaces:
1. research/decision_ledger_contract.py with RUN_ID/CUTOFF_DATE, UNIVERSE_STATUS/DATA_STATUS/FEATURE_STATUS, ELIGIBILITY_STATUS=INCLUDED|EXCLUDED|UNKNOWN, SELECTED_FLAG, and a separate 56×12 validator using POSITIVE/NEGATIVE/UNKNOWN.
2. qa/point_in_time_decision_ledger.py plus research/point_in_time_decision_ledger.schema.json, using cutoff_session, identity_status/data_provenance_status/universe_status/eligibility_status, selection_status=SELECTED|NOT_SELECTED|BLOCKED_UNKNOWN, and filter_status=PASS/FAIL/UNKNOWN/NOT_APPLICABLE.
3. The two documentation files describe related but not identical contracts. The older research contract requires a 672-slot STEP_ID/FILTER_ID structure; the newer QA validator accepts a configured required_filter_ids set and uses a different filter status vocabulary and field names.
4. These are not wire-compatible without an explicit versioned adapter or a single canonical contract decision. No adapter or authoritative version-selection note was found in the inspected branch files.
5. The branch's newer QA module requires expected_symbols_by_cutoff as an input. Since a dated active-universe membership source is not established, that expected symbol set cannot be supplied without inference. The test fixtures are metadata fixtures only, not evidence of real market membership.

## 4. Decision — do not fabricate ledger rows
- 20-Nov PIT Security Master identity gate: PASS (prior evidence reused).
- Same-date Bhavcopy identity reconciliation: PASS (3,742/3,742).
- 20-Nov historical active-security membership gate: UNKNOWN / BLOCKED — dated membership snapshot not found in targeted Library/conversation search.
- Full-universe decision ledger: NOT BUILT; cannot be accepted until active universe membership and source provenance are established.
- Contract implementation consistency: OPEN / BLOCKED pending canonical schema/version and adapter decision.
- Canonical 200-session semantic acceptance: remains BLOCKED (188 distinct DATE1 dates / 12 holiday duplicates); no change.
- 10-Dec final EOD raw source receipt: remains absent per 10-Dec Nightly review; no freshness claim.
- 12 target-date ZIP QA: PRIOR TEST REPORTED BY USER — EVIDENCE RECOVERY REQUIRED; no rerun.

## 5. Next bounded action
1. Recover a genuine dated 20-Nov-2026 NSE active-security membership file/receipt from already-retained Library/research records. Do not use the current NSE live list, 05-Oct workbook or Bhavcopy-only symbols as substitutes.
2. Before building rows, select one canonical contract version and document a versioned adapter or deprecate the duplicate schema/validator path in a research-only branch. Preserve UNKNOWN semantics and 56×12 diagnostics without treating every diagnostic as a hard gate.
3. Only after steps 1–2, run a ≤10-minute offline one-cutoff ledger build against the accepted canonical panel. If no dated membership source is recovered, publish a zero-row evidence-gap audit with universe membership UNKNOWN, not a fabricated symbol set.
4. Keep outcome joins blocked until the exact official session spine/label defects are resolved.

## Invariants
₹0; free official sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps or look-ahead. No workflow dispatch, NSE acquisition, production selector/ranking/CORE-672/engine changes, merge or integration. GCR remains PAUSED; 63-country cohort/matrix and all prior PASS artifacts remain unchanged.
