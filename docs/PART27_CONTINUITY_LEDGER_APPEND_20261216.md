# Part-27 continuity ledger append — 2026-12-16

- Reused existing Run 45027842316 / artifact 14757294944; restored ZIP 31,126,264 bytes, SHA-256 `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`.
- Independently verified 200/200 raw file sizes+SHA-256, 200/200 source-to-retained hashes and 200/200 provenance entries. This is byte/provenance PASS only.
- DATE1 semantic audit: 200 weekday manifest stamps collapse to 188 unique actual DATE1 dates; 12 official weekday holidays contain the prior session's DATE1. The existing manifest validation and QA did not detect this.
- Root cause confirmed in main code: weekend dates skipped; download validators do not enforce DATE1=requested date; builder stamps DATE from filename; QA does not reconcile manifest DATE1 or unique exchange sessions.
- 2026-02-01 raw file absent because archive begins 2026-02-16 and collector skips weekends. 2026-11-08 Muhurat special session also absent. 32 unique raw DATE1 sessions exist after 2026-10-05 through 2026-11-20; 1 expected in-window special session (2026-11-08) is missing.
- Decision: `RAW_ARCHIVE_BYTES_AND_PROVENANCE_PASS__EXCHANGE_SESSION_SEMANTICS_FAIL`. No production acceptance upgrade.
- Report: `docs/PART27_NSE_RAW_ARCHIVE_DATE1_ROOT_CAUSE_20261216.md`; result: `qa/results/part27_archive_date1_audit_20261216.json`.
- ₹0; no new download, workflow dispatch, Engine A rerun, production modification, synthetic rows, forward-fill, guessed mappings, merge or GCR work.
