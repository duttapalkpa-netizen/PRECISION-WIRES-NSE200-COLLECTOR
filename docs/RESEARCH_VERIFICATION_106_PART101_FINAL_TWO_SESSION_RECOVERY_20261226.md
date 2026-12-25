# Research Verification 106 — Part-101: Final Two Raw Sessions Recovered

Date: 26-Dec-2026 | Priority: 100/100 | Research-only, read-only recovery

Decision: PART101_RAW_FILE_INTEGRITY_AND_SESSION_DATE_SPINE_PASS_200_OF_200__OFFICIAL_SOURCE_VINTAGE_REMAINS_UNKNOWN_FOR_12_ENTRIES__PIT_ISIN_AND_BACKTEST_GATES_BLOCKED

## Continuity preflight
Re-read the Master Continuity Acceptance Ledger through Part-100. Reused Part-91 F-01, Part-92 structural manifest QA, Part-94 raw recovery (198/200), Part-95 final-two retrieval diagnosis, and Part-99/100 official-source route audits. No duplicate checks on the 198 prior verified files. Created an isolated research branch; no main or production changes.

## Final two raw files recovered from current Library
Both exact filenames were found in the current Library despite being absent from the earlier Part-95 inventory snapshot. Raw bytes were materialized and independently rehashed.

| Session | Actual/expected bytes | SHA-256 | Embedded DATE1 | Rows | Duplicate SYMBOL+SERIES+DATE1 |
|---|---:|---|---|---:|---:|
| 2026-02-01 | 349,303 / 349,303 | 18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247 | 01-Feb-2026 | 3,079 | 0 |
| 2026-11-08 | 387,893 / 387,893 | 0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8 | 08-Nov-2026 | 3,474 | 0 |

Both byte counts and SHA-256 values exactly match the canonical 200-session manifest. Each file has 15 columns and one embedded DATE1 matching the manifest date.

## Session-date semantics
The canonical manifest has 200 unique chronological dates; Part-92 structural QA confirms all 200 filename dates match manifest dates. No official 2026 NSE CM holiday appears in the manifest. The only weekend dates are:
- 01-Feb-2026: NSE Capital Market circular NSE/CMTR/72349 confirms a live Budget-day session; NSE Clearing circular CMPT/72384 independently references that live CM session.
- 08-Nov-2026: official NSE Capital Market circular NSE/CMTR/76941 confirms the Diwali Muhurat live trading session.
Neither date is an ordinary weekend placeholder or holiday fallback.

## Consolidated result
- Canonical sessions: 200; unique manifest dates: 200.
- Previously verified files reused from Part-94: 198.
- Newly materialized and verified in Part-101: 2.
- Raw bytes + SHA-256 + embedded DATE1: 200/200.
- Raw-file mismatches: 0.
- Remaining raw-file/hash/DATE1 UNKNOWN: 0.
- Original NSE receipt/URL/publication-vintage UNKNOWN: 12 manifest entries.

Important boundary: raw-file integrity is now 200/200, but this does not prove every file was originally retrieved directly from NSE at the historical decision time. The two newly recovered files are marked in the canonical manifest as user-supplied Library report bundles with original NSE receipt/URL/publication timestamp UNKNOWN.

## Part-91 failure register disposition
- F-01 session-spine semantic corruption: raw completeness and date equality PASS for the canonical 200-session set; special-session semantics checked. Source-vintage provenance remains PARTIAL/UNKNOWN.
- F-02 denominator mismatch: OPEN.
- F-03 PIT universe/identity: OPEN; 36 unmatched and 3 ISIN conflicts from Part-98 remain unresolved.
- F-04 H+1/H+3/H+5 maturity and look-ahead: OPEN / NOT_VALIDATED.
- F-05 source-vintage provenance: OPEN for 12 entries.
- F-06 gross target-touch versus executable performance: OPEN.
- F-07 frozen selector attribution: OPEN / BLOCKED.
- F-08 historical H+5 JSON/CSV discrepancy: OPEN.

## Acceptance
| Gate | State |
|---|---|
| 200-file raw byte/hash/DATE1 integrity | PASS |
| 200 unique chronological session dates | PASS |
| Weekend session legitimacy | PASS |
| Original NSE retrieval/vintage provenance | UNKNOWN / PARTIAL |
| PIT active/eligible membership | NOT_ACCEPTED |
| Historical ISIN continuity | NOT_ESTABLISHED |
| Matured H+1/H+3/H+5 | NOT_VALIDATED |
| Fixed rolling backtest | NOT_READY |
| 2%-20% selector capture / Best-3 lists | NOT_VALIDATED |
| Formal Final Acceptance | BLOCKED |

## Invariants and next action
INR 0. No paid APIs, synthetic data, guessed mappings, fabricated timestamps, forward-fill, date relabelling, look-ahead, workflow dispatch, merge or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56x12), Engines A-E, IPO-PLX V2 and GCR unchanged.

Next highest-impact action: resolve the 12 original NSE source receipts/vintage gaps and the exact date-aligned NSE-listed CM-MII/ISIN identity gate. Only after PIT eligibility, denominator parity and mature labels pass may the fixed chronological rolling backtest start. Do not publish target-mover picks or performance claims before those gates pass.
