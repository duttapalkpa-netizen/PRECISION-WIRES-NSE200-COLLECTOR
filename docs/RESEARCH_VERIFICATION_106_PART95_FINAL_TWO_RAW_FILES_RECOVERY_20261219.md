# PRECISION-WIRES V11.3 — Research Verification 106, Part-95
**Date:** 19-Dec-2026  
**Priority:** 100/100 — recover the final two canonical raw session files  
**Decision:** `PART95_TWO_SOURCE_ARCHIVES_NOT_IN_LIBRARY__OFFICIAL_ENDPOINT_RETRIEVAL_BLOCKED__198_OF_200_RETAINED__NO_BACKTEST`

## 1. Continuity preflight
- Re-read the Part-94 branch continuity ledger, Part-94 report, QA and the 198/200 per-session recovery manifest from Library.
- Reused the Part-94 evidence. Did not repeat the 198 verified file checks, rebuild the archive, collect all 200 sessions again, or rebuild Engine A–E / CORE-672.
- Part-94's two remaining exact filenames and expected byte/hash values were carried forward unchanged.

## 2. Exact Library inventory audit
- Inspected the Library metadata inventory (1,067 entries in the retained inventory snapshot) and searched exact archive names.
- Neither `Reports-Archives-Multiple-01022026.zip` nor `Reports-Archives-Multiple-08112026.zip` exists in that inventory.
- Other retained daily archives and the prior `nse-200-session-raw-archive-5.zip` were already audited in Part-94; they do not contain the two missing canonical raw files.
- No filename substitution, inferred archive, or duplicate-date fallback was accepted.

## 3. Official NSE source recovery attempt
Expected direct full-bhavcopy URLs:
- `https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_01022026.csv`
- `https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_08112026.csv`

Attempts:
- Direct source-page retrieval through the web reader returned inaccessible/internal error for both URLs.
- Direct file download through the available container downloader failed for both URLs.
- No response bytes, HTTP status body, CSV payload, or source retrieval receipt was obtained. Therefore neither file can be marked acquired or independently hashed. A URL pattern or attempted download is not acquisition evidence.

## 4. Date/session legitimacy check — important correction
Both dates fall on Sundays, but Sunday alone is not grounds to exclude them:
- NSE Capital Market circular `NSE/CMTR/76941` (19-Oct-2026) explicitly schedules a live Muhurat Trading session on Sunday 08-Nov-2026. Official source: https://archives.nseindia.com/content/circulars/CMTR76941.pdf
- NSE circular `NSE/COM/72351` (16-Jan-2026) confirms a live trading session on Sunday 01-Feb-2026 for the Union Budget, but the retrieved circular is from the Commodity Derivatives department; it does **not by itself prove the Capital Market segment's full-bhavcopy availability**. Official source: https://nsearchives.nseindia.com/content/circulars/COM72351.pdf
- Consequently, neither Sunday date was removed or relabelled. The 01-Feb-2026 cash-segment raw payload remains to be independently sourced.

## 5. Consolidated status
| Gate | Result |
|---|---:|
| Canonical sessions | 200 |
| Exact raw files already verified (reused Part-94) | 198 |
| New raw files recovered in Part-95 | 0 |
| Remaining UNKNOWN | 2 |
| Byte-size / SHA-256 / DATE1 verified | 198 / 200 |
| New source payloads received | 0 |
| Full raw integrity | NOT PASS |
| Fixed rolling backtest | NOT READY |

Remaining:
- `sec_bhavdata_full_01022026.csv` — 2026-02-01; expected 349,303 bytes; SHA-256 `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247`.
- `sec_bhavdata_full_08112026.csv` — 2026-11-08; expected 387,893 bytes; SHA-256 `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8`.

## 6. Fixed Rolling Backtest and Continuous Improvement Rule
- Preserve frozen chronological weekly cutoffs, >=20 verified warm-up sessions, PIT universe/ISIN continuity, source vintage/hash, and matured H+1/H+3/H+5 gates.
- Separate raw-date-only and eligible-universe populations; integer conservation and exact Decimal CSV/JSON parity.
- Track +2/+5/+10/+15/+20 target touches separately from cost-aware replay; no look-ahead or evaluation-window tuning.
- Record this failed retrieval as an append-only learning; do not repeat the same blind URL attempts without a changed retrieval method or new official source evidence.
- Continue high-impact source recovery and PIT-universe/session-spine acceptance. Do not run or report new backtest metrics until all gates pass.

## 7. Decision and invariants
- **PARTIAL / BLOCKED:** Library archive search and official NSE endpoint retrieval did not yield either raw payload.
- **198/200 remains the last verified union; no deterioration or new PASS.**
- No synthetic rows, fabricated timestamps, guessed mapping, date relabelling, forward-fill, paid API, external contact or spend.
- No Engine A–E / CORE-672 rebuild; no production selector, RANKING_SCORE or +1 PRESSURE_FADE change; no workflow dispatch, merge or production integration.
- Research spend ₹0. UNKNOWN is neither PASS nor FAIL.
