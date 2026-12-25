# Research Verification 106 — Part-31: NSE Special-Session Raw Archive Intake & QA
Date: 2026-12-16 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## 1. Mandatory continuity preflight
- Re-read the current GitHub Master Continuity Ledger, Part-30 report and continuity append, Part-30 QA registry, the Library-First & Zero-Reupload Continuity Policy (LFZCP-01), and prior expected-session reconciliation (RV122).
- Reused the accepted 200-file archive integrity evidence unchanged: Run 45027842316 / Artifact 14757294944; ZIP SHA-256 `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`; 200 manifest files; only 188 distinct embedded DATE1 values. No replay of that archive.
- Part-30 had not located the two raw date files. The user subsequently placed two ZIP archives in Library folder `/Full Bhavcopy and Security Deliverable data`; exact Library entries were confirmed and original bytes materialized. This supersedes Part-30's raw-bytes-pending status for these two dates only.
- No prior PASS artifact was overwritten; no production code, collector, Engine A–E, selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 or IPO-PLX was changed.

## 2. Library source inventory and original ZIP integrity
| Target session | Library path | ZIP bytes | ZIP SHA-256 | ZIP CRC test |
|---|---|---:|---|---|
| 2026-02-01 Union Budget special live session | `/Full Bhavcopy and Security Deliverable data/Reports-Archives-Multiple-01022026.zip` | 11,843,268 | `f2c56354374feb02ee1c0d4244f4eae46f05da377e485d0511aa140e36b515ac` | PASS |
| 2026-11-08 Diwali Muhurat live session | `/Full Bhavcopy and Security Deliverable data/Reports-Archives-Multiple-08112026.zip` | 8,567,501 | `d42e556338b128885046a2fec04558e4520e936fb59a9f8e46ecee1207584d2e` | PASS |

Both ZIPs opened successfully; no corrupt member was reported. The expected security-level member exists in each archive:
- `sec_bhavdata_full_01022026.csv` — 349,303 bytes; SHA-256 `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247`.
- `sec_bhavdata_full_08112026.csv` — 387,893 bytes; SHA-256 `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8`.

The ZIP archives contain 24 and 20 members respectively. These are NSE report bundles, not single-file CSV packages.

## 3. Security Bhavcopy row-level QA
| Check | 2026-02-01 | 2026-11-08 |
|---|---:|---:|
| Data rows | 3,079 | 3,474 |
| Columns | 15 | 15 |
| Embedded DATE1 distinct values | 1 (01-Feb-2026) | 1 (08-Nov-2026) |
| Unique SYMBOL values | 3,078 | 3,474 |
| Unique SYMBOL+SERIES+DATE1 keys | 3,079 | 3,474 |
| Duplicate composite keys | 0 | 0 |
| Blank cells | 0 / 46,185 | 0 / 52,110 |
| Header/schema parity | PASS | PASS |
| DATE1 target parity | PASS | PASS |

Nuance:
- 2026-02-01 has two AARTISURF rows, one EQ and one P1. They are distinct SYMBOL+SERIES+DATE1 records, not duplicate keys. All other symbols are unique within this file.
- Both files include multiple series; they are not EQ-only universe snapshots. Series counts are preserved in the JSON registry.
- `DELIV_QTY` and `DELIV_PER` contain literal hyphen markers for 130 rows (01-Feb) and 227 rows (08-Nov), respectively. These are non-numeric source markers, not blank cells; they must remain as source values and must not be silently coerced to zero. Other numeric fields were checked for parse failures; none were found.
- All rows have the expected 15 fields. The date string in every row agrees with the file's target date.

## 4. Session-spine impact — do not overstate coverage
RV122 identified 12 additional expected sessions needed to correct the 188/200 archive:
- 2026-11-08, the missing in-window Muhurat session;
- 2026-02-01 plus 2026-02-02 through 2026-02-06 and 2026-02-09 through 2026-02-13 (11 earlier sessions).

Part-31 has now verified raw security Bhavcopy files for:
- 2026-11-08: 1 of the 1 missing in-window special sessions.
- 2026-02-01: 1 of the 11 earlier sessions.
- Remaining earlier dates not yet supplied/verified: 2026-02-02, 03, 04, 05, 06, 09, 10, 11, 12, 13 (10 dates).

Therefore, 2 of the 12 missing expected-session files are now FOUND and row-level QA PASS; 10 of 12 remain NOT_CAPTURED / UNKNOWN. The accepted existing archive still has 188 unique dates. No 200-session panel was assembled or accepted in this part.

## 5. Provenance and limitations
- Library path, exact uploaded filenames, file sizes and original ZIP bytes are recorded. The filenames and report-bundle contents are consistent with the NSE All Reports report family previously identified in Part-30.
- A per-file NSE download receipt, exact original download URL, publication timestamp, and independent NSE-side checksum were not present in the inspected Library material. Accordingly, this part records raw-file integrity and structural/date QA, but does not claim independent end-to-end source-authenticity certification beyond the supplied archive provenance.
- The two ZIPs are user-supplied Library originals; no NSE endpoint was probed and no automated NSE collection was run.
- No data was merged into the accepted 200-file archive, no date was synthesized, no forward-fill/proxy was used, and no production/backtest metric was recalculated.

## 6. Acceptance matrix
| Gate | Status |
|---|---|
| Library exact entries and paths | PASS |
| Original ZIP byte counts and SHA-256 | PASS |
| ZIP CRC/member integrity | PASS |
| Security Bhavcopy extraction | PASS |
| 15-column schema and row completeness | PASS |
| Exact target DATE1 | PASS |
| Duplicate composite key check | PASS |
| Independent NSE receipt/publication provenance | UNKNOWN |
| 2 of 12 required raw session files | FOUND / QA PASS |
| Remaining 10 raw session files | NOT_CAPTURED / UNKNOWN |
| Corrected 200-distinct-session panel | BLOCKED |
| Production acceptance | NOT AUTHORIZED / UNCHANGED |

## Decision
`PART31_TWO_SPECIAL_SESSION_RAW_FILES_FOUND_AND_STRUCTURALLY_QA_PASS__200_SESSION_PANEL_STILL_BLOCKED`

Constraints: ₹0; free official-source route only; no paid APIs; no external contact; no automated NSE download; no synthetic data; no selector/ranking/CORE-672/Engine A–E/production changes.
