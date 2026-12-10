# Research Verification 121 — Correction: 20-Nov-2026 PIT Security Master Located

Date: 10-Dec-2026
Scope: Library archive identification, raw-file integrity, 20-Nov-2026 NSE CM security master validation, and same-date bhavcopy identity reconciliation.

## Correction to prior finding
The prior RV121 statement that the 20-Nov-2026 PIT Security Master was NOT_FOUND was incorrect because the 13.62 MB archive had not been identified. The Library contains:
- Archive: `Reports-Archives-Multiple-20112026.zip`
- Library path: `/Reports-Archives-Multiple-20112026.zip`
- Exact size: 13,617,588 bytes (13.62 MB decimal)
- Archive SHA-256: `941f5c46fc6d6c9c505a152a747bb025134f789265893cfa86e52ef332f32d59`

The archive contains 25 files, including:
- `NSE_CM_security_20112026.csv.gz` (1,564,844 bytes)
- `BhavCopy_NSE_CM_0_0_0_20261120_F_0000.csv.zip`

## Security master integrity and schema
- GZIP integrity test: PASS.
- Decompressed CSV: 48,153 data rows, 120 columns.
- Required identity fields present: `FinInstrmId`, `TckrSymb`, `SctySrs`, `ISIN`.
- `FinInstrmId`: 48,153 nonblank and unique.
- `TckrSymb`: 48,153 nonblank.
- `ISIN`: 48,153 nonblank.
- `SctySrs`: 48,153 nonblank; 0 rows blank when parsed with `dtype=str, keep_default_na=False` (the literal NSE series value `NA` must not be coerced to a missing value).
- `TckrSymb + SctySrs`: no duplicate pairs.
- 23 rows contain NSETEST dummy symbols; retain in raw evidence and explicitly exclude from eligible production universe.
- Repeated ISIN values occur across multiple instruments/series; ISIN alone is not a unique key.

Hashes:
- Embedded GZIP SHA-256: `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d`
- Decompressed CSV SHA-256: `63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad`

## Same-date bhavcopy identity reconciliation
Embedded bhavcopy declares both `TradDt` and `BizDt` as 2026-11-20 and contains 3,742 rows.
- All 3,742/3,742 `FinInstrmId` values matched the dated security master.
- `ISIN` matched for 3,742/3,742.
- `TckrSymb` matched for 3,742/3,742.
- `SctySrs` matched for all 3,736 nonblank series values; the remaining 6 rows have blank series in both files (not a disagreement).

## Decision
- 20-Nov-2026 PIT NSE CM Security Master: FOUND; source-date and raw-integrity checks PASS.
- Same-date bhavcopy-to-master instrument identity reconciliation: PASS for all 3,742 rows, with six jointly blank series values explicitly preserved as UNKNOWN/blank.
- Security-master completeness caveat: 38 blank series rows and 23 NSETEST dummy rows require explicit handling before constructing the production eligible universe.
- 200-session canonical panel remains NOT PASS/BLOCKED until the independent Expected Trading Session Reconciliation is completed.
- Full-universe decision ledger remains NOT BUILT.
- No production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, engines, or GCR state changed.

## Next bounded actions
1. Build an eligibility-filtered PIT universe view from this exact dated snapshot; do not delete or rewrite raw source rows.
2. Explicitly classify zero blank-series rows and 23 NSETEST rows; do not silently infer series or treat test instruments as live securities.
3. Continue expected-session reconciliation using official NSE holiday calendar and the 188 embedded DATE1 sessions; preserve 12 duplicate holiday payload adjudications.
4. After session spine acceptance, build one-cutoff full-universe decision ledger against the existing canonical panel.

Constraints: ₹0, free official sources, no synthetic data, no forward-fill, no guessed mapping, no fabricated timestamps, no look-ahead, and no repeated PASS work.


## QA correction (10-Dec-2026)
A second independent parse identified a parser-default defect in the first summary: pandas' default NA-token coercion treated the literal series value "NA" as missing. Re-parsed with `dtype=str, keep_default_na=False`.
- SctySrs nonblank: 48,153/48,153; blank: 0.
- `FinInstrmId` unique: 48,153/48,153; `TckrSymb` nonblank 48,153/48,153; `ISIN` nonblank 48,153/48,153.
- Ticker+series duplicate pairs: 0.
- NSETEST-tagged rows: 23.
- Bhavcopy identity comparison: all 3,742/3,742 match on FinInstrmId, ISIN, TckrSymb, and SctySrs; both date columns are 2026-11-20.
- Corrected disposition: no blank-series rows; 23 NSETEST rows remain explicitly excluded from the eligible universe pending documented policy. Earlier report text claiming 38 blank-series rows and six jointly blank bhavcopy series values is superseded and must not be used.
