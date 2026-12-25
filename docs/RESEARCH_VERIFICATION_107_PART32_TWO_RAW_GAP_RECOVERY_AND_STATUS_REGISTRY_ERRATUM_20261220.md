# PRECISION-WIRES V11.3 — Research Verification 107, Part-32
**Date:** 20-Dec-2026  
**Priority:** 100/100 — exact raw-gap recovery and status-registry conflict containment  
**Rule:** Fixed Rolling Backtest and Continuous Improvement Rule  
**Decision:** `PART32_BOUNDED_LIBRARY_RECOVERY_SEARCH_NO_RAW_PAYLOADS_SURFACED__BOTH_GAPS_REMAIN_UNKNOWN__STATUS_ERRATUM_REQUIRED__NO_BACKTEST`

## 1. Mandatory continuity preflight
- Re-fetched the current GitHub Master Continuity Ledger (blob SHA `12abeaa381a6c3b081c252c232a06b710d18f701`) and Part-31 report (blob SHA `18bbd27d64ab8bf07c68164c752a5ccd3905022e`).
- Reused Part-30/31 findings, canonical 200-session manifest/QA, and Part-94 raw recovery evidence. No Engine A–E, CORE-672, scanner, selector, ranking, raw archive, or canonical dataset rebuild.
- Targeted Library semantic/title searches for both exact raw filenames and both expected ZIP filenames; a bounded recursive Library listing was also sampled (100 entries, listing reported more pages). No exact original ZIP or raw CSV was surfaced in the returned search results/listing sample. This is a bounded-search finding, not proof of global absence.

## 2. Exact recovery disposition
| Session | Expected raw file | Expected bytes | Expected SHA-256 | Part-32 result |
|---|---|---:|---|---|
| 2026-02-01 | `sec_bhavdata_full_01022026.csv` | 349,303 | `18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247` | `UNKNOWN_RAW_BYTES_NOT_RETRIEVED` |
| 2026-11-08 | `sec_bhavdata_full_08112026.csv` | 387,893 | `0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8` | `UNKNOWN_RAW_BYTES_NOT_RETRIEVED` |

Expected hashes/byte counts are manifest reference values only; no raw bytes were available in this Part-32 to recompute them. No CRC, SHA-256, embedded DATE1, or row-level QA was run for either file. No replacement or substitute file was accepted.

## 3. Status-registry erratum / conflict containment
- The canonical SHA manifest labels both 2026-02-01 and 2026-11-08 `PART31_INDIVIDUAL_QA_PASS`.
- Part-94 raw recovery manifest explicitly lists both same files under `unknown_sessions` with `UNKNOWN_RAW_BYTES_NOT_RETRIEVED`; its acceptance counts are 198/200 byte, SHA-256 and embedded DATE1 matches, with two remaining unknown.
- Part-31 correctly resolved the 2026-02-01 conflict by refusing to treat the historical manifest label as raw-byte proof. Part-32 confirms that this treatment must also be applied to 2026-11-08. Both entries therefore remain UNKNOWN for current raw-byte admission. Preserve historical manifest records unchanged; append a separate authoritative status overlay/erratum rather than silently rewriting historical QA.
- The canonical manifest's two stale PASS labels are classified as status-registry conflicts, not as verified payload integrity. Do not infer that prior row/panel build checks failed; distinguish derived-panel historical checks from direct raw-byte retrieval acceptance.

## 4. Rolling-backtest gates
| Gate | Current status |
|---|---|
| Raw bytes for 2 special sessions | UNKNOWN / NOT RETRIEVED |
| Canonical raw-byte union | 198/200 verified (prior Part-94 result) |
| PIT eligible universe / MII–ISIN continuity | NOT ACCEPTED / UNKNOWN |
| Applicable NSE simulation-use permission | UNRESOLVED / BLOCKED |
| 20-session pre-window warm-up | NOT VERIFIED for candidate Feb W1 |
| Exact matured H+1/H+3/H+5 | NOT VERIFIED |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| Prospective 2%–20% performance | UNKNOWN / NOT ACCEPTED |

No backtest, target-hit percentage, precision, recall, false-positive, missed-mover or cost-aware replay metric is computed.

## 5. Next work, impact order
1. If the user supplies or identifies the exact original archives/raw files in Library, verify archive integrity and exact bytes/SHA-256/DATE1; otherwise keep both UNKNOWN. Do not use NSE endpoints or download.
2. Add an append-only status overlay referencing the exact canonical manifest and Part-94 evidence, so downstream gates cannot consume the stale PASS labels for these two raw payloads.
3. Independently reconcile PIT MII/SYMBOL/SERIES/ISIN identity and session-spine/warm-up evidence from already-held permitted records.
4. Keep simulation/backtest blocked unless applicable written data-use permission is established.
5. Only after all gates pass, execute chronological multi-window rolling evaluation under the fixed rule; never tune on evaluation windows.

## 6. Invariants and no-action log
- ₹0; no paid APIs; no external contact.
- No NSE request/download/scraping/endpoint probe; no raw processing; no tests or backtest.
- No synthetic rows, guessed mappings, fabricated timestamps, date relabelling, forward-fill, proxy labels or substitution.
- Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
- UNKNOWN is neither PASS nor FAIL.

## 7. Conclusion
Part-32 completes the bounded recovery search and confirms that neither original raw payload was surfaced. The two sessions remain UNKNOWN. The key durable improvement is an explicit fail-closed status-registry erratum requirement: downstream rolling-window admission must use direct raw-byte recovery evidence, not stale manifest QA labels. Rolling Backtest remains BLOCKED / NOT RUN.
