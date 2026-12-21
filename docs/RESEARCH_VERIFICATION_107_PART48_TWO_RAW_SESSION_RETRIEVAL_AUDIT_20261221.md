# PRECISION-WIRES V11.3 — Research Verification 107, Part-48
Date: 21-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — canonical raw-session integrity gate
Status: BLOCKED — original NSE bytes not obtained
Decision: PART48_TWO_CANONICAL_RAW_FILES_STILL_UNAVAILABLE__OFFICIAL_ENDPOINT_PATTERN_CONFIRMED_BUT_LIVE_RETRIEVAL_BLOCKED__NO_SUBSTITUTION

## 1. Continuity preflight
- Re-read the GitHub Master Continuity Ledger through Part-47. Latest ledger commit: 00774d54ca1ff1a0724c47c3b4e4324ce39b6f3a; current ledger blob observed before this Part-48 record: 72c9fe1bc9f74ad935a028995cf51c797f595a73.
- Reused Part-94 report and QA: the accepted 200-session manifest has 198/200 exact raw-file matches; 2 remain UNKNOWN. No 200-session rebuild, no repeat hash work on 198 accepted files, no Engine A–E or CORE-672 rebuild.
- Reused exact missing-file names, expected byte sizes and manifest SHA-256 values from Part-94. These are expected references only, not proof of possession.

## 2. Bounded target scope
1. sec_bhavdata_full_01022026.csv — session 2026-02-01; expected 349,303 bytes; expected SHA-256 18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247.
2. sec_bhavdata_full_08112026.csv — session 2026-11-08; expected 387,893 bytes; expected SHA-256 0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8.

## 3. Official route and retrieval evidence
- The known NSE full-bhavdata route pattern is /products/content/sec_bhavdata_full_{DDMMYYYY}.csv on nsearchives.nseindia.com. The exact target URLs were formed only from the two manifest filenames:
  https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_01022026.csv
  https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_08112026.csv
- The route pattern is corroborated by public technical references, but those references are not NSE source evidence and do not prove either target file exists or is authentic.
- Web open attempts for both exact URLs returned inaccessible/internal-error responses.
- Direct container download attempts for both URLs failed. A separate direct HTTPS request to the first exact URL failed at DNS resolution (NameResolutionError: nsearchives.nseindia.com could not be resolved). No HTTP status/body from NSE was received.
- Therefore: zero original bytes received; no retrieval receipt, acquisition timestamp, source byte count, computed SHA-256, embedded DATE1, row count or row-level QA can be claimed. The manifest's expected sizes/hashes are not recomputed source evidence.

## 4. Acceptance
- 198/200 prior raw files remain accepted unchanged.
- 2/200 target files remain UNKNOWN.
- Full 200-session raw integrity: NOT PASS.
- No alternate vendor, mirror, PR archive, UDiFF file or proxy source was substituted. No fabricated DATE1, synthetic row or guessed content.
- No new market data was acquired or processed. No workflow dispatched, no code/test execution, no backtest, no external contact, no spend.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
- PIT membership/ISIN continuity and NSE downstream simulation-use permission remain separate unresolved hard gates. Fixed Rolling Backtest remains BLOCKED/NOT RUN.

## 5. Next action
Do not repeat the same failing direct URL/network path. Continue only when a distinct, free, official NSE route or an already-retained original NSE archive is available. Any recovered file must pass exact byte count, raw SHA-256, one-date DATE1 validation and row-level QA before changing UNKNOWN. Do not start the fixed rolling backtest until both raw files and the existing PIT/session-spine gates are resolved.

₹0 spend. UNKNOWN is neither PASS nor FAIL.
