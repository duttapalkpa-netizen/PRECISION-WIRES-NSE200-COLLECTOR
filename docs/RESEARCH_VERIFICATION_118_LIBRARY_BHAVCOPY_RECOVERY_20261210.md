# Research Verification 118 — Library Bhavcopy Recovery & Session QA (10-Dec-2026)

## Scope
Inspected the three newly stored ZIP archives under `/PRECISION-WIRES V11.3 Uploads`:
- Reports-Archives-Multiple-05022026.zip
- Reports-Archives-Multiple-06022026.zip
- Reports-Archives-Multiple-09022026.zip
Reused the RV116 12-date missing-session manifest. Materialized only these three archives for offline inspection. No web acquisition, API, scraping, workflow dispatch, or production change.

## Archive and embedded Bhavcopy results
| Target session | Outer archive SHA-256 | Inner Bhavcopy ZIP SHA-256 | Embedded TradDt | Rows | Unique symbols |
|---|---|---|---|---:|---:|
| 2026-02-05 | 848632d4e7d01d50686bee4962d76df0c556afed16d2cabd7671a2c2486f6646 | 3300e6473092d11b487973c7dbff937882acf167e0984a78a9454617f7e8b37c | 2026-02-05 | 3,247 | 3,245 |
| 2026-02-06 | 7dc90100a7e2148b419524174dfba917786f63ebe802bf6c9f43f54b83e36aa3 | 276323eb7ed42514171ae7f0d47731895583befc4df3ad346076c0233bf81785 | 2026-02-06 | 3,245 | 3,243 |
| 2026-02-09 | 061725d4fd380635e63b6b26db61eb574e5a55771875e8becb870bc9b748b323 | 079eb57ade308c8ccb1276b4e579f70bfdf543f2ec9681ce665c51bb15727235 | 2026-02-09 | 3,309 | 3,307 |

- Each archive contains a matching NSE CM Bhavcopy ZIP with expected date embedded in the official UDiFF-style `TradDt` field; each has CM segment and 34 columns.
- Bhavcopy CSV SHA-256:
  - 05-Feb: `a734c091d7c21d48a6355dffc268225d1a90c22ac5e27a4920004896d03f8e3e`
  - 06-Feb: `6f85366853dfee2808e6a715f0e8edd451c1c2480a70e8e2288ce8a099634d5e`
  - 09-Feb: `3c2de66f6f4979fd9fbf5cf3bf992753c781ffe5a966642843b06c5636a740f8`
- Exact embedded dates match target dates; no duplicate/wrong-date file found in these three Bhavcopy members.

## Matching security files found (not the required cutoff master)
- 05-Feb: `NSE_CM_security_05022026.csv.gz`, 41,927 rows, 120 columns, gzip SHA-256 `cceb84a53f7f92d43747b5172636be27eb6e32fc5d36f1e78624aef76ad4048a`.
- 06-Feb: `NSE_CM_security_06022026.csv.gz`, 42,629 rows, 120 columns, gzip SHA-256 `807ef1bdbeae49e254e1b1b5dbe519f0301d4b86ee6789de2d23b07ae0aad87c`.
- 09-Feb: `NSE_CM_security_09022026.csv.gz`, 42,022 rows, 120 columns, gzip SHA-256 `43da5daaa01cd9d06482738396636e6de1e9f7c0cb134e2e06f2207b881a293a`.
- These are session-date-associated security files and are retained as supporting historical evidence. Their `UpdDt` field values are epoch-like and not a clear, validated daily as-of timestamp. They do NOT satisfy the separate 2026-11-20 point-in-time MII security-master gate.

## Acceptance status
- Library retrieval and offline inspection: PASS.
- Three of twelve candidate session Bhavcopies: content-date/schema/hash QA PASS.
- New unique verified date candidates added to retained evidence: 3 (05-Feb, 06-Feb, 09-Feb).
- Nine candidate dates remain absent: 2026-01-29, 2026-01-30, 2026-02-02, 2026-02-03, 2026-02-04, 2026-02-10, 2026-02-11, 2026-02-12, 2026-02-13.
- 20-Nov-2026 MII Listed security file: NOT FOUND in these three archives; PIT security-master gate remains BLOCKED.
- The three Bhavcopy CSVs use UDiFF `TradDt`, not legacy `DATE1`; do not concatenate them directly into the corrected legacy panel without a separately tested schema adapter and crosswalk. They are validated source-date evidence, not yet admitted into the 200-session production/research panel.
- Overall true-session gate remains FAIL / NOT COMPLETE: 188 legacy DATE1 sessions plus three separately validated UDiFF candidate sessions are evidence across two schema families, not yet one accepted canonical 191-session panel.
- No 200-session claim, full-universe extraction, stock ranking, recall, missed-winner or performance claim accepted.

## Next bounded action
Search the Library for only the remaining nine exact daily archives and the 2026-11-20 NSE Listed MII security file; if absent, request only those missing originals. After receipt, implement/test a deterministic DATE1/TradDt normalization adapter with schema parity and exact date-set QA, then combine only if all provenance and schema gates pass.

## Invariants
Research branch only. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged. GCR remains PAUSED. ₹0; no paid APIs, synthetic market rows, forward-fill, guessed timestamps, workflow dispatch or production integration.
