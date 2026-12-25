# Part-28 continuity append — 2026-12-16

- Mandatory preflight: Part-27 report/append, Part-26 calendar audit and tests, current collector, builder and QA re-read.
- Reused Run 45027842316 / Artifact 14757294944; no fresh NSE acquisition.
- Added research-only `qa/part28_raw_date1_guard.py` and `qa/test_part28_raw_date1_guard.py`; 9/9 deterministic tests PASS.
- Guard requires filename date = manifest trade_date = every-row DATE1; DATE1 must be in the retained expected-session calendar; actual dates must be unique; every expected session inside the manifest span must be present. Weekend/special sessions are permitted only when explicitly marked expected by the supplied calendar.
- Adversarial replay on retained 200-file archive correctly returns FAIL: 188 unique actual DATE1; 12 manifest-vs-DATE1 mismatches; 12 duplicate actual DATE1 groups; 189 expected sessions, 188 observed; 2026-11-08 special session missing; 25 semantic errors.
- Decision: `RESEARCH_GUARD_REGRESSION_PASS__LEGACY_ARCHIVE_SEMANTIC_REJECTION_CONFIRMED`. This is not production dataset acceptance.
- No production collector/builder/QA, selector, ranking, CORE-672 or Engines A–E changed; no paid API, new NSE download, workflow dispatch, synthetic data, forward-fill, merge or GCR expansion. ₹0.
- Report: `docs/PART28_NSE_RAW_DATE1_SESSION_GUARD_20261216.md`; code: `qa/part28_raw_date1_guard.py`; tests: `qa/test_part28_raw_date1_guard.py`; replay JSON: `qa/results/part28_reused_archive_audit_20261216.json`.
