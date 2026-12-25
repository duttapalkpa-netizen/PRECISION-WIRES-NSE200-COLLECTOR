# PRECISION-WIRES V11.3 — Research Verification 107, Part-31
**Date:** 20-Dec-2026  
**Priority:** 100/100 — canonical raw-byte status conflict / rolling-backtest admission gate  
**Rule:** Fixed Rolling Backtest and Continuous Improvement Rule  
**Decision:** `PART31_RAW_STATUS_CONFLICT_AUDIT_COMPLETE__20260201_MANIFEST_QA_PASS_CONFLICTS_WITH_PART94_UNKNOWN__20261108_UNKNOWN_CONFIRMED__NO_BACKTEST`

## 1. Mandatory continuity preflight
- Re-read Master Continuity Ledger after Part-30 and the Part-30 report/QA; re-used the canonical 200-session manifest, canonical QA, Part-93 reconciliation and Part-94 recovery report/manifest.
- No Engine A–E, CORE-672, scanner, selector, ranking, raw archive or 200-session rebuild.
- Reused prior PASS evidence and targeted exact-filename Library search only. No broad rebuild/search sweep.

## 2. Critical contradiction discovered — 2026-02-01
The canonical manifest and QA contain a conflicting status:
- Canonical manifest entry for `sec_bhavdata_full_01022026.csv`: expected 349,303 bytes; expected SHA-256 `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247`; source archive `Reports-Archives-Multiple-01022026.zip`; provenance says user-supplied Library report bundle and original NSE receipt/URL/publication timestamp UNKNOWN; QA label says `PART31_INDIVIDUAL_QA_PASS`.
- Part-94's later raw-byte reconciliation explicitly lists this same file as one of the two remaining UNKNOWN files, says the exact source ZIP was not found in the current Library inventory, and says raw bytes were not retrieved.
- The Library exact-filename/archive search in this Part-31 did not surface the original ZIP or independently accessible raw CSV.

**Resolution:** Do not accept the manifest's PASS label as proof of raw-byte integrity. The latest direct recovery report takes precedence for actual byte verification: 2026-02-01 remains `UNKNOWN_RAW_BYTES_NOT_RETRIEVED` pending original raw payload retrieval and exact byte/SHA-256/DATE1 recomputation. Preserve the discrepancy as a provenance/status-registry defect; do not overwrite either historical record.

## 3. 2026-11-08 status
- `sec_bhavdata_full_08112026.csv`: expected 387,893 bytes; expected SHA-256 `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8`; expected source archive `Reports-Archives-Multiple-08112026.zip`.
- Part-94 reports exact source ZIP absent from current Library inventory and raw bytes not retrieved.
- Exact-filename search in Part-31 did not surface the source ZIP or raw CSV.
- Status remains `UNKNOWN_RAW_BYTES_NOT_RETRIEVED`; expected digest is reference-only and is not evidence that bytes match.

## 4. Rolling-backtest impact
| Gate | Result |
|---|---|
| 2026-02-01 raw-byte integrity | UNKNOWN (historical manifest label conflicts) |
| 2026-11-08 raw-byte integrity | UNKNOWN |
| Canonical session count | 200 listed; not 200 fully byte-verified |
| Prior Part-94 verified union | 198/200 |
| PIT eligible universe | NOT ACCEPTED |
| Source-use permission for NSE simulation | UNRESOLVED / BLOCKED |
| Exact H+1/H+3/H+5 maturity | NOT VERIFIED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |

A different week does not bypass source-use permission, PIT identity, 20-session warm-up, source-vintage, and maturity gates. No backtest result or target hit-rate is computed in this part.

## 5. Next eligible actions, ordered by impact
1. Recover original bytes for the two exact filenames only from already-held Library/user-supplied archives; verify archive CRC, exact bytes, SHA-256 and embedded DATE1. Do not download from NSE or probe endpoints.
2. Reconcile the canonical manifest's historical QA labels with the direct raw-byte recovery evidence; append a status correction/erratum without deleting prior audit history.
3. Resolve the independent PIT MII/ISIN identity and session-spine gates using already-held permitted evidence.
4. Resolve applicable written data-use permission before any simulation/backtest. If unavailable, do not process NSE data for simulation; seek a free official alternative whose terms expressly permit this use.
5. Only after every mandatory gate passes, execute multiple fixed chronological weekly rolling windows, separately report each window and carry forward all failure/missed-mover learnings without evaluation-set tuning.

## 6. Invariants and no-action log
- ₹0; no paid API; no external contact.
- No NSE request/download/scraping/endpoint probe; no raw-data processing; no backtest.
- No synthetic rows, guessed mappings, fabricated timestamps, date relabelling, forward-fill or proxy labels.
- Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
- UNKNOWN is neither PASS nor FAIL.

## 7. Conclusion
Part-31 completes a high-impact audit of raw-session status consistency. It finds a material manifest-versus-recovery conflict for 2026-02-01 and confirms 2026-11-08 remains unrecovered. The next task is exact-byte recovery/reconciliation from already-held files, not a new backtest. Rolling backtests remain blocked until the raw integrity, provenance, permission, PIT, warm-up and maturity gates are all met.
