# Research Verification 84 — Part 3 / GCR Continuation 468
Date: 2026-12-07 (Asia/Kolkata)
Country: Indonesia (IDN) | Fixed cohort: 63 | FY2025-26 | Research-only | Spend: ₹0
Status: CURRENT FOUR-FILE SNAPSHOT EXACT VALUE–QUANTITY PAIR QA PASS; STRICT HS8 PARTIAL; C373 HISTORICAL EXCEPTIONS RETAINED SEPARATELY
Predecessor: C467 current-file identity audit. Peru remains paused and was not accessed.

## 1. Continuity and justification
- Reused C467's preflight and current raw four-file SHA-256 manifest; did not repeat C373's historical audit.
- C467 established that the current four Library workbooks form a distinct hash-identified snapshot, with row counts Import 2,381/2,381 and Export 4,434/4,434. C373 historical raw hashes/bytes were unavailable; its 121/166 quantity-only exceptions remain a separate historical snapshot.
- A new current-snapshot pair QA was justified because the current Value and Quantity workbooks were all present, their raw hashes were captured and their snapshot identity was separately documented. This is not a rerun or correction of C373.
- Method: exact literal HS Code string comparison, separate Import and Export; no padding, truncation, fuzzy match, parent substitution, description-based recoding or unit conversion. Duplicate, unmatched, shared-code description, blank HS, blank description, country label and Unit Name checks performed.

## 2. Immutable current raw-file manifest
| Direction / layer | File | Data rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import Value | `INDONESIA_IMPORT_HS8_VALUE.xlsx` | 2,381 | 379,022 | `d2a193f83635b6635a661b2c0a4febb63f7841690675985e99f063a81c1d9a78` |
| Import Quantity | `INDONESIA_IMPORT_HS8_QUANTITY.xlsx` | 2,381 | 229,424 | `3d9c24ff7e0913784f48b9b60500f145b446b0ba8220a9d43f7d1d09ae939bcd` |
| Export Value | `INDONESIA_EXPORT_HS8_VALUE.xlsx` | 4,434 | 696,617 | `8b6dda8e711dd0df2651dfa5e9951bd0bfb05d08abde78a406a9bc9fdaeb8033` |
| Export Quantity | `INDONESIA_EXPORT_HS8_QUANTITY.xlsx` | 4,434 | 415,617 | `28e86449953491a5fb538cfa65c28431579d917879191baac9eb55740055b1c7` |

## 3. Exact Value–Quantity QA result
| QA item | Import | Export |
|---|---:|---:|
| Value rows | 2,381 | 4,434 |
| Quantity rows | 2,381 | 4,434 |
| Unique keyed Value HS strings | 2,381 | 4,434 |
| Unique keyed Quantity HS strings | 2,381 | 4,434 |
| Exact shared HS strings | 2,381 | 4,434 |
| Value-only HS codes | 0 | 0 |
| Quantity-only HS codes | 0 | 0 |
| Duplicate keyed HS rows | 0 | 0 |
| Shared-code description mismatches | 0 | 0 |
| Blank Value HS codes | 0 | 0 |
| Blank Quantity HS codes | 0 | 0 |
| Blank Value descriptions | 0 | 0 |
| Blank Quantity descriptions | 0 | 0 |
| Country labels | INDONESIA only | INDONESIA only |
| Blank Quantity Unit Name | 1 | 0 |
| Exact pair decision | PASS | PASS |

- Import exact key-set match: 2,381/2,381.
- Export exact key-set match: 4,434/4,434.
- No row was synthesized, removed, padded, truncated, remapped or overwritten.
- One blank Import Quantity Unit Name remains an explicit unit metadata exception. The raw cell is preserved; no unit is imputed.

## 4. Strict numeric HS8 coverage
| Direction | Strict numeric 8-digit unique codes | Non-8-digit unique source strings | Coverage |
|---|---:|---:|---|
| Import | 2,310 / 2,381 | 71 | PARTIAL |
| Export | 4,339 / 4,434 | 95 | PARTIAL |

- Source strings remain literal. No zero-padding, truncation or parent substitution.
- Pair PASS is not strict-HS8 FULL_PASS, source-provenance PASS, mapping-vintage PASS or issuer-shipment attribution.

## 5. Relationship to C373 historical audit — do not merge snapshots
C373 (2026-12-03) records:
- Import Value/Quantity 876/997; 121 quantity-only codes.
- Export Value/Quantity 831/997; 166 quantity-only codes; Value country-label variant INDONESIA / INDONES.
- C373 report blob SHA `0c0b9adff7994b76b68d7eb7544c24178de169df`; exception register blob SHA `71a9471d306cb15274f2612ff74d5a2374ac48bf`.
- The historical C373 four raw SHA-256 hashes and exact workbook bytes were not available in the bounded Library/GitHub evidence. Therefore the cause of the historical/current row-count change remains UNKNOWN.
- C468 does not delete or overturn C373. C373 historical exception state remains FAIL/PARTIAL for its old snapshot. C468 establishes PASS only for the four current hash-identified files listed in section 2.
- Do not infer the current pair PASS retrospectively for C373, and do not use the C373 quantity-only counts as current-snapshot exceptions.

## 6. Acceptance matrix
| Gate | Result |
|---|---|
| Current raw four-file SHA-256 manifest | PASS |
| Current Import exact Value–Quantity pair | PASS 2,381/2,381 |
| Current Export exact Value–Quantity pair | PASS 4,434/4,434 |
| Duplicate / unmatched / description / country mismatch | PASS: zero in both directions |
| Strict HS8 | PARTIAL |
| Import Quantity blank Unit Name | REVIEW: 1 |
| C373 historical raw snapshot recovery | NOT_FOUND / UNKNOWN |
| Historical-to-current root cause | UNKNOWN |
| FY25-26 TIA/DGCIS filter receipt and authenticated extraction timestamp | UNKNOWN |
| Effective FY25-26 mapping vintage | UNKNOWN |
| Indonesia country FULL_PASS / normalized GCR rank / composite | NOT_AUTHORIZED |
| Synchronized market event panel / stock signal | NOT_PRODUCED |

## 7. Next action
- Preserve C468 current snapshot PASS and C373 historical FAIL/PARTIAL as separate immutable records.
- Do not rerun the current pair QA unless raw bytes or source version changes.
- Continue only with a new, bounded non-Peru evidence task selected after fresh Master Ledger / Priority Queue / Registry / Library preflight. Reopen C373 history only if the exact old bytes, hash manifest or official extraction receipt is recovered.
- Indonesia product/issuer channels from C451 remain country/product evidence only; no exact issuer-to-HS8 allocation is promoted.

## 8. Protected invariants
₹0; free official/public sources only; no paid APIs, external contact, confidential customs data, access-control bypass, synthetic rows, fabricated timestamps, guessed mapping or unit conversion. Fixed 63-country cohort unchanged. UNKNOWN is neither PASS nor FAIL. Preserve all prior PASS artifacts, Run IDs, Commit SHAs and SHA-256 values. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.
