# PRECISION-WIRES V11.3 — Research Verification 109 / Part-47
Date: 2026-12-27 (Asia/Kolkata)
Priority: 100/100 — existing 3,027-row candidate evidence vs retained stock-level inventory
Mode: HIGH-IMPACT EVIDENCE-FIRST | ₹0 | read-only evidence inventory

## 1. Mandatory continuity preflight and no-repeat
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch: main; main HEAD observed before this part: 6c4c0f3cdf5e23590cd3d47f1c48677a578c26ed.
- Current Master Continuity Ledger fetched from main; pre-Part-47 blob SHA-1: aff4755a6e378298bf80e9ad53aedcc462a4cb70. Its Part-46 tail was read.
- Part-46 report blob SHA-1: 225cd3b51904b6194fbc6d01231a730b7657e390; Part-46 QA blob SHA-1: 721ae0022cb4992447963efb5c0bef898777e68a; both re-fetched/read back.
- Reused Part-46's official NSE data-basket classification and header-only config/universe.csv finding. Reused Run #498 / artifact #17017842403 / 3,027 candidate-row fact from the existing Part-42 record. No Run #498 replay, 200-session rebuild, MII reprocessing, new NSE/BSE collection, or permission retry was performed.

## 2. Run #498 candidate artifact — scope and limits
- Existing Part-42 record identifies Run #498 (ID 49834373981), artifact #17017842403, ZIP SHA-256 6da4f120ff24a0a8742830d32625a7ec73f98b4aca3f38a9db9790b5c8b2af99, with 3,027 candidate rows and latest full EOD date 2026-12-16.
- The same retained record says per-file original NSE source receipts are absent, live feed is blocked (HTTP 403; zero rows), and the artifact's security-master identity anchor does not establish date-specific active/eligible PIT membership.
- Therefore “3,027 rows” is an existing candidate dataset count, not proof that a canonical, independently source-reconciled 3,027-stock master file is available.

## 3. Library-first stock-level evidence inventory
- Located and materialized the existing Library file: part98_18dec_identity_source_reconciliation.csv.
- Exact file size: 278,142 bytes. SHA-256: e43ca88790d788f4b8bfae883d705fbac83d706f53c85ac0ca48c823b948b3c3.
- Parsed rows: 2,803; columns: 14; all rows are dated 18-Dec-2026 and series EQ; unique SYMBOL count: 2,803; duplicate (SYMBOL,SERIES) keys: 0; blank SYMBOL/SERIES: 0.
- This is a dated reconciliation output, not the canonical 3,027-row universe master. Its 2,803 rows must not be subtracted from 3,027 to claim 224 missing universe members: no row-level denominator/join to the Run #498 candidate set was available in this inventory.
- The inspected Library record did not expose an original official NSE source receipt, raw input manifest, retrieval timestamp, or reproducible derivation record for this CSV. Treat its bytes as an existing retained derived artifact; source provenance remains UNKNOWN, not official-source PASS.

## 4. Row-level identity reconciliation results
| Status | Rows | Treatment |
|---|---:|---|
| BOTH_SOURCES_ISIN_MATCH | 2,409 | Two source ISIN fields agree within this file; not by itself PIT admission |
| PART34_ONLY | 355 | RUN614_ISIN absent; unresolved |
| RUN614_ONLY_NOT_IN_20NOV_PIT_CROSSWALK | 26 | PART34_ISIN absent; not in named 20-Nov crosswalk; unresolved |
| NEITHER_SOURCE_HAS_ISIN | 10 | unresolved |
| BOTH_SOURCES_ISIN_CONFLICT | 3 | unresolved conflict |
| **Total** | **2,803** | |

- The three explicit ISIN conflicts are INTERARCH, SPAL and VGL. No conflict was auto-corrected.
- PART34_ISIN is blank in 36 rows; RUN614_ISIN is blank in 365 rows. No ISIN was backfilled.
- Security-master fields are present for 2,767 rows and blank together for 36 rows. Observed PrtdToTrad values: 0 = 2,556; 1 = 211; blank = 36. These raw field values are reported as observed only; no unsupported field semantics or tradability inference is made.
- SctyTpFlg values: 0 = 2,412; 4 = 355; blank = 36. The 355 PART34_ONLY rows correspond to SctyTpFlg=4 in this file; this is not treated as a validated mapping or eligibility decision.
- No date-specific active/eligible PIT membership is admitted from this single-date reconciliation output.

## 5. Acceptance and controls
- NEW PASS: Library file was located, materialized, byte-counted, SHA-256 hashed, parsed, and structurally inventoried for this bounded offline review.
- PARTIAL / NOT_ACCEPTED: 2,409 within-file dual-source ISIN matches are identity concordance only; they do not prove official provenance, historical per-session continuity, or date-specific membership eligibility.
- UNKNOWN: canonical 3,027-stock master file; source receipts and raw-input provenance for the Part-98 reconciliation CSV; all 394 non-match/conflict rows; meaning/admissibility of source fields outside already documented definitions.
- BLOCKED: PIT G0 and backtest admission remain blocked under the existing data-use gate. No data-use permission is inferred from the free daily-report discovery basket.
- No raw NSE/BSE collection, scraping, endpoint probing, raw MII reprocessing, workflow dispatch, backtest, simulation, institutional contact/application, paid route, production edit, or spend.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2, and separate GCR remain unchanged. UNKNOWN is never PASS.

## 6. Next bounded action
Search retained Library/GitHub artifacts for the exact Run #498 candidate row export and its source/identity inputs, then build an explicit symbol-level left-join inventory against this 18-Dec reconciliation file. Preserve MATCH / NO_MATCH / CONFLICT / SOURCE_UNKNOWN states; do not infer missing symbols from count differences. Do not run a backtest unless the existing permission/admissibility gate is independently satisfied.

Decision:
PART47_LIBRARY_STOCK_LEVEL_RECONCILIATION_INVENTORIED_2803_ROWS__2409_WITHIN_FILE_ISIN_MATCHES__394_UNRESOLVED__3027_CANONICAL_MASTER_NOT_FOUND_IN_TRACKED_TREE__SOURCE_PROVENANCE_UNKNOWN__PIT_G0_BLOCKED__NO_BACKTEST
