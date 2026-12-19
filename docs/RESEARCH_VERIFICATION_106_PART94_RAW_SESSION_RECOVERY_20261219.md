# PRECISION-WIRES V11.3 — Research Verification 106, Part-94
**Date:** 19-Dec-2026 | **Priority:** 100/100 — canonical raw-session integrity gate  
**Decision:** PARTIAL PASS — 198/200 verified; 2 remain UNKNOWN.

## Continuity preflight
Re-read the GitHub Master Continuity Ledger through Part-89, canonical 200-session manifest/QA and Part-93 report/QA. Reused Run #398 artifact #14757294944 and Library archive `nse-200-session-raw-archive-5.zip`. No new NSE collection, no 200-session rebuild, and no Engine A–E / CORE-672 rebuild.

## Source archive integrity
| Source | ZIP bytes | ZIP SHA-256 | Canonical files found |
|---|---:|---|---:|
| GitHub Run #398 artifact #14757294944 | 31,126,264 | `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898` | 188 |
| Library `nse-200-session-raw-archive-5.zip` | 26,279,303 | `3c15ceb5cd6cb3270515090eb8393d22f8ca609a6032d0d7e128c5b78fb57494` | 193 |

Both ZIP CRC checks passed. Archive-5 internal `qa/raw_archive_manifest.json` reports PASS, 200 raw files / 200 sessions; its SHA-256 is `479e93321433d305aab683ad1e8e6300d71f699634f971035822b031a48daf1b`. The archives share 183 canonical filenames; all 183 shared files match exact bytes and SHA-256.

## Recovery
Ten of Part-93's 12 artifact-scoped UNKNOWN files were found in archive-5. Each recovered file matched manifest byte size, raw SHA-256 and normalized embedded DATE1:
2026-02-02, 2026-02-03, 2026-02-04, 2026-02-05, 2026-02-06, 2026-02-09, 2026-02-10, 2026-02-11, 2026-02-12 and 2026-02-13.

## Consolidated result
| Gate | Result |
|---|---:|
| Canonical sessions | 200 |
| Run #398 verified | 188 |
| Archive-5 verified | 193 |
| Identical overlap | 183 |
| Unique verified union | **198/200** |
| Byte-size matches | 198 |
| SHA-256 matches | 198 |
| Embedded DATE1 exact matches | 198 |
| Conflicts / mismatches | 0 |
| Remaining UNKNOWN | **2** |

## Remaining UNKNOWN — no substitution
- `sec_bhavdata_full_01022026.csv` — 2026-02-01; expected 349,303 bytes; expected SHA-256 `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247`; source archive `Reports-Archives-Multiple-01022026.zip`.
- `sec_bhavdata_full_08112026.csv` — 2026-11-08; expected 387,893 bytes; expected SHA-256 `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8`; source archive `Reports-Archives-Multiple-08112026.zip`.

The two named source ZIPs were not found in the current Library file inventory. Expected manifest hashes are reference values only, not substitutes for raw bytes. Both sessions remain UNKNOWN.

## Fixed Rolling Backtest and Continuous Improvement Rule
- Fixed chronological weekly windows and frozen cutoffs; >=20 verified warm-up sessions; point-in-time universe/ISIN continuity; source-vintage integrity; matured H+1/H+3/H+5 labels.
- Separate RAW_DATE_ONLY and ELIGIBLE_UNIVERSE populations; integer conservation; exact Decimal CSV/JSON parity.
- Gross target-touch separate from cost-aware replay; report +2%, +5%, +10%, +15%, +20% by horizon; no look-ahead or evaluation-set tuning.
- Prioritize impact 60–100/100; append success/failure/UNKNOWN learnings.
- Do not start rolling backtests until both raw-file gaps and existing PIT-universe/session-spine gates are resolved.

## Acceptance / invariants
- PARTIAL PASS: 198/200 raw files match byte size, SHA-256 and embedded DATE1.
- NOT FULL PASS: two raw files remain UNKNOWN; 200/200 integrity is not achieved.
- ₹0; no synthetic rows, guessed mappings, date relabelling, forward-fill, paid APIs or external contact.
- No Engine A–E rebuild, CORE-672 rebuild, production selector/ranking change, workflow dispatch or production integration. UNKNOWN is neither PASS nor FAIL.
