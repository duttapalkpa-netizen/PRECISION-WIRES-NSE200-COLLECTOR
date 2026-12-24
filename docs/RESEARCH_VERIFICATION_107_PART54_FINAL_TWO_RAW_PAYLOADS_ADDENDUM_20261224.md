# Research Verification 107 — Part-54 Addendum: recovery of the final two raw session files
Date: 2026-12-24 (Asia/Kolkata)
Priority: 100/100
Scope: verify two user-supplied Library CSV byte payloads against the canonical Part-94 manifest; no new NSE access or market-data acquisition.

## Preflight and prior state
- Reused Part-54 special-session classification and Part-94 canonical 200-session manifest/QA.
- Prior accepted raw-file state: 198/200; remaining entries were 01-Feb-2026 and 08-Nov-2026.
- The two dates are valid live equity sessions: 01-Feb-2026 Union Budget special session and 08-Nov-2026 Muhurat session, as documented in the original Part-54 report.
- No previously accepted PASS task was repeated.

## Newly verified raw payloads
| File | Bytes actual / expected | SHA-256 actual / expected | DATE1 | Rows | Duplicate SYMBOL+SERIES keys |
|---|---:|---|---|---:|---:|
| sec_bhavdata_full_01022026.csv | 349,303 / 349,303 | 18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247 / exact match | 01-Feb-2026 (3,079/3,079 rows) | 3,079 | 0 |
| sec_bhavdata_full_08112026.csv | 387,893 / 387,893 | 0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8 / exact match | 08-Nov-2026 (3,474/3,474 rows) | 3,474 | 0 |

Method: materialized the exact Library raw files; computed SHA-256 over original bytes; parsed CSV with UTF-8-SIG and whitespace-aware CSV parsing; checked the full row-level DATE1 set and SYMBOL+SERIES key uniqueness. Both files' bytes match the expected canonical manifest size and digest exactly.

## Acceptance update
- Two previously missing raw payloads: PASS — bytes, expected SHA-256, and embedded DATE1 verified.
- Duplicate SYMBOL+SERIES keys in these two files: PASS — zero.
- Canonical raw-file byte/hash/DATE1 coverage: 200/200, conditional on the already accepted 198 plus these two exact matches.
- Full 200-session exchange-spine completeness: NOT CERTIFIED by this addendum; calendar/session membership of every date remains a separate gate.
- Source provenance: PARTIAL/UNKNOWN — files were present as user-supplied Library CSVs; original NSE receipt/URL/publication timestamp and original source ZIPs were not independently recovered. Matching the canonical expected hashes establishes byte identity to the manifest, not the original acquisition chain or permission.
- PIT active/eligible membership: 0 accepted / BLOCKED.
- Historical per-session ISIN continuity: NOT ESTABLISHED.
- NSE retention/downstream simulation-use permission: UNRESOLVED / HARD GATE.
- Matured H+1/H+3/H+5 label disposition and same-population metrics: NOT ACCEPTED.
- Fixed Rolling Backtest: BLOCKED / NOT RUN.
- 2%–20% stock-capture performance: NOT VALIDATED; no stock recommendations generated from these two date files.

## Non-actions and invariants
No NSE request/download/endpoint probe, no external contact, no workflow dispatch, no tests or backtest, no production integration, no selector/ranking/Engine A–E/CORE-672 changes, and no spend. No synthetic rows, guessed mappings, fabricated timestamps, date relabelling, forward-fill, or look-ahead.

## Decision
PART54_FINAL_TWO_RAW_PAYLOADS_BYTE_SHA256_DATE1_VERIFIED__RAW_FILE_COVERAGE_200_OF_200__PROVENANCE_PIT_ISIN_PERMISSION_AND_BACKTEST_GATES_REMAIN_OPEN
