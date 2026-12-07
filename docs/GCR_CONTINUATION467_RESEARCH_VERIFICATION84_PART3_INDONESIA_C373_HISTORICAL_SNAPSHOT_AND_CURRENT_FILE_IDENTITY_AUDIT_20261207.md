# Research Verification 84 — Part 3 / GCR Continuation 467
Date: 2026-12-07 (Asia/Kolkata)
Country: Indonesia (IDN) | Fixed cohort: 63 | FY2025-26 | Research-only | Spend: ₹0
User direction: Peru work paused; Peru was not accessed or modified in this continuation.
Status: CURRENT FOUR-FILE ROW-COUNT IDENTITY VERIFIED; C373 HISTORICAL SNAPSHOT NOT RECOVERED; ORIGINAL PAIR EXCEPTIONS RETAINED; ROOT CAUSE UNKNOWN

## 1. Mandatory continuity preflight
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; branch `main`; pre-task HEAD `f48c12a1566fc13711704800e630158791ceb2ec`.
- Re-read current Master Continuity Ledger (blob SHA `9a6988799bacdc60263e7777a11d0beb958b5f33`), GCR Master Priority Queue (blob SHA `96a3a91fa68fa8d97204ba5e9d1aafb6ba462cac`), Historical Task Registry (blob SHA `b9943036390366b9d2958aed939ceb0d0ae5003c`), fixed-63 inventory (blob SHA `6707c8829972e12aedcd93e2705993f6814b488b`), Master Historical Audit 1–84, Library Mother Archive 1–81, C373 and C451 reports.
- C451 explicitly queued this bounded task: compare the current Indonesia Value-file row-count conflict with the exact historical C373 raw snapshot and quantity workbooks, using hashes/version history if available. It explicitly prohibited repeating C373 pair QA.
- Reused C373's existing exception audit. No Value/Quantity HS-key join, no pair QA, no source data edit, no recalculation of product rankings, no country score and no issuer re-search were performed.
- Peru was excluded from this task and remains paused.

## 2. Historical C373 baseline (reused; not rerun)
C373 report `docs/GCR_CONTINUATION373_RESEARCH_VERIFICATION74_PART4_FIVE_COUNTRY_HS8_VALUE_QUANTITY_EXCEPTION_AUDIT_20261203.md`, GitHub blob SHA `0c0b9adff7994b76b68d7eb7544c24178de169df`, records:
- Indonesia Import: Value 876 rows / Quantity 997 rows; 121 quantity-only HS codes; one blank Quantity unit.
- Indonesia Export: Value 831 rows / Quantity 997 rows; 166 quantity-only HS codes; Value country labels included INDONESIA and INDONES; Quantity label INDONESIA; one blank Quantity unit.
- C373 detailed exception register: `docs/evidence/trade_overlay/2026Q2_C372_FIVE_COUNTRY_HS8_PAIR_EXCEPTIONS_20261203.csv`, blob SHA `71a9471d306cb15274f2612ff74d5a2374ac48bf`.
- C373's report and exception register do not contain raw workbook SHA-256 identifiers for the four Indonesia source workbooks. The register records source filenames and row-level exceptions, not a historical byte hash.
- C373 expressly states that quantity-only means the code is absent from the paired Value workbook; it does not prove zero-value trade or the cause of absence.

## 3. Library current-file inventory
Library folder `/INDONESIA` was listed recursively. Exactly one current file was surfaced for each of the four expected filenames; no separate historical C373 copy was surfaced in that folder. Library metadata reports creation around 2026-12-01 04:37 UTC and modification around 04:37:45–47 UTC for all four. The list did not expose a prior version ID or a current-version history value; materialization returned `version_id=null`. This is a bounded listing result, not proof that no other copy exists anywhere in an external archive.

| Direction | Current file | Data rows (header excluded) | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import Value | `INDONESIA_IMPORT_HS8_VALUE.xlsx` | 2,381 | 379,022 | `d2a193f83635b6635a661b2c0a4febb63f7841690675985e99f063a81c1d9a78` |
| Import Quantity | `INDONESIA_IMPORT_HS8_QUANTITY.xlsx` | 2,381 | 229,424 | `3d9c24ff7e0913784f48b9b60500f145b446b0ba8220a9d43f7d1d09ae939bcd` |
| Export Value | `INDONESIA_EXPORT_HS8_VALUE.xlsx` | 4,434 | 696,617 | `8b6dda8e711dd0df2651dfa5e9951bd0bfb05d08abde78a406a9bc9fdaeb8033` |
| Export Quantity | `INDONESIA_EXPORT_HS8_QUANTITY.xlsx` | 4,434 | 415,617 | `28e86449953491a5fb538cfa65c28431579d917879191baac9eb55740055b1c7` |

- All four current workbooks contain one `Data` sheet. Row counts above are direct workbook row counts excluding the header.
- Current Value/Quantity row-count parity is now observed in the current Library snapshot: Import 2,381/2,381 and Export 4,434/4,434.
- This is row-count evidence only. No key-set, row-content or description matching was run; exact pair status is NOT newly tested and is NOT promoted to PASS.
- C451's current Value-only counts (2,381 Import / 4,434 Export) are confirmed by direct current-file inspection. C451's prior values and product screens are reused, not recalculated.

## 4. Reconciliation decision
- C373 historical snapshot: 876/997 Import and 831/997 Export.
- Current Library snapshot: 2,381/2,381 Import and 4,434/4,434 Export.
- The current quantity row counts now match their corresponding current Value row counts, whereas the C373 snapshot had 121 and 166 quantity-only rows.
- The four current files have distinct recorded SHA-256 hashes above. However, C373 did not record the four historical raw hashes and the exact C373 historical workbook bytes were not found in the bounded Library search/list. Therefore no byte-level or row-level old-to-new comparison can be made.
- The count change is consistent with a different source-file snapshot or extraction version, but the cause is NOT_ESTABLISHED. It could not be attributed to a DGCIS filter change, extraction parameter, source revision, file replacement, path alias or prior audit error from available evidence.
- Do not call this a resolved historical discrepancy. Do not overwrite the C373 record, erase its 121/166 exception counts, or infer that the current files pass pair QA.
- C373 pair status remains FAIL/PARTIAL/NOT_ACCEPTED for the historical C373 snapshot. Current snapshot pair status remains NOT_RETESTED / NOT_CERTIFIED. Strict-HS8, provenance, source receipt and mapping-vintage gates remain separate.

## 5. Acceptance matrix
| Gate | Result |
|---|---|
| Current Library four-file presence | PASS |
| Current raw-byte SHA-256 capture | PASS |
| Current workbook row counts | PASS |
| Current Value/Quantity row-count parity | PASS (counts only) |
| Historical C373 raw bytes / hashes recovered | NOT_FOUND in bounded Library/GitHub evidence |
| Historical-to-current byte/version comparison | UNKNOWN / NOT_POSSIBLE |
| Root cause of 876/997 and 831/997 vs current counts | UNKNOWN |
| New Value/Quantity pair QA | NOT_RUN (deliberately; C373 repeat prohibited) |
| Indonesia certified pair status | NOT_PROMOTED |
| Indonesia country FULL_PASS / GCR rank / stock signal | NOT_AUTHORIZED / NOT_PRODUCED |

## 6. Next actions
1. If an exact C373 archived workbook set, Data Export payload, immutable file hash manifest or official TIA/DGCIS extraction receipt becomes available, compare its raw hashes and metadata with the four current files before any new pair QA.
2. If the historical bytes cannot be recovered, preserve both C373 and current snapshot records as separate vintages. Do not merge or replace them.
3. Only a genuinely new official source receipt/version or explicit user-authorized new audit can justify a new current Value/Quantity key-pair QA. Keep strict HS8, mapping vintage and provenance as independent gates.
4. Indonesia's country/product issuer channels remain those documented in C451 (Tata Power coal, Adani Enterprises coal sourcing, AWL crude palm oil, TVS Motor local manufacturing); no exact issuer-to-HS8 allocation is promoted.
5. After documenting this blocked historical comparison, move to the next highest-priority unfinished fixed-63 task from the live queue; do not repeat Tanzania C448, China C449, Saudi C450, Indonesia C451 or accepted pair QA without new evidence.

## 7. Protected invariants
₹0; free official/public sources only; no paid APIs, external contact, confidential customs data, access-control bypass, fabricated values/timestamps/mappings, synthetic rows or guessed conversions. Fixed 63-country cohort unchanged. UNKNOWN is neither PASS nor FAIL. Preserve all prior PASS artifacts, Run IDs, Commit SHAs and SHA-256 values. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.
