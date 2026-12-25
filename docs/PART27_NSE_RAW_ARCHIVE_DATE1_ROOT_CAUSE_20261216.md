# Part-27 — NSE Raw Archive Exact-Byte, Provenance & DATE1 Root-Cause Audit
Date: 2026-12-16 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## Mandatory continuity preflight
- Re-read the default-branch continuity ledger and Part-26 report; reused Run 45027842316 / Artifact 14757294944. No new NSE download, paid source, workflow dispatch, Engine A rerun, or production modification.
- Part-26 six deterministic tests remain preserved; Part-27 is a new bounded audit of the retained raw ZIP and the current collector/builder/QA code.

## Exact-byte and provenance verification
- Restored GitHub Actions artifact ZIP: 31,126,264 bytes; SHA-256 `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`. GitHub artifact digest matches the restored bytes.
- ZIP contains 200 `sec_bhavdata_full_*.csv` raw files, 200 acquisition-manifest entries and 200 `sessions.txt` entries.
- Independently recalculated each raw file's byte count and SHA-256: 200/200 match the manifest. The source byte count/hash also matches retained byte count/hash for 200/200; 200/200 entries contain official NSE source URL, retrieval timestamp and `VERIFIED_AT_ACQUISITION` provenance.
- Prior manifest-validation JSON says PASS / 200 retained files / 200 fully provenanced / 0 errors. This is an exact-byte/provenance PASS, not an exchange-session semantic PASS.

## DATE1 reconciliation — actual root cause
- The 200 manifest dates run from 2026-02-16 through 2026-11-20; all 200 requested dates are weekdays. The raw files contain only 188 unique actual `DATE1` values.
- Twelve requested dates are official weekday holidays; the corresponding file bytes contain the previous trading session's DATE1. Every raw file still matches its manifest hash, which is why byte-level verification alone did not detect the semantic mismatch.

| Manifest filename date | Actual CSV DATE1 | Official calendar classification |
|---|---|---|
| 2026-03-03 | 2026-03-02 | Holi |
| 2026-03-26 | 2026-03-25 | Shri Ram Navami |
| 2026-03-31 | 2026-03-30 | Shri Mahavir Jayanti |
| 2026-04-03 | 2026-04-02 | Good Friday |
| 2026-04-14 | 2026-04-13 | Dr. Baba Saheb Ambedkar Jayanti |
| 2026-05-01 | 2026-04-30 | Maharashtra Day |
| 2026-05-28 | 2026-05-27 | Bakri Id |
| 2026-06-26 | 2026-06-25 | Muharram |
| 2026-09-14 | 2026-09-11 | Ganesh Chaturthi |
| 2026-10-02 | 2026-10-01 | Mahatma Gandhi Jayanti |
| 2026-10-20 | 2026-10-19 | Dussehra |
| 2026-11-10 | 2026-11-09 | Diwali-Balipratipada |

Code-level cause, verified from current `main`:
1. `collector/nse_download.py` skips every Saturday/Sunday (`if d.weekday() >= 5: continue`), excluding special exchange sessions such as 2026-02-01 (Union Budget) and 2026-11-08 (Muhurat).
2. `download_full_delivery()` validates headers, sample OHLC/delivery values and file size but does not require the CSV's actual DATE1 to equal the requested date. `validate_legacy()` likewise does not validate DATE1.
3. `collector/build_200_sessions.py` assigns normalized `DATE` from the filename stamp, not the raw CSV DATE1. This can turn a prior-session holiday file into an apparently distinct date downstream.
4. `qa/validate_dataset.py` counts `sessions.txt` entries and raw files and checks structural/data-quality fields, but does not reconcile manifest trade_date to raw DATE1 or enforce unique exchange-session dates. Therefore the archived QA PASS (200 files / 200 sessions / 200 processed dates) is not proof of 200 distinct NSE sessions.

## 2026-02-01 and post-2026-10-05
- The recovered archive starts 2026-02-16; it contains no 2026-02-01 file. The official calendar classifies 2026-02-01 as a special Sunday session. The current weekday-only collector logic excludes it by construction. Its original NSE security-EOD bytes were not recovered in this bounded audit.
- The archive contains 32 unique, verified raw DATE1 sessions after 2026-10-05 through 2026-11-20.
- The retained calendar has 33 expected sessions from 2026-10-06 through 2026-11-20; the one absent date is the 2026-11-08 special Muhurat session, also excluded by the weekend filter.
- The 45 expected sessions after 2026-10-05 in Part-26 comprise 33 through 2026-11-20 plus 12 dates after this archive's 2026-11-20 end date. Thus later raw data exists beyond the Part-26 merged file's 2026-10-05 cutoff, but the merged file's exact build lineage to this ZIP is not established. Treat that merged file as stale/different-scope relative to this archive; do not claim a proven single-file corruption cause.

## Bounded offline checks
- 10 audit assertions PASS: 200/200 raw hash/size matches; 200/200 source-to-retained hash/size matches; 200/200 provenance records; 12 holiday DATE1 mismatches; 188 unique actual DATE1 values; all 200 manifest dates weekdays; 32 post-2026-10-05 dates retained; 2026-11-08 missing within the archive window; 2026-02-01 absent from this archive.
- No source bytes were modified. No raw data was synthesized, forward-filled, relabelled or silently repaired.

## Decision
**RAW_ARCHIVE_BYTES_AND_PROVENANCE_PASS__EXCHANGE_SESSION_SEMANTICS_FAIL**
- Exact ZIP bytes, all 200 raw file hashes and acquisition provenance: PASS.
- 200 distinct exchange sessions: NOT PASS (188 unique DATE1 only).
- 2026-02-01 raw security file: NOT PRESENT in this artifact; weekend-exclusion mechanism confirmed in code.
- 2026-11-08 special session: missing from archive; weekend-exclusion mechanism confirmed.
- Production 200-session semantic acceptance, Full-Universe Decision Ledger and production acceptance remain NOT ACCEPTED.
- ₹0; no new download, paid API, workflow dispatch, production selector/ranking/CORE-672/Engines A–E changes, merge/integration or GCR work.
