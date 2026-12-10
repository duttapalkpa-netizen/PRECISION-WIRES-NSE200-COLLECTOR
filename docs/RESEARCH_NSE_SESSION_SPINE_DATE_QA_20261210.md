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
