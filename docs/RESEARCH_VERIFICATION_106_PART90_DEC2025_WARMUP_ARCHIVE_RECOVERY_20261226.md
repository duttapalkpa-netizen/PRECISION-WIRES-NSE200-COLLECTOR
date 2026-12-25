# Research Verification 106 — Part-90 December 2025 Warm-up Archive Recovery

Date: 26-Dec-2026 (Asia/Kolkata)  
Branch: `audit/part90-library-session-coverage`  
Scope: read-only inspection of existing Library archives; no new NSE acquisition.

## Decision

`PART90_DEC_WARMUP_ARCHIVE_AUDIT_PARTIAL_PASS__15_OF_20_COMPLETE_BHAVCOPY_MII_SESSIONS__4_SESSIONS_MISSING__24DEC_MII_MISSING__PROVENANCE_UNKNOWN__BACKTEST_BLOCKED`

## Preflight and continuity

- Re-read Part-90 Library coverage report, manifest and QA; Part-91 failure diagnosis; Part-92 session-spine manifest regression; latest visible main-branch Part-89 ledger records.
- Part-90's required next action was to inspect December 2025 archives for the 20 pre-January warm-up sessions before relying on the January 2026 Week-1 provisional workbook calculation.
- Existing Library index `06_Library_Files_Index.json` was inspected programmatically across all 3,732 entries. No differently named December 2025 daily archive/raw files were found for the missing dates.
- No new NSE download was attempted. Original official NSE download receipts and exact retrieval timestamps were not present in the inspected Library index.

## 20 expected warm-up sessions

03, 04, 05, 08, 09, 10, 11, 12, 15, 16, 17, 18, 19, 22, 23, 24, 26, 29, 30 and 31 December 2025. NSE Circular NSE/CMTR/65587, Circular Ref. 170/2024, lists 25-Dec-2025 (Christmas) as a CM trading holiday; it is excluded.

## Inventory result

| Gate | Result |
|---|---:|
| Existing Library archives inspected | 16 |
| ZIP CRC PASS | 16/16 |
| Embedded-date Bhavcopy members found | 16/20 expected sessions |
| MII gzip members decompressed/integrity PASS | 15/20 expected sessions |
| Complete Bhavcopy + MII sessions | 15/20 |
| Duplicate (DATE1, SYMBOL, SERIES) keys in present Bhavcopy files | 0 |
| Original NSE receipt/vintage proof | UNKNOWN |

### Missing or defective session evidence

- No archive/raw file located for: 2025-12-03, 2025-12-04, 2025-12-22, 2025-12-31.
- 24-Dec-2025 Bhavcopy exists only inside `Reports-Archives-Multiple-25122025.zip`; embedded `DATE1` is 24-Dec-2025, not the filename date 25-Dec-2025. The archive has no `NSE_CM_security_24122025.csv.gz` member. This is not a complete session bundle.
- 25-Dec-2025 is an official market holiday; the incorrectly named 25-Dec archive is not counted as a session.
- The other 15 sessions have one Bhavcopy CSV and one MII gzip member. All 16 ZIP CRC checks passed. All 15 MII gzip members decompressed and parsed as 120-column CSVs. Present Bhavcopy files had one embedded DATE1 matching the actual session and zero duplicate (DATE1, SYMBOL, SERIES) keys.

## Integrity and artifacts

- Per-session ZIP SHA-256, Bhavcopy SHA-256/row counts/duplicate-key results, MII gzip SHA-256/row counts and receipt state are recorded in `qa/results/part90_dec2025_20_session_coverage_20261226.csv`.
- Machine-readable coverage summary is in `qa/results/part90_dec2025_archive_inventory_20261226.json`.
- CSV SHA-256: `7d16f7a0dc0cc206c33d69e716175613ebcee2eae0a4c9ccf1782f3b74290f77`.
- JSON SHA-256: `160d4b2c66df4ef9f6df21891fb7810a645eb16e7f52ffec7fa6fd22e12542f2` (local generated summary source; GitHub copy is recorded in the QA commit).
- Library upload metadata does not independently prove original NSE URL, retrieval timestamp or publication vintage.

## Exact acceptance boundary

| Gate | State |
|---|---|
| Inventory search across 3,732 Library index entries | PASS (bounded to this index snapshot) |
| ZIP CRC for 16 found archives | PASS 16/16 |
| Complete Bhavcopy + MII warm-up bundles | PARTIAL 15/20 |
| 20-session warm-up raw archive completeness | BLOCKED — 4 sessions absent; 24-Dec MII absent |
| Original NSE URL/retrieval receipt/vintage | UNKNOWN |
| PIT universe and ISIN continuity | NOT_ESTABLISHED |
| January fixed rolling backtest | BLOCKED_NOT_RUN |
| Matured H+1/H+3/H+5 | NOT_VALIDATED |
| 2%–20% selected-stock capture / final acceptance | NOT_VALIDATED |

## Controls

₹0 spend. Existing Library bytes only. No external contact, workflow dispatch, merge, production integration or selector modification. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2 and GCR remain unchanged. V11.3 replay, V11.4 selector and GCR remain separate. UNKNOWN is neither PASS nor FAIL.

## Next mandatory action

Recover the four missing session bundles (03, 04, 22, 31 Dec) and the 24-Dec MII file only through an admitted, permission-compliant source/receipt path; then verify original bytes, embedded DATE1, schema, SHA-256, PIT membership and ISIN continuity. Do not run the January rolling backtest until warm-up and source-provenance gates pass.
