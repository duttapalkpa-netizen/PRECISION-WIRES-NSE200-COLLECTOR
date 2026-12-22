# PRECISION-WIRES Research Verification 107 — Part-76
Date: 22-Dec-2026
Priority: 100/100 — reconcile contradictory source QA and close evidence gap
Decision: PART76_MANIFEST_QA_RECONCILED__PART31_INDIVIDUAL_PASS_IS_NOT_RAW_BYTES_RECOVERY__198_OF_200_GATE_REMAINS_BLOCKED

## Preflight
- Re-read Master Continuity Ledger through Part-75 (pre-Part-76 blob SHA ca6d5d68f7b1f53692614e47f17fae05c839020d), Part-75 report, Part-94 recovery report/manifest/QA, canonical 200-session SHA-256 manifest and canonical QA.
- Library semantic search repeated only for exact two CSV and ZIP names and relevant canonical artifacts. No source ZIP or raw CSV bytes were surfaced; manifest/QA and Library index files were surfaced. No binary was materialized; no actual hash recomputed.
- No Engine A–E, CORE-672, selector, 198-file rehash, NSE URL or API retry.

## High-impact reconciliation
- Canonical 200-session SHA-256 manifest (2026-12-16) lists both target files with expected byte count and SHA-256 and labels each `PART31_INDIVIDUAL_QA_PASS`.
- The same canonical QA classifies source authenticity for the two special files as `USER_SUPPLIED_ARCHIVE_PROVENANCE_ONLY`, with original NSE receipt/URL/publication timestamp UNKNOWN.
- Part-94 raw recovery manifest explicitly lists both as `UNKNOWN_RAW_BYTES_NOT_RETRIEVED`; Part-94 total is 198/200.
- Therefore Part-31's individual QA label is historical evidence that an earlier isolated QA check passed, but it does NOT demonstrate that the original ZIP or raw CSV bytes are currently retained and independently available for the consolidated Part-94 200-session gate. It also does not resolve original NSE acquisition provenance. Do not silently upgrade the current consolidated gate.
- This resolves the apparent discrepancy in scope: historical per-file QA label vs current consolidated raw-byte recoverability/provenance acceptance.

## Exact target facts
- 2026-02-01: `sec_bhavdata_full_01022026.csv`; 349,303 bytes; SHA-256 `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247`; source ZIP `Reports-Archives-Multiple-01022026.zip`; expected ZIP SHA-256 `f2c56354374feb02ee1c0d4244f4eae46f05da377e485d0511aa140e36b515ac`.
- 2026-11-08: `sec_bhavdata_full_08112026.csv`; 387,893 bytes; SHA-256 `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8`; source ZIP `Reports-Archives-Multiple-08112026.zip`; expected ZIP SHA-256 `d42e556338b128885046a2fec04558e4520e936fb59a9f8e46ecee1207584d2e`.

## Result
- New raw payloads recovered: 0. Archive SHA/CRC and actual member bytes/DATE1 not verified in this part.
- Consolidated raw integrity: 198/200 verified, 2 UNKNOWN, 0 accepted mismatches; NOT PASS/BLOCKED.
- No whole-Library absence claim: semantic search surfaced no raw binaries; previous listing was incomplete.

## Next action
- Do not ask for all research files. Obtain only either original ZIP (preferably both) or exact raw CSV member bytes. On receipt verify archive/member SHA-256, ZIP CRC, byte count and DATE1. Keep historical Part-31 individual QA label and current Part-94 UNKNOWN status separately documented until binary evidence resolves it.
- Since the raw gate is externally blocked, next high-impact research can proceed in a separate non-production track only if existing canonical panels and historical outcome files are present and their own gates are checked; do not claim V11.4 validated or production-ready.

## Invariants
No synthetic rows, substitute files, date relabelling, guessed mappings, forward-fill, backtest dispatch, production/selector/ranking/threshold change, Engine A–E / CORE-672 rebuild, paid sources, external contact or spend. ₹0.
