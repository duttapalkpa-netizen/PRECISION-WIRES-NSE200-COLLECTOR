# Research Verification 106 — Part-92: Offline Session-Spine Manifest Regression
Date: 2026-12-19 (Asia/Kolkata)

## Scope and preflight
Re-read the Part-91 ledger, Part-90 report, Part-33 report and exact Part-33 Library manifest. Reused prior evidence; no raw NSE acquisition, Engine A–E/CORE-672 rebuild, selector change or production action. This is manifest-structure QA only, not raw-file or embedded DATE1 verification.

## Source
`PRECISION_WIRES_RESEARCH_ONLY_CANONICAL_200_SESSION_SHA256_MANIFEST_20261216.json`; 107,377 bytes; SHA-256 `ad31c8b18cb3261211e0a7809e558d57159fbae5a68f4eb5746e05a963e1723d`.

## Results
- Declared entries: 200; actual entries: 200 — PASS.
- Unique dates: 200; chronological order: PASS.
- Date range/header consistency: 2026-02-01 through 2026-11-20 — PASS.
- All 200 filename DDMMYYYY dates match manifest ISO dates — PASS.
- Positive byte sizes, 64-hex SHA-256 fields, source archive and QA status present — PASS.
- Structural errors: 0. Provenance warning entries: 12 (original NSE receipt/URL/publication timestamp unknown for these entries).
- Regression tests: 6/6 PASS (valid manifest; duplicate date; filename/date mismatch; invalid hash; count mismatch; non-chronological order).

## Acceptance boundary
Manifest structural QA PASS. Raw CSV byte/hash recomputation UNKNOWN/NOT RUN; embedded DATE1 reconciliation UNKNOWN/NOT RUN; one-to-one presence of all raw session files UNKNOWN. PIT universe/ISIN and source-vintage acceptance remain separate open gates. This result does not erase the earlier 188-distinct-DATE1 finding in the old 200-request archive: Part-33 documents exclusion of 12 holiday fallback duplicates and addition of 12 replacement/special sessions, but this task did not reopen all 200 raw CSV bytes.

## Research use
Run this structural preflight before each rolling evaluation to catch manifest count, duplicate, ordering, filename-date and hash-format defects. Do not treat it as a substitute for raw-byte and embedded DATE1 checks. Keep missing provenance explicit.

## Artifacts and hashes
- Code `research/part92_session_spine_manifest_qa.py`: `e0833c2df0d6f78f3e529eec5753854f30e201f9d8e7bf6cc4ddff262e67d5e4`.
- Tests `qa/test_part92_session_spine_manifest_qa.py`: `49b03a3dc2ba95d88cd33d4c4eba8200afd3ef54e04c78168dc2123a7c60a3bf`.
- Output `qa/results/part92_session_spine_manifest_qa_20261219.json`: `415831de5971206dcb483137af64d4a5517b70833153d8a3c6cb0f36165ca6b0`.

Decision: PART92_MANIFEST_STRUCTURAL_QA_PASS_200_UNIQUE_CHRONOLOGICAL_DATES_AND_FILENAME_DATE_ALIGNMENT__6_OF_6_TESTS_PASS__RAW_BYTES_AND_EMBEDDED_DATE1_UNKNOWN__NO_PRODUCTION_CHANGE.
No Engine rebuild, workflow dispatch, merge, selector/ranking or production change. ₹0; official/free sources only. UNKNOWN is neither PASS nor FAIL.
