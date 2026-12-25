# PRECISION-WIRES V11.3 — Research Verification 107, Part-87
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — official current-symbol ISIN anchor audit

Decision: PART87_TWO_OFFICIAL_NSE_CURRENT_ISIN_ANCHORS_FOUND__BRAHMVIRAT_BE_SERIES_CAUTION__HISTORICAL_MII_AND_PIT_GATES_STILL_BLOCKED

## 1. Mandatory continuity preflight and PASS reuse
- Re-fetched the Master Continuity Ledger; pre-Part-87 blob SHA-256: `fee89234c540c31976b3f2d333dd2af3685758b6`.
- Re-read Part-86 report and QA. Reused Parts 34–39 and 83–86; did not repeat 3,001-pair crosswalk, 43-row candidate audit, Part-85 circular collection, 200-session panel build, or 20-Nov MII archive QA.
- No code, tests, workflow dispatch, production integration, Engine A–E / CORE-672 rebuild, selector/ranking/threshold changes.

## 2. New official NSE identity evidence
### SHUKRAMED
- Official NSE Additional Surveillance Measure (ASM) report page dated 21-Dec-2026 lists SHUKRAMED — Shukra Medtech Limited — ISIN `INE551C01044`.
- This independently supports the current symbol-to-ISIN anchor already established by Part-85 issuer filings.
- Scope limitation: ASM inclusion is not proof of MII raw-file row membership, EQ series, historical 20-Nov membership, or active/eligible PIT status.

### BRAHMVIRAT
- Official NSE quote page for BRAHMVIRAT / BRAHM VIRAT INDUSTRIES CORPORATION LIMITED reports ISIN `INE467D01017`, Series `BE`, Class of Shares `Equity`, Status `Permitted to trade`, Trading Status `Active`, as of 11-Dec-2026.
- This closes the current-symbol ISIN-anchor gap at the NSE quote-snapshot level.
- Critical caution: the reported series is BE, not EQ. Do not map it into the historical EQ-only panel or use it to infer the 19-Nov/20-Nov MII series. The Part-85 circular says VIRAT was under “Permitted to Trade”; the current quote page also shows that category, so this is not evidence of ordinary NSE-listed EQ active/eligible membership.
- Scope limitation: current quote snapshot does not establish historical ISIN continuity or dated MII row presence on 19-Nov/20-Nov.

## 3. Date-aligned MII source status
- Official NSE circular NSE/MSD/60315 establishes daily MII CM security-file dissemination as `NSE_CM_security_ddmmyyyy.csv.gz` via NSE All Reports.
- The official All Reports interface distinguishes “NSE Listed securities” and “NSE Listed and BSE Exclusive securities”; the same basename is used for two different coverage variants. A guessed direct URL is unsafe.
- The exact raw 19-Nov-2026 MII payload and its original receipt/hash remain NOT_LOCATED in the bounded Library search. The 20-Nov master remains prior PASS evidence only; no rehash/replay in Part-87.
- Therefore the exact dated rows `BRAHMVIRAT + series + INE467D01017` and `SHUKRAMED + series + INE551C01044` in the correct MII variant are NOT_VERIFIED.

## 4. QA and acceptance boundary
- Master Ledger / Part-86 preflight: PASS.
- New official current-symbol ISIN anchors: 2.
- SHUKRAMED current ISIN anchor: SOURCE_CONFIRMED (NSE ASM page, 21-Dec-2026).
- BRAHMVIRAT current ISIN anchor: SOURCE_CONFIRMED (NSE quote page, 11-Dec-2026); series BE.
- Historical per-session ISIN continuity accepted: 0.
- PIT active/eligible membership accepted: 0.
- Full-universe PIT decision ledger: NOT_BUILT / BLOCKED.
- MII DelFlg semantics: UNKNOWN.
- V11.4: BLOCKED / NOT_ADMISSIBLE.
- No source-file bytes, row counts, SHA-256 or retrieval receipt for 19-Nov MII are claimed.

## 5. Next highest-value work
1. Obtain the original 19-Nov and 20-Nov NSE All Reports MII payloads with report-label-specific selection; preserve both NSE-only and NSE+BSE-exclusive variants where relevant.
2. Verify exact `TckrSymb + SctySrs + ISIN` rows for BRAHMVIRAT and SHUKRAMED on effective dates and adjacent dates.
3. Audit the BE-vs-EQ series boundary; never coerce BE into EQ.
4. Only after dated source and authoritative status semantics are secured, construct the full-universe PIT decision ledger and evaluate identity gates.

## 6. Invariants
₹0 spend; official/free sources only; no synthetic rows, guessed mappings, forward-fill, fabricated timestamps, paid APIs, external contact, code/test/workflow/production changes, Engine A–E / CORE-672 rebuild, or selector/ranking changes. UNKNOWN is neither PASS nor FAIL.
