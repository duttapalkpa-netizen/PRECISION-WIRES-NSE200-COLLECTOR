# PRECISION-WIRES V11.3 — Research Verification 109 / Part-27
Date: 2026-12-26 | Scope: user-supplied Library retention screenshots for four dated MII variants | ₹0

## Decision
PART27_USER_SCREENSHOT_EVIDENCE_CAPTURED__FOUR_DATED_POPULATION_NAMING_CLAIMS_RECORDED__BSE_EXCLUSIVE_PRIOR_HASH_LINKAGE_REPORTED_NOT_INDEPENDENTLY_REHASHED__NSE_ONLY_HASH_AND_GZIP_UNVERIFIED__OFFICIAL_PER_FILE_RECEIPT_UNKNOWN__PIT_BLOCKED__NO_BACKTEST

## 1. GitHub preflight
- Repository duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; PUBLIC; main branch.
- Latest main commit before Part-27: 890e21f472270102e70115f4bf5f775b574919be.
- Master Ledger read-back blob SHA-1: 89953dd829f3d99e209626655edef7c11d49f4f0; Part-26 entry confirmed.
- Part-26 PASS work not repeated.

## 2. New user-provided evidence
Two screenshots attached by the user in this conversation were inspected. They show prior ChatGPT Library-save confirmations and filenames; they are not NSE-origin receipts or direct Library file-byte evidence.

Screenshot A — NSE-listed-only population naming:
- 2026-11-19: CM - MII - Security File (NSE listed Securities) - 2026-11-19.csv.gz
- 2026-11-20: CM - MII - Security File (NSE listed Securities) - 2026-11-20.csv.gz
- Screenshot states both files were saved to Library. It explicitly warns that SHA-256, gzip integrity and NSE population verification had not yet been separately checked.
- Disposition: user-screenshot evidence of prior save confirmation and naming only; SHA-256 UNKNOWN; gzip integrity UNKNOWN; exact NSE receipt/population binding UNKNOWN.

Screenshot B — NSE-listed plus BSE-exclusive population naming:
- 2026-11-19: CM - MII - Security File (NSE listed and BSE EXCLUSIVE Securities) - 2026-11-19.csv.gz
- 2026-11-20: CM - MII - Security File (NSE listed and BSE EXCLUSIVE Securities) - 2026-11-20.csv.gz
- Screenshot reports gzip integrity PASS, SHA-256 calculation completed, Library upload 2/2 PASS, and displays two hashes.
- 2026-11-19 displayed SHA-256: d2506ad45a6026b854e44c6b934e3d7838082efcbcecd70b9119326c7c895def.
- 2026-11-20 displayed SHA-256: 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d.
- These match the previously retained larger-payload SHA-256 values in Part-91/Part-26. This is a screenshot-reported linkage; Part-27 did not independently read or rehash the underlying files.
- Disposition: BSE-exclusive filename/save/QA claim USER_SCREENSHOT_REPORTED; hash linkage MATCHES_PRIOR_RECORDED_HASH; independent raw-byte rehash NOT_DONE; official NSE per-file receipt UNKNOWN.

## 3. Screenshot evidence integrity
- Screenshot A file SHA-256: a3d91f87cb7b2aa110cfeb5bb28a9635fd6d98843ed7ae441f8f8ea7c43e68d8.
- Screenshot B file SHA-256: 6ce5850e321c6b3f0c5e33404a9a8748c13103179b5e4e45b2a97eaa0823c34c.
- These hashes identify the two screenshot evidence files only; they are not hashes of NSE MII payloads.
- The Library semantic search in Part-27 did not surface the four dated, population-labelled gzip files as separate Library objects. Therefore this report does not claim direct file-byte inspection or current Library object verification.

## 4. Corrected four-file evidence matrix
| Date | Population label evidenced by screenshot | Save evidence | Payload SHA-256 | Gzip | Official NSE receipt |
|---|---|---|---|---|---|
| 2026-11-19 | NSE listed only | USER_SCREENSHOT_REPORTED | UNKNOWN | UNKNOWN | UNKNOWN |
| 2026-11-20 | NSE listed only | USER_SCREENSHOT_REPORTED | UNKNOWN | UNKNOWN | UNKNOWN |
| 2026-11-19 | NSE listed + BSE exclusive | USER_SCREENSHOT_REPORTED | MATCHES_PRIOR_HASH; screenshot-reported | USER_SCREENSHOT_REPORTED_PASS | UNKNOWN |
| 2026-11-20 | NSE listed + BSE exclusive | USER_SCREENSHOT_REPORTED | MATCHES_PRIOR_HASH; screenshot-reported | USER_SCREENSHOT_REPORTED_PASS | UNKNOWN |

Population naming is stronger evidence than a generic basename or file-size inference, but a user screenshot of a prior save operation is not the contemporaneous NSE All Reports receipt/response. Do not upgrade official population provenance to PASS.

## 5. Minimum cohort and research gates
- SHUKRAMED / INE551C01044 MII EQ+ISIN presence: PASS_REUSED 4/4; 19-Nov symbol/date cross-family mapping remains UNKNOWN.
- BRAHMVIRAT / INE467D01017 MII EQ+ISIN presence: PASS_REUSED 4/4; MII-vs-CM series binding remains UNKNOWN.
- Population-labelled retention screenshot evidence does not itself prove active/eligible membership, venue tradability, status-field semantics, or PIT admission.
- Exact official per-file receipt: UNKNOWN. MII PrtdToTrad 0/1 and DelFlg Y/N semantics: UNKNOWN.
- Minimum-cohort PIT: BLOCKED. Full-universe PIT accepted rows: 0. Historical per-session ISIN continuity accepted: 0. G0: BLOCKED_NOT_ESTABLISHED. Backtest: NOT_RUN.

## 6. Controls
No new NSE download, scraping, endpoint probing, external contact, institutional application, raw MII payload processing, MII payload rehash, simulation, backtest, workflow dispatch, production edit, merge or spend. Screenshot hashes alone were computed for evidence-file identification. ₹0.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

## 7. Next admissible action
Where underlying files are available as direct Library objects, independently read each original gzip, compute SHA-256, verify gzip integrity, and reconcile exact file bytes with the four dated names. Separately retain contemporaneous NSE All Reports receipt/response evidence if already available. Until then, preserve screenshot-reported status separately from official provenance and keep PIT BLOCKED. No backtest without separate explicit approval and independent resolution of the data-use gate.
