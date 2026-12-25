# PRECISION-WIRES V11.3 — Research Verification 107, Part-23
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Scope:** Read-only reconciliation of January-2026 Week-2 frozen date keys and correction of the Part-17 manifest-recovery status. No raw-data acquisition, no processing, no backtest.

## Decision
`PART23_JAN2026_DATE_KEYS_RECOVERED_FROM_PART2_GITHUB_MANIFEST__PART17_LIBRARY_SEARCH_LIMITATION_CLARIFIED__RAW_PIT_PERMISSION_GATES_STILL_BLOCKED`

## 1. Mandatory continuity preflight — PASS
- Re-fetched the current Master Continuity Ledger, Part-22 report and Part-22 QA from the repository default branch.
- Reused Part-21 Amendment A1 and Part-21 continuous-improvement findings; no Engine A–E, CORE-672, canonical Feb–Nov panel, Part-19 workbook, or raw archive rebuild.
- Current ledger blob SHA returned by GitHub fetch: `bb0563b7def48831a2bac9e102c5741ccb9c4b14`.
- Part-22 report blob SHA: `fd25f6078ef053895492759caad00bebb40307e2`; Part-22 QA blob SHA: `706742aec5e2663502bcdb4107856793010adffd`.

## 2. Exact original date-key recovery — PASS (requirements only)
Re-fetched the exact GitHub source files named in the Part-2 ledger entry:
- Original requirements manifest: `qa/results/part2_jan2026_week2_session_requirements_manifest_20261219.json`; Git blob SHA `9c143772015bf850a4bde9afd64e2006f002d565`.
- Part-2 report: `docs/RESEARCH_VERIFICATION_107_PART2_JAN2026_WEEK2_FIXED_ROLLING_BACKTEST_GATE_20261219.md`; Git blob SHA `1f3e7756deb72a0c868841a60765ebf0f8950eef`.
- The manifest explicitly contains 20 warm-up date keys, five target cutoffs and five original forward-date keys. Counts reconcile to 20 + 5 + 5 = 30 distinct date keys.

### 20 warm-up dates
2025-12-05, 2025-12-08, 2025-12-09, 2025-12-10, 2025-12-11, 2025-12-12, 2025-12-15, 2025-12-16, 2025-12-17, 2025-12-18, 2025-12-19, 2025-12-22, 2025-12-23, 2025-12-24, 2025-12-26, 2025-12-29, 2025-12-30, 2025-12-31, 2026-01-01, 2026-01-02.

### Five target cutoffs
2026-01-05, 2026-01-06, 2026-01-07, 2026-01-08, 2026-01-09.

### Forward dates
- Original Part-2 manifest: 2026-01-12, 13, 14, 15, 16.
- Part-20 official NSE holiday audit and Part-21 Amendment A1: 2026-01-15 is a Capital Market holiday; the corrected research candidate set is 2026-01-12, 13, 14, 16, 19. 19-Jan remains a candidate pending original raw DATE1 and session-spine proof.

## 3. Part-17 finding — precise correction
- Part-17 searched the Library for a January-specific manifest and did not surface it there. Its statement that the exact warm-up date keys were “not recovered” was therefore accurate only for that bounded Library search, not for the repository's original GitHub requirements manifest.
- The original manifest is present in GitHub and was directly re-fetched in this Part-23. Part-21 independently records that it reused the exact warm-up and cutoff keys from this same manifest.
- Corrected state: **date-key specification recovered and reconciled (PASS)**. This does not upgrade raw acquisition, exchange-session observation, source provenance, or data acceptance.
- The Feb–Nov canonical 200-session manifest remains a different population and was not used to reconstruct January dates.

## 4. Gates that remain blocked / unknown
| Gate | Part-23 status |
|---|---|
| Original 20 warm-up date keys | PASS — requirements manifest only |
| Five target cutoff keys | PASS — requirements manifest only |
| A1 five forward candidate keys | PASS — specification only; 19-Jan actual session still UNKNOWN |
| Original January raw NSE files | 0/30 evidenced; unchanged |
| Source receipts, raw bytes, SHA-256, schema, DATE1, duplicate QA | NOT VERIFIED / NOT RUN |
| January PIT CM-MII and SYMBOL+SERIES+ISIN | UNKNOWN |
| NSE downstream simulation-use permission | UNRESOLVED / BLOCKED |
| Exact-session matured H+1/H+3/H+5 | NOT VERIFIED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| 2%–20% performance | UNKNOWN / NOT ACCEPTED |

## 5. Continuous-improvement disposition
The Part-17 issue was a retrieval-scope/reporting discrepancy, not a missing date specification: Library-only discovery did not surface the file, while the exact requirements manifest remained in GitHub. Future continuity checks must query the canonical GitHub path before describing the frozen date keys as unrecovered. Do not repeat the same broad Library search.

Next admissible high-impact step remains permission-independent recovery of a newly surfaced, exact-identity retained January artifact, or authoritative permission evidence. Do not access/download/scrape/probe NSE or process raw NSE files for this simulation while the permission gate is unresolved and external contact is prohibited.

## 6. Invariants
₹0; free official sources only; no external contact; no NSE download/scraping/endpoint probing; no raw processing; no synthetic rows, fabricated timestamps, guessed mappings, date relabelling, forward-fill, proxy labels or cross-window substitution. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. No workflow, test, merge, deployment or backtest. UNKNOWN is neither PASS nor FAIL.
