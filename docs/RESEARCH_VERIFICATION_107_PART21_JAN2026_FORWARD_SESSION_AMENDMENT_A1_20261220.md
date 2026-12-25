# PRECISION-WIRES V11.3 — Research Verification 107, Part-21
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Scope:** Versioned correction to the January-2026 Week-2 forward-session specification; preserve all other frozen scope and record lawful data/permission gates. No NSE data acquisition, no raw-file processing, no PIT promotion, no backtest.

## Decision
`PART21_AMENDMENT_A1_APPROVED_FOR_RESEARCH_SCOPE__JAN19_SESSION_ADMISSION_PENDING__RAW_AND_PIT_GATES_BLOCKED`

## 1. Continuity preflight and PASS reuse
- Re-read the current Master Continuity Acceptance Ledger, Part-17 manifest-scope reconciliation, Part-20 official holiday audit, Part-12 NSE data-access/use gate, Part-16 evidence-gap register, and the Part-2 frozen session manifest.
- Reused the exact 20 warm-up dates and five target cutoffs from `qa/results/part2_jan2026_week2_session_requirements_manifest_20261219.json`; no date reconstruction, Engine A–E/CORE-672 rebuild, raw archive replay, or 200-session rebuild.
- The canonical 200-session manifest SHA-256 `ad31c8b18cb3261211e0a7809e558d57159fbae5a68f4eb5746e05a963e1723d` covers 2026-02-01..2026-11-20 only and is not used for January.

## 2. Amendment A1 — exact scope
The original forward list contained 15-Jan-2026. Official NSE Circular `NSE/CMTR/72260` (12-Jan-2026) confirms 15-Jan-2026 was a Capital Market trading holiday due to Maharashtra Municipal Corporation Elections. It cannot count as a trading session.

The approved research-scope amendment replaces only that invalid slot with 19-Jan-2026, preserving all other dates:
- Warm-up: unchanged 20 dates from 2025-12-05 through 2026-01-02, exactly as enumerated in the original Part-2 manifest.
- Signal cutoffs: unchanged 2026-01-05, 06, 07, 08, 09.
- Forward candidate set A1: 2026-01-12, 13, 14, 16, 19.
- Original date 2026-01-15 remains recorded as an official holiday and is excluded; it is never relabelled or compressed.
- 2026-01-19 is a Monday and is absent from the published 2026 CM holiday list, but this holiday-list evidence alone is not treated as proof of a raw observed session. Its final session admission requires an original date-stamped NSE source file with embedded DATE1=2026-01-19 and matching session-calendar evidence.

**Approval boundary:** A1 is approved as the corrected research-window specification, with 19-Jan explicitly marked `CANDIDATE_SESSION_PENDING_RAW_DATE1_AND_SESSION_SPINE_VERIFICATION`. This is not a PASS for source acquisition, session-spine membership, PIT identity, labels, or backtest. The original frozen specification remains preserved and superseded only for the single invalid forward slot.

## 3. January warm-up and cutoff date keys
The exact 20 warm-up keys are carried forward without modification:
2025-12-05, 2025-12-08, 2025-12-09, 2025-12-10, 2025-12-11, 2025-12-12, 2025-12-15, 2025-12-16, 2025-12-17, 2025-12-18, 2025-12-19, 2025-12-22, 2025-12-23, 2025-12-24, 2025-12-26, 2025-12-29, 2025-12-30, 2025-12-31, 2026-01-01, 2026-01-02.

The five signal cutoffs remain 2026-01-05 through 2026-01-09. Total requested date slots remain 30 (20+5+5); the A1 candidate set contains 30 distinct date keys, but is not an accepted observed-session manifest until every date is supported by original admissible evidence.

## 4. Raw-data, permission and PIT gate
- January original NSE raw files: 0/30 evidenced in the current January workstream.
- The Part-12 audit found the current NSE Terms of Use restrict systematic/automated collection without authorization and identify gaming/virtual trading/simulation use as restricted; downstream-use permission for this fixed historical backtest remains unresolved.
- Project constraints prohibit external contact and paid data. Therefore this part does not download, probe, scrape, request permission, or process NSE website payloads for simulation.
- Existing retained Library search and Part-17/Part-12 results did not surface admissible January original raw bytes or date-aligned January PIT MII/security master evidence.
- No January raw SHA-256, byte counts, schema, embedded DATE1, duplicate-key QA, source receipts, PIT MII membership, SYMBOL+SERIES+ISIN continuity, corporate-action continuity, or source-vintage timestamp is promoted.
- Any future acquisition/processing must first pass an authoritative permission gate consistent with the user's ₹0/no-external-contact constraints. A user-side download alone does not resolve downstream-use permission.

## 5. Acceptance matrix
| Gate | Status |
|---|---|
| 15-Jan-2026 NSE CM holiday evidence | PASS |
| Original 20 warm-up keys recovered from Part-2 manifest | PASS (date-key reuse only) |
| Five target cutoffs preserved | PASS |
| Amendment A1 replacing 15-Jan slot with 19-Jan candidate | APPROVED_FOR_RESEARCH_SCOPE |
| 19-Jan actual exchange session / embedded DATE1 | UNKNOWN_PENDING_ORIGINAL_RAW |
| January raw originals | 0/30 EVIDENCED |
| SHA-256 / byte / schema / DATE1 / duplicate QA | NOT RUN |
| PIT MII / SYMBOL-SERIES-ISIN | UNKNOWN |
| NSE downstream simulation-use permission | BLOCKED / UNRESOLVED |
| Matured exact-session H+1/H+3/H+5 | NOT VERIFIED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| 2%-20% performance accuracy | UNKNOWN / NOT ACCEPTED |

## 6. Next permitted work
1. Do not attempt NSE raw retrieval or process user-supplied NSE website files for simulation while the Part-12 permission conflict remains unresolved and external contact remains prohibited.
2. Continue permission-independent, read-only recovery of existing retained January artifacts only; do not repeat already-completed searches unless a new exact file identity is surfaced.
3. If an admissible original January raw package and a valid permission basis become available, validate all 30 date keys, source receipts, byte counts, SHA-256, embedded DATE1, schema, duplicate keys, PIT MII/ISIN and source-vintage availability before any label generation.
4. Generate H+1/H+3/H+5 only by exact exchange-wide session spine; missing symbol-session rows remain UNKNOWN/CENSORED. No per-symbol shift compression, partial maturity, forward-fill or date substitution.
5. Do not run the fixed rolling backtest until every mandatory raw, PIT, session-spine, source-vintage, maturity and permission gate is PASS.

## 7. Invariants
₹0; official/free sources only; no external contact, paid APIs, scraping, automated collection, guessed URLs, mirrors, synthetic rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling or proxy substitution. UNKNOWN is neither PASS nor FAIL. No code/tests/workflow dispatch/backtest/production integration. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.

## Official references
- NSE CM circular `NSE/CMTR/72260` (12-Jan-2026): https://archives.nseindia.com/content/circulars/CMTR72260.pdf
- NSE 2026 CM holiday circular `NSE/CMTR/71775` (12-Dec-2025): https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf
- NSE All Reports: https://www.nseindia.in/all-reports
- NSE Terms of Use: https://betanseapi.nseindia.com/static/nse-terms-of-use
