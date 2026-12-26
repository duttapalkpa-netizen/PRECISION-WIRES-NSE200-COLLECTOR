# PRECISION-WIRES V11.3 — Research Verification 109 / Part-28
Date: 2026-12-26 | Priority: 100/100 | ₹0

## Decision
PART28_FOUR_RETAINED_MII_BYTES_DIRECTLY_REHASHED__GZIP_SCHEMA_COMPOSITE_KEY_ISIN_QA_PASS_4_OF_4__BSE_EXCLUSIVE_SCREENSHOT_HASHES_MATCH_VARIANT02_BYTES__NSE_ONLY_VARIANT01_POPULATION_BINDING_NOT_OFFICIALLY_RECEIPTED__MINIMUM_COHORT_IDENTITY_PRESENCE_PASS__PIT_BLOCKED__NO_BACKTEST

## 1. GitHub preflight
- Repository duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; PUBLIC; branch main.
- Latest commit before Part-28: 3a5fb06b3029bfd642077c135a891d956388ea4c.
- Master Ledger preflight blob SHA-1: 1fd1e2490247a3689f501572df2e2a48d2dcab98; Part-27 present.
- Part-27 screenshot PASS evidence reused; no repeated screenshot hashing.

## 2. Direct Library object evidence
Located four retained raw gzip objects in /PRECISION-WIRES/Raw NSE/Security Master and materialized their original bytes. Direct SHA-256 was computed from each materialized file; gzip decompression and CSV parsing were run. These are actual byte-level tests, unlike screenshot-only assertions.

| Date | Retained object | Bytes | SHA-256 | GZIP | Decompressed bytes | Rows × columns |
|---|---|---:|---|---|---:|---:|
| 2026-11-19 | Variant-01 | 1,284,829 | 75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136 | PASS | 11,546,979 | 38,487 × 120 |
| 2026-11-19 | Variant-02 | 1,563,770 | d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def | PASS | 14,284,799 | 48,144 × 120 |
| 2026-11-20 | Variant-01 | 1,284,571 | 1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d | PASS | 11,549,320 | 38,495 × 120 |
| 2026-11-20 | Variant-02 | 1,564,844 | 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d | PASS | 14,287,461 | 48,153 × 120 |

## 3. Structural and identity QA
- All four files: 120-column CSV schema; gzip fully decompressed; zero duplicate (FinInstrmId,TckrSymb,SctySrs,ISIN) composite keys; zero blank ISIN values.
- Unique ISIN counts: 19-Nov Variant-01 16,949; Variant-02 19,283; 20-Nov Variant-01 16,956; Variant-02 19,290.
- SHUKRAMED / INE551C01044: all four files contain an EQ row; each file also contains BE, BL, IQ and RL rows for the same ISIN. EQ row PrtdToTrad=0 and DelFlg=N in all four.
- BRAHMVIRAT / INE467D01017: all four files contain an EQ row; each file also contains BE, BL, IQ and RL rows for the same ISIN. EQ row PrtdToTrad=1 and DelFlg=N in all four.
- These values are observed raw field values, not semantic interpretations. Do not infer tradability or active PIT membership from them.

## 4. Population label reconciliation
- Screenshot B (NSE listed and BSE EXCLUSIVE) displayed 19-Nov hash d2506ad... and 20-Nov hash 110d174...; both now independently match the direct raw bytes of Variant-02. Therefore Variant-02 has a strong user-screenshot filename+hash linkage to the BSE-exclusive display name for both dates.
- Screenshot A (NSE listed only) showed the 19-Nov and 20-Nov date-labelled save filenames but did not show payload SHA-256 values. Variant-01 direct bytes are present for both dates, but there is no contemporaneous NSE receipt or screenshot hash to bind each byte object conclusively to the NSE-only label.
- Official per-file NSE All Reports receipt/response remains UNKNOWN for all four. The screenshot is a prior ChatGPT Library-save confirmation, not NSE-origin receipt evidence. Thus screenshot linkage is recorded separately from official provenance.

## 5. Minimum cohort disposition
| Anchor | Raw MII EQ+ISIN presence | Observed series | Observed EQ fields | PIT
|---|---|---|---|
| SHUKRAMED / INE551C01044 | PASS 4/4 | BE, BL, EQ, IQ, RL in all files | PrtdToTrad=0; DelFlg=N | BLOCKED |
| BRAHMVIRAT / INE467D01017 | PASS 4/4 | BE, BL, EQ, IQ, RL in all files | PrtdToTrad=1; DelFlg=N | BLOCKED |

Still unresolved: SHUKRAMED MII-vs-CM symbol/date mapping; BRAHMVIRAT MII-vs-CM series binding; semantics of MII PrtdToTrad 0/1 and DelFlg N; per-file official population receipt; effective-date/eligibility meaning. Full-universe PIT accepted rows 0; historical per-session ISIN continuity accepted 0; G0 BLOCKED_NOT_ESTABLISHED.

## 6. Controls
No new NSE download, scraping, endpoint probing, external contact, institutional application, backtest, simulation, workflow dispatch, production edit, merge or spend. Four existing Library objects were materialized and their bytes tested; no source files were altered. ₹0.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. Backtest NOT_RUN without approval. UNKNOWN is neither PASS nor FAIL.

## 7. Next admissible action
Retain the four byte-level PASS results. Seek only already-retained contemporaneous NSE report-card/download response evidence for per-file population binding and directly applicable official MII field semantics. Do not infer NSE-only label for Variant-01 solely by elimination. PIT remains BLOCKED pending the remaining independent gates.
