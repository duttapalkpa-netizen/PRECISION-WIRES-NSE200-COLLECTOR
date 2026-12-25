# Research Verification 121 — Corrected 20-Nov-2026 PIT Security Master Validation

Date: 10-Dec-2026
Scope: Library archive identification, raw-file integrity, 20-Nov-2026 NSE CM security master validation, and same-date bhavcopy identity reconciliation.

## Archive
- Library file: `/Reports-Archives-Multiple-20112026.zip`
- Exact size: 13,617,588 bytes.
- Archive SHA-256: `941f5c46fc6d6c9c505a152a747bb025134f789265893cfa86e52ef332f32d59`.
- 25 members, including `NSE_CM_security_20112026.csv.gz` (1,564,844 bytes) and `BhavCopy_NSE_CM_0_0_0_20261120_F_0000.csv.zip`.

## Corrected parser and schema QA
All identifier/code columns were parsed as strings with default NA-token coercion disabled (`dtype=str, keep_default_na=False`). This preserves the legitimate NSE series code `NA`.
- GZIP integrity: PASS.
- Decompressed security master: 48,153 rows, 120 columns.
- Required fields present: `FinInstrmId`, `TckrSymb`, `SctySrs`, `ISIN`.
- `FinInstrmId`: 48,153 nonblank; 48,153 unique.
- `TckrSymb`: 48,153 nonblank.
- `SctySrs`: 48,153 nonblank; zero blank values.
- `ISIN`: 48,153 nonblank.
- `TckrSymb + SctySrs`: zero duplicate pairs.
- NSETEST-tagged rows: 23; preserve in raw evidence and exclude from eligible production universe pending explicit instrument-type policy.
- ISIN alone is not a unique instrument key.
- Embedded GZIP SHA-256: `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d`.
- Decompressed CSV SHA-256: `63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad`.

## Same-date bhavcopy identity reconciliation
- Embedded bhavcopy date fields `TradDt` and `BizDt`: 2026-11-20.
- Bhavcopy rows: 3,742.
- `FinInstrmId` matched: 3,742/3,742.
- `ISIN` matched: 3,742/3,742.
- `TckrSymb` matched: 3,742/3,742.
- `SctySrs` matched: 3,742/3,742.
- No jointly blank series exception.

## Decision
- 20-Nov-2026 PIT NSE CM Security Master source: FOUND; archive, GZIP, schema and identity checks PASS.
- Same-date bhavcopy-to-master identity reconciliation: PASS (3,742/3,742).
- 23 NSETEST-tagged rows remain excluded from the eligible production universe until their explicit classification policy is applied.
- Expected Trading Session Reconciliation remains a separate gate; canonical 200-session panel remains BLOCKED pending 200 distinct expected sessions.
- Full-universe decision ledger remains NOT BUILT.
- No selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, engine or GCR state changed.

## Superseded erroneous statement
An earlier first-pass parse incorrectly treated literal series code `NA` as missing due to automatic NA coercion and reported 38 blank-series rows and six jointly blank bhavcopy series values. Those figures are WRONG and superseded by this corrected parse. The accepted values are zero blank series in the master and exact 3,742/3,742 matches on all four identity fields.

## Constraints
₹0, free official sources, no synthetic data, no forward-fill, no guessed mapping, no fabricated timestamps, no look-ahead, and no repeated PASS work.
