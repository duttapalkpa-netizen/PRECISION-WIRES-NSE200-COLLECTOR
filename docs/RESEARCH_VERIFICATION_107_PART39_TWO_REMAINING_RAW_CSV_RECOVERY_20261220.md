# PRECISION-WIRES V11.3 — Research Verification 107, Part-39
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100 — close the two remaining canonical raw-session integrity gaps  
**Decision:** `PART39_BOTH_REMAINING_RAW_CSVS_RECOVERED__200_OF_200_BYTE_SHA256_DATE1_PASS__BACKTEST_STILL_BLOCKED_BY_PIT_AND_PERMISSION_GATES`

## 1. Mandatory continuity preflight
- Refreshed the GitHub Master Continuity Ledger through Part-38.
- Reused Part-94's raw recovery manifest, canonical 200-session SHA-256 manifest, and prior 198/200 byte/hash/DATE1 reconciliation. No Engine A–E, CORE-672, panel, or 200-session archive rebuild.
- Located the two exact source ZIPs in the existing Library folder `/Full Bhavcopy and Security Deliverable data/`; no new NSE download or endpoint access was performed.

## 2. Exact original archive verification
| Archive | Bytes | SHA-256 | ZIP CRC |
|---|---:|---|---|
| `Reports-Archives-Multiple-01022026.zip` | 11,843,268 | `f2c56354374feb02ee1c0d4244f4eae46f05da377e485d0511aa140e36b515ac` | PASS |
| `Reports-Archives-Multiple-08112026.zip` | 8,567,501 | `d42e556338b128885046a2fec04558e4520e936fb59a9f8e46ecee1207584d2e` | PASS |

Both ZIPs passed archive integrity testing and each contained the exact canonical CSV filename expected for its session.

## 3. Raw CSV byte/hash/DATE1 reconciliation
| Canonical file | Actual bytes | Expected bytes | Raw SHA-256 | Embedded DATE1 | Rows | Result |
|---|---:|---:|---|---|---:|---|
| `sec_bhavdata_full_01022026.csv` | 349,303 | 349,303 | `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247` | `01-Feb-2026` → `2026-02-01` | 3,079 | PASS |
| `sec_bhavdata_full_08112026.csv` | 387,893 | 387,893 | `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8` | `08-Nov-2026` → `2026-11-08` | 3,474 | PASS |

For both CSVs:
- Actual byte count exactly matches the canonical manifest.
- Actual raw-byte SHA-256 exactly matches the canonical manifest.
- The embedded `DATE1` column contains exactly one distinct date and normalizes to the expected session date.
- No date relabelling, synthetic rows, substitution, or forward-fill was used.

## 4. Consolidated 200-session raw integrity
Part-94 independently verified 198/200 sessions. Part-39 recovered and reverified the remaining two exact original payloads. Combined result:
- Canonical sessions: 200.
- Raw byte-size matches: **200/200**.
- Raw SHA-256 matches: **200/200**.
- Embedded DATE1 exact matches: **200/200**.
- Mismatches: 0.
- Remaining raw-byte UNKNOWN: **0**.

The two archives are retained user-supplied Library evidence. Their archive hashes and member CSV hashes are verified, but original NSE receipt/URL/publication timestamp provenance for these two user-supplied archives remains UNKNOWN. Therefore raw-byte integrity is PASS; original-source provenance is not promoted to PASS.

## 5. Fixed Rolling Backtest gate status
| Gate | Current status |
|---|---|
| Canonical raw bytes / SHA-256 / DATE1 | **PASS 200/200** |
| Canonical date spine uniqueness/order | PASS (Part-38) |
| PIT active/eligible membership | NOT ACCEPTED |
| Historical per-session ISIN continuity | NOT ACCEPTED |
| Source vintage / original NSE provenance for two supplied archives | UNKNOWN |
| Applicable NSE simulation-use permission | UNRESOLVED / BLOCKED |
| Matured H+1/H+3/H+5 labels and no-lookahead proof | NOT VERIFIED |
| Fixed Rolling Backtest | **BLOCKED / NOT RUN** |

**Important:** 200/200 raw integrity closes only the raw-file gate. It does not establish point-in-time universe membership, ISIN continuity, permission, source vintage, or matured labels. Do not start the Fixed Rolling Backtest until all mandatory gates pass. Do not claim 2%–20% predictive performance from this raw integrity result.

## 6. Next highest-priority work
1. Reconcile dated PIT active/eligible membership and per-session ISIN continuity from already-retained official evidence; preserve unmatched/unknown identities without guessed mappings.
2. Separately resolve applicable NSE simulation/backtest-use permission and source-vintage evidence.
3. Verify matured H+1/H+3/H+5 labels and no-lookahead; then re-evaluate the fixed rolling admission gate. Backtest only after all gates PASS.

## 7. Invariants
- Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
- No synthetic rows, fabricated timestamps, guessed mappings, date relabelling, forward-fill, or proxy labels.
- UNKNOWN is neither PASS nor FAIL.
- ₹0; free existing Library/GitHub evidence only.
- No production integration, code edit, workflow dispatch, new NSE acquisition, or external contact.
