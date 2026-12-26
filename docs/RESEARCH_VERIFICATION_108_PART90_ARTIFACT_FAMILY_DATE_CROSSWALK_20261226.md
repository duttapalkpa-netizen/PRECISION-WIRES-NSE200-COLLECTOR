# Research Verification 108 — Part-90: Artifact-Family × Trading-Date Crosswalk
Date: 26-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — resolve inventory scope ambiguity without external permission route
Branch: research/part89-nse-permission-response-adjudication-matrix-20261225
Base HEAD: 6376246149de201f411a2d9924e5368695c01a13
Decision: PART90_CROSSWALK_200_DATES_RECONCILED__SECURITY_BHAVCOPY_RAW_INTEGRITY_200_OF_200__MII_55_COVERED_145_MISSING__VARIANT_PROVENANCE_UNKNOWN

## 1. Scope and user constraint
The user is an individual researcher and has explicitly excluded NSE institutional applications/outbound permission requests. No application, email, external contact, login, endpoint probe or new NSE acquisition is pursued. This is not a PASS for any permission gate. The work is restricted to reconciliation of already-retained evidence and permitted public-source records. No new raw download or backtest was performed.

## 2. Mandatory continuity preflight and PASS reuse
- Re-read Part-89 report/QA and Master Continuity Acceptance Ledger (pre-Part-90 ledger blob SHA-1 36c291594c4cbc1fa44bc820125f6915cf9ef02a).
- Reused Part-65 raw-session recovery, Part-86 MII archive audit and 145-row register; did not repeat source downloads, ZIP extraction, raw hashing or gzip tests.
- Part-98 dual MII report-label distinction and later Part-97 field-17 correction remain in force. A same-basename MII file does not prove its report variant; PrtdToTrad=2 is BSE-exclusive with alternative-venue condition; PrtdToTrad=0/1 and MII DelFlg remain UNKNOWN.

## 3. Canonical 200-date Security Bhavcopy family
The canonical manifest contains 200 unique trading dates. Part-65 independently checked the two last missing Library CSV payloads against the retained manifest:
- 2026-02-01 sec_bhavdata_full_01022026.csv: 349,303 bytes; SHA-256 18aef3b3e75af4eb4d9b199b2fb1af692f4ac1798ceebc5f8a0a9c3cc0102247; 3,079 rows; DATE1 exact; no duplicate SYMBOL+SERIES.
- 2026-11-08 sec_bhavdata_full_08112026.csv: 387,893 bytes; SHA-256 0957123246e06fec4fa4d361c515cbda4bb707a66d7548cced610e8a2e2b4bf8; 3,474 rows; DATE1 exact; no duplicate SYMBOL+SERIES.
- Combined with prior 198/200 verification, Security Bhavcopy raw byte/hash/DATE1 integrity is 200/200 with zero observed mismatches.
- Provenance is not uniformly PASS: 188 entries have NSE source URL and retrieval timestamp in the accepted acquisition_manifest; 10 are supported by an embedded retained archive manifest but original NSE receipt/URL/publication timestamp is UNKNOWN; 2 are user-supplied Library bundles with original NSE receipt/URL/publication timestamp UNKNOWN.
- These CSVs contain 15 trading/OHLC/delivery columns and no ISIN column. They cannot prove MII membership or historical ISIN continuity.

## 4. Separate MII Security Master family — exact 200-date reconciliation
Using MII_ARCHIVE_EXISTING_FILE_AUDIT_20261225.json and MISSING_MII_COLLECTION_REGISTER_145_20261225.csv, the date sets were independently reconciled against the same canonical 200-date spine:
- 52 dates: MII gzip members exist inside retained ZIP archives; recorded ZIP CRC, gzip, byte count and SHA-256 checks passed, but original All Reports variant receipts are not retained. Variant remains UNKNOWN; same basename is not a valid discriminator.
- 3 dates: prior-direct MII evidence exists (08-Nov, 09-Nov and 20-Nov) with SHA-256 and prior gzip PASS records, but raw byte counts and original variant receipts are absent. Variant remains unverified for strict acceptance.
- 145 dates: no MII raw bytes, SHA-256, gzip test or receipt; all remain missing/not collected.
- The three sets are pairwise disjoint; 52 + 3 + 145 = 200. Their union equals the canonical 200 dates exactly.
- The 145-row Missing MII Collection Register dates match the audit's 145 missing_dates exactly: no extra or omitted date.

## 5. Resolved Part-89 scope ambiguity
Part-89 compared an older 198/200 broader raw-session statement with the Part-86 MII count and correctly refused to conflate them. Part-65 subsequently recovered the two missing Security Bhavcopy CSVs, bringing that distinct family to 200/200 raw integrity. The date-family crosswalk now shows:
- Security Bhavcopy: 200/200 raw-file integrity.
- MII Security Master: 55/200 dates with some retained evidence (52 archive members + 3 prior-direct records), but none of those 55 is promoted to fully accepted NSE-listed-only MII PIT membership by this crosswalk.
- MII: 145/200 dates have no retained raw bytes.
Therefore the prior counts were different artifact families and different evidence levels, not interchangeable coverage figures. No Security Bhavcopy row is used as a substitute MII record.

## 6. Crosswalk artifact and QA
- CSV: PART90_ARTIFACT_FAMILY_DATE_CROSSWALK_200.csv
- CSV rows: 200 unique canonical dates, one row per date.
- CSV SHA-256: c7b36354e30a687484ef582d3128defb3037456d20fad756ca75e18639146f3b
- QA JSON SHA-256: 6d557c599824fa37d2279d04ae5cb9528798b872b85bae01e47cfc456c6e3c27
- Assertions: unique 200-date spine PASS; MII sets pairwise disjoint PASS; MII set union exact PASS; 145-row register equality PASS; no variant inferred from basename PASS; artifact families kept separate PASS.

## 7. Active research status after removing the application route
- NSE application / institutional permission workflow: EXCLUDED_BY_USER; not a project task and not marked PASS.
- Existing MII evidence variant identity: UNKNOWN where receipt absent.
- MII field semantics: DelFlg and PrtdToTrad 0/1 UNKNOWN; PrtdToTrad=2 PASS_REUSED.
- Accepted full-universe PIT rows: 0; full PIT Decision Ledger: BLOCKED_NOT_BUILT.
- Historical session-wise ISIN continuity: BLOCKED / NOT_ESTABLISHED.
- Matured H+1/H+3/H+5: NOT_VALIDATED.
- Fixed Rolling Backtest: NOT_READY / BLOCKED.
- 2%–20% stock-capture and named Best-3: NOT_VALIDATED; no picks promoted.
- Final Acceptance: BLOCKED. The 200/200 Security Bhavcopy integrity result is a genuine milestone, not overall project completion.

## 8. Next highest-impact public-evidence task
Audit the retained 52 MII archive-member dates against all existing receipt/index metadata to determine whether any variant evidence is already embedded in retained source artifacts. Do not infer variants from filenames, row counts or PrtdToTrad values. Then separately inspect existing user-provided MII files for raw byte counts and SHA-256 only when the original bytes are present. Do not acquire new MII data or pursue NSE applications. If no variant receipt exists, retain UNKNOWN. Continue to keep PIT/ISIN and matured outcome gates fail-closed.

## 9. Invariants
₹0; no new NSE download, no outbound contact/application, no synthetic rows, guessed mappings, fabricated timestamps, forward-fill, date relabelling, look-ahead, backtest, workflow dispatch, merge or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.
