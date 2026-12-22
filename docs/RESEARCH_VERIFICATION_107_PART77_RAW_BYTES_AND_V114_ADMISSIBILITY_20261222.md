# PRECISION-WIRES V11.3 — Research Verification 107, Part-77
**Date:** 22-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — original raw-byte integrity + V11.4 validation admissibility  
**Decision:** `PART77_RAW_ARCHIVES_STILL_UNAVAILABLE__CANONICAL_PANEL_RESEARCH_ONLY__V11_4_VALIDATION_BLOCKED`

## 1. Mandatory continuity / duplicate-work preflight
- Read the GitHub Master Continuity Ledger through Part-76; current ledger blob SHA before this Part: `d8fed91ab0a1a0a35b59177db2b417df67affeca`.
- Latest repository commits at preflight: Part-76 report/QA and ledger reconciliation; latest visible commit `9bcd78423354d66e152e1c553ec109d64a182e49`.
- Reused Part-75/76 exact archive dependency audit and Part-94 raw recovery manifest/QA. Did not repeat the 198 accepted-session hashes, prior broad Library catalogue scan, or NSE endpoint retries.
- No Engine A–E, CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2, or workflow changes.

## 2. Priority A — two original CSV/ZIP payloads
The exact source binaries are still not available in the retrieved Library evidence or current-turn attachments. No original ZIP or CSV bytes were materialized in this Part; therefore no actual ZIP SHA/CRC, member byte count, member SHA-256, or embedded DATE1 was newly verified.

| Session | Required original ZIP | Expected ZIP SHA-256 | Exact CSV member | Expected member bytes | Expected member SHA-256 |
|---|---|---|---|---:|---|
| 2026-02-01 | `Reports-Archives-Multiple-01022026.zip` | `f2c56354374feb02ee1c0d4244f4eae46f05da377e485d0511aa140e36b515ac` | `sec_bhavdata_full_01022026.csv` | 349,303 | `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247` |
| 2026-11-08 | `Reports-Archives-Multiple-08112026.zip` | `d42e556338b128885046a2fec04558e4520e936fb59a9f8e46ecee1207584d2e` | `sec_bhavdata_full_08112026.csv` | 387,893 | `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8` |

- These are manifest-pinned expected values, not newly observed bytes.
- Part-31's historical individual-QA PASS labels do not establish current binary availability or original NSE receipt/URL/publication timestamp.
- Consolidated raw integrity remains **198/200**, 2 UNKNOWN, 0 accepted mismatches; full raw gate NOT PASS/BLOCKED.
- Acceptance sequence when exact binary arrives: verify whole ZIP digest and CRC; extract only the named member; verify exact member byte count, SHA-256 and DATE1. No substitute, date relabelling, guessed mapping, forward-fill or mirror.

## 3. Priority B — V11.4 Historical Behavioural Selector validation readiness
- Existing research-only canonical 200-session EQ panel exists: 502,866 rows, 3,001 symbols, 200 dates (2026-02-01 to 2026-11-20), 51,130,989 bytes; SHA-256 `3346bda8a9cd8c937a6ebc94c16419a018fa4615fc1dfdbde411c0d04bfa641d`.
- This panel is structurally reconciled but explicitly **RESEARCH_ONLY**; PIT eligible-universe acceptance, historical ISIN continuity, source-vintage provenance, and backtest metrics are NOT_ACCEPTED. Its existence alone does not satisfy the validation gate.
- Existing matured-outcome evidence is not admissible for a new V11.4 validation: prior recovered-work index documents the forward-label defect (shift(-1) with trailing rolling/partial windows), unresolved H+5 JSON/CSV count mismatch (613 vs 616), and H+3 DATA_CONTAMINATED State with 24 matured observations, below the required minimum 50.
- Historical diagnostic counts +5% H+1 653/2,991; +10% H+3 458/2,975; +20% H+5 164/2,966 remain explicitly NOT_VALIDATED. They are not accepted precision/recall/F1/capture-rate results.
- Therefore the Part-77 condition “if canonical panel and matured outcome data exist” is only partially met: a research-only panel exists, but no clean, leakage-safe, reconciled matured outcome dataset is established. **No V11.4 performance validation was run or claimed.**
- Required next validation prerequisites: resolve exact fully matured exchange-session forward labels; reconcile H+5 row-level CSV/JSON parity; restore/verify PIT universe + ISIN continuity and source-vintage gates; establish >=50 clean matured observations for each state/horizon before state calibration; then perform frozen, leakage-safe walk-forward evaluation and report precision, recall, F1, target-hit/capture, false positives and missed winners.

## 4. Invariants and status
- New original raw files recovered: 0.
- New raw size/hash/DATE1 checks: 0.
- Accepted raw sessions: 198/200; UNKNOWN: 2; mismatches: 0.
- V11.4 validation: BLOCKED / NOT_ADMISSIBLE; no performance claim promoted.
- Synthetic rows, fabricated timestamps, substitution, guessed mapping, forward-fill: false.
- Production/selector/ranking/threshold changes: false.
- Engine A–E / CORE-672 rebuild: false.
- Workflow dispatched: false.
- Paid APIs / external contact / spend: none; ₹0.

## 5. Next action
Recover only the two exact original ZIPs or exact raw CSV members with their original bytes; verify ZIP digest/CRC and member byte-size/SHA-256/DATE1. In parallel, keep V11.4 at BLOCKED until the known forward-label, H+5 parity, PIT-universe and matured-observation gates are independently resolved. Do not rerun old PASS work.
