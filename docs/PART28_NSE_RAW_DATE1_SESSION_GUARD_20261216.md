# Part-28 — Strict NSE Raw DATE1 & Exchange-Session Guard
Date: 2026-12-16 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## Mandatory continuity preflight
- Re-read Part-27 report and continuity append, Part-26 calendar reconciliation code/tests, current NSE collector, 200-session builder and QA validator.
- Reused Run 45027842316 / Artifact 14757294944 (ZIP SHA-256: `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`). No new NSE acquisition, no rerun of Engine A–E, no workflow dispatch.
- Work is isolated in research-only QA files. Production collector, builder, QA gate, selector, ranking and diagnostic engines were not modified.

## Implemented guard
Added `qa/part28_raw_date1_guard.py`, a deterministic offline validator. For each manifest entry it:
1. Requires filename date = manifest `trade_date`.
2. Requires the raw CSV to contain a DATE1 column and nonblank, parseable DATE1 on every row.
3. Requires exactly one DATE1 value per raw file.
4. Requires actual DATE1 = manifest `trade_date`.
5. Requires DATE1 to be marked as an expected exchange session by the supplied calendar.
6. Rejects duplicate actual DATE1 across different raw files.
7. Rejects any expected exchange session missing inside the manifest date span.
8. Accepts a weekend/special session only if the supplied official calendar explicitly marks it as expected; weekday-only assumptions are not used.
9. Does not relabel rows, forward-fill dates, synthesize observations, download data or alter source bytes.

CLI:
```bash
python qa/part28_raw_date1_guard.py \
  --raw-dir data/raw \
  --manifest data/raw/acquisition_manifest.json \
  --calendar-csv PATH_TO_RETAINED_OFFICIAL_SESSION_CALENDAR.csv \
  --output data/qa/raw_date1_session_guard.json
```
A semantic failure exits non-zero and emits a machine-readable JSON report.

## Regression suite
Command: `python -m unittest qa.test_part28_raw_date1_guard -v`
Result: **9 tests PASS, 0 FAIL**.
Coverage includes correct regular/special Sunday session, prior-session holiday data, filename/manifest mismatch, duplicate DATE1 across files, multi-date raw file, non-session date, missing DATE1, missing special weekend session and duplicate calendar rows.

## Reused 200-file archive — adversarial validation
The validator was run against the retained 200-file archive, its original acquisition manifest and the retained NIFTY50 calendar reconciliation. It returned **FAIL as intended**:
- Manifest entries: 200.
- Raw files with one parseable DATE1: 200.
- Unique manifest trade dates: 200.
- Unique actual DATE1 dates: 188.
- Expected sessions in the manifest date span: 189.
- Observed expected sessions: 188.
- Duplicate actual DATE1 groups: 12.
- Manifest date / actual DATE1 mismatches: 12.
- Missing expected session: 2026-11-08 (Muhurat special session).
- Total semantic errors: 25 (12 date mismatches + 12 duplicate actual-date groups + 1 missing expected session).

This FAIL is not a regression-test failure: it is the expected proof that the old archive is rejected rather than silently accepted as 200 distinct exchange sessions.

## Persistence and scope
- Research-only module, nine regression tests, and the retained-archive audit JSON are committed separately.
- No production code was changed. No NSE file was downloaded. No paid source, external contact, synthetic row, fabricated timestamp, forward-fill, production workflow dispatch, merge, selector/ranking/CORE-672/Engine A–E change or GCR expansion.
- ₹0 spend.

## Decision
**RESEARCH_GUARD_REGRESSION_PASS__LEGACY_ARCHIVE_SEMANTIC_REJECTION_CONFIRMED**
- New guard regression suite: PASS (9/9).
- Old 200-file archive semantic acceptance: FAIL (correctly rejected).
- Production 200-session acceptance and Full-Universe Decision Ledger: remain NOT ACCEPTED until a corrected, calendar-complete, source-provenanced raw archive is independently assembled and re-audited.
