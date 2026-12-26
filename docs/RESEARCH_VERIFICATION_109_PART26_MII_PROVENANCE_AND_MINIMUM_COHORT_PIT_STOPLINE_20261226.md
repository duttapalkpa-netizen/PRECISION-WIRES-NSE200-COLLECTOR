# PRECISION-WIRES V11.3 — Research Verification 109 / Part-26
Date: 2026-12-26 (Asia/Kolkata) | Priority: 100/100 | ₹0

## Decision
PART26_LEDGER_PREFLIGHT_PASS__PART91_RAW_PAYLOAD_EXISTENCE_RECONFIRMED__OFFICIAL_MII_DUAL_POPULATION_AND_COMPRESSED_DISSEMINATION_CHAIN_CONFIRMED__PER_FILE_RECEIPTS_AND_MII_FIELD_CODEBOOK_UNRESOLVED__MINIMUM_COHORT_PIT_BLOCKED__NO_BACKTEST

## 1. GitHub preflight
- Repository duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR is PUBLIC; default branch main.
- Latest main commits before Part-26: ledger 7086ab3f0d69726eeb0ed07c5276788ced784597; Part-25 QA b4e2be83ab99af8a5b557b470be316d2abc9b076; Part-25 report a625ec002d597fae8d5ae72b1d11f45472f17db2.
- Master Ledger read-back blob SHA-1: 84dc08c3292998dcd46c74e68afea24a35254b2b; Part-25 entry present.
- Part-91, Part-98, Part-109/16, Part-109/22 and Part-109/23 evidence reused. PASS work not repeated.

## 2. Retained MII payloads — prior SHA-256 evidence reused, not recomputed
| Date | Empirical variant | Bytes | Rows | SHA-256 |
|---|---|---:|---:|---|
| 2026-11-19 | smaller | 1,284,829 | 38,487 | 75fecd1c851bbfc6a742b0df8578ca80d5055588614338d064629a16ab5d5136 |
| 2026-11-19 | larger | 1,563,770 | 48,144 | d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def |
| 2026-11-20 | smaller | 1,284,571 | 38,495 | 1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d |
| 2026-11-20 | larger | 1,564,844 | 48,153 | 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d |

Part-91 previously passed gzip, 120-column schema, composite-key integrity and nonblank ISIN/duplicate-key QA for all four. Part-26 did not download, extract, reparse or rehash these files.

## 3. Register and crosswalk correction
- Library MISSING_MII_COLLECTION_REGISTER_145_20261225.csv row 144 labels 19-Nov MII NOT_DOWNLOADED / NO_DOWNLOAD_NO_RECEIPT_NO_RAW_BYTES. For physical-byte existence this is superseded by Part-91 and Part-109/16: two 19-Nov payloads exist in retained Library evidence with prior integrity PASS. Do not continue saying the 19-Nov raw bytes are absent.
- Corrected 19-Nov state: payloads FOUND; prior byte-integrity PASS; exact official report-population binding UNKNOWN; population-specific PIT BLOCKED.
- PART90_ARTIFACT_FAMILY_DATE_CROSSWALK_200.csv row 198 also says 19-Nov MII missing/not collected; that MII cell is superseded by Part-91/16. The CM Bhavcopy hash in that row is a different artifact family and cannot substitute for MII.
- Crosswalk row 199: 20-Nov MII has prior direct hash evidence (larger payload SHA-256 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d) but receipt/variant is unverified. Preserve that boundary.

## 4. Official NSE source review
- NSE/MSD/60315 (19-Jan-2024) confirms daily website dissemination of the CM MII security master at All Reports using NSE_CM_security_ddmmyyyy.csv.gz, effective 05-Feb-2024. This establishes the dissemination route and generic filename, not the population identity of a retained file. Source: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- NSE/MSD/67344 page 3 confirms two separate website labels: NSE Listed securities; and NSE Listed and BSE Exclusive securities. Both use the same date-based MII basename. Per-file receipt/label remains essential. Source: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
- NSE/MSD/57416 (04-Jul-2023) confirms compressed MII filename format and references earlier ISO-tag circulars NSE/MSD/55276 and NSE/MSD/56654; it does not supply the complete field-by-field MII CSV codebook or define generic PrtdToTrad 0/1 and DelFlg values. Source: https://nsearchives.nseindia.com/content/circulars/MSD57416.pdf
- Bounded official-source search did not recover original NSE/MSD/55276 or NSE/MSD/56654 attachments or an applicable MII CSV field-value catalogue. Legacy security.txt DeleteFlag definitions must not be transferred to MII DelFlg.

## 5. Minimum cohort
| Anchor | MII identity presence | Cross-family reconciliation | Population receipt | PIT |
|---|---|---|---|---|
| SHUKRAMED / INE551C01044 | EQ+ISIN PASS_REUSED 4/4 | 19-Nov MII SHUKRAMED vs dated CM SHUKRAPHAR before 20-Nov effective change: UNKNOWN | UNKNOWN | BLOCKED |
| BRAHMVIRAT / INE467D01017 | EQ+ISIN PASS_REUSED 4/4; BE distinct | CM records BE; MII contains EQ and BE rows; exact MII series binding UNKNOWN | UNKNOWN | BLOCKED |

Payload presence is not proof of active/eligible membership, tradability, venue invocation or PIT admission.

## 6. Acceptance states
PASS / PASS_REUSED: repository and ledger preflight; four payload prior gzip/schema/composite-key QA; both anchors' EQ+ISIN presence in four payloads; official daily MII dissemination route; official dual-population labels and same-basename ambiguity; 19-Nov physical payload existence correction.

UNKNOWN: exact population receipt for each of four files; SHUKRAMED 19-Nov MII-vs-CM symbol/date crosswalk; BRAHMVIRAT MII-vs-CM series binding; generic MII PrtdToTrad 0/1; MII DelFlg Y/N; complete MII effective-date/status codebook; exact ISO-tag catalogue in original MSD/55276 and MSD/56654 attachments.

BLOCKED: minimum-cohort date × population PIT; full-universe PIT accepted rows 0; historical per-session ISIN continuity accepted 0; G0/project-specific permission BLOCKED_NOT_ESTABLISHED under Part-21/23; Fixed Rolling Backtest and simulation NOT_RUN/BLOCKED.

## 7. Controls and next action
No NSE download, scraping, automated collection, endpoint probing, external contact, institutional application, member-extranet access, raw-file processing, SHA-256 recomputation, simulation, backtest, workflow dispatch, production edit, merge or spend. ₹0. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

Next admissible action: use only already-retained contemporaneous report-card/download receipts or directly applicable official MII codebook material if found. Do not reconstruct receipts. No backtest without separate explicit approval and independent resolution of the data-use gate.
