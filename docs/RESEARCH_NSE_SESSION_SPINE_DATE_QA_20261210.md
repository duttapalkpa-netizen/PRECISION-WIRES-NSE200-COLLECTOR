# Research-only NSE Session-Spine Date QA — 10-Dec-2026

## Purpose
Implement the offline, fail-closed date-semantic acceptance contract from Continuation 63. This is an isolated research branch only.

## Changes
- Added `qa/session_spine_date_semantics.py`: validates normalized raw-manifest records against embedded NSE DATE1/TradDt, an explicitly supplied official holiday set, unique requested and embedded dates, duplicate payload hashes across dates, required row count, and SHA-256 shape.
- Added `qa/test_session_spine_date_semantics.py`: regression cases for clean 200-session metadata, manifest/source date mismatch, official holiday, duplicate embedded date, repeated payload hash, missing source date/hash, and a 200-slot/188-unique-date failure.
- The helper does not fetch data, create dates, infer missing sessions, alter source files, or modify production selection logic.

## Evidence boundary
The previous independent archive audit established 200 retained file hashes/byte counts, but only 188 unique internal DATE1 values and 12 holiday-date duplicates. The raw 200-file artifact is not mounted in this working context, so this implementation has not been executed against those original raw bytes. Unit tests use synthetic metadata fixtures only; they are regression tests, not market data.

## Acceptance
- Research code added: YES.
- Production integration: NO.
- NSE acquisition or endpoint probing: NO.
- Original 200 raw files re-audited in this turn: NO — unavailable in mounted context.
- Corrected 200-session archive: BLOCKED.
- Walk-forward metrics: UNKNOWN / NOT_ACCEPTED.
- Production eligibility: FALSE.

## Next bounded action
When the retained raw artifact plus its manifest is made available in the working context, normalize each file's requested date, embedded DATE1/TradDt and SHA-256 into the helper's record contract; supply the exact official NSE holiday list; run this QA offline. No NSE downloads or automated acquisition are authorized by this report.


## 10. Actual retained-artifact replay (10-Dec-2026)
- Retrieved existing GitHub Actions artifact ID `14757294944` from run `45027842316`; no new workflow or NSE endpoint was used.
- ZIP SHA-256 independently recomputed as `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`, matching the previously preserved digest.
- ZIP contains `data/raw/acquisition_manifest.json` and exactly 200 retained `sec_bhavdata_full_DDMMYYYY.csv` raw files. Manifest declares 200 entries and 200 requested sessions.
- Recomputed all raw file byte counts and SHA-256 values: 200/200 byte matches and 200/200 SHA-256 matches. Manifest statuses: 200 `ACQUIRED_AND_HASHED`; 200 `VERIFIED_AT_ACQUISITION`.
- Parsed every CSV's internal `DATE1` after trimming header/value whitespace. Filename date equals manifest `trade_date` for 200/200; manifest date equals the single embedded `DATE1` for only 188/200.
- 12 rows are official NSE Capital Market holidays and each holiday payload is byte-identical/hash-identical to its prior valid session. Exact pairs: 03-Mar→02-Mar; 26-Mar→25-Mar; 31-Mar→30-Mar; 03-Apr→02-Apr; 14-Apr→13-Apr; 01-May→30-Apr; 28-May→27-May; 26-Jun→25-Jun; 14-Sep→11-Sep; 02-Oct→01-Oct; 20-Oct→19-Oct; 10-Nov→09-Nov (2026).
- Distinct requested dates = 200; distinct embedded source dates = 188; repeated cross-date payload hashes = 12; filename/manifest mismatches = 0; requested weekend dates = 0.
- Applied the branch QA helper's same acceptance rules to all 200 manifest/raw-file records with the 12 official holidays supplied: **FAIL**, 200 records, 200 requested dates, 188 embedded dates, 49 explicit issue records (holiday, manifest-vs-DATE1 mismatch, cross-date duplicate payload, duplicate embedded date and unique-date-count failures).
- Verdict: byte/provenance integrity PASS; session-semantic integrity FAIL; 200-session acceptance BLOCKED. Do not count the 12 holiday duplicate files as separate sessions. No raw bytes were edited or discarded.
- The 12 earlier calendar candidate dates remain NOT_CAPTURED; no automated NSE acquisition was attempted because the prior NSE terms/permission boundary remains unresolved. Historical labels/metrics must continue to use only a verified session spine and remain NOT_ACCEPTED until repaired.
