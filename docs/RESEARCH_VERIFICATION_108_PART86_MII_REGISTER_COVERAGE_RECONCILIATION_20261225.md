# Research Verification 108 — Part-86 MII Register and Archive Coverage Reconciliation (25-Dec-2026)

**Priority:** 100/100  
**Branch:** `research/part86-mii-register-coverage-reconciliation-20261225`  
**Base:** `main` at `93a39bb8ffdf387bc6aa451ae0f3c257a9be02bb`  
**Decision:** `PART86_200_SESSION_MII_COVERAGE_RECONCILED__55_COVERED_145_BLOCKED__VARIANT_RECEIPTS_INCOMPLETE__NO_DOWNLOAD`

## 1. Mandatory continuity preflight
- Re-read main Master Continuity Ledger; pre-Part-86 blob SHA-1 `f2973b3c99a9b0abfb6b40142979f5128b4f7f88`.
- Reused the Part-85 G0 audit, existing 145-row Missing MII Collection Register, and 2026-12-25 MII archive audit. No duplicate archive extraction, raw download, SHA generation or gzip re-test was attempted.
- G0 remains `BLOCKED_NOT_ESTABLISHED`; this work is limited to offline reconciliation of existing evidence.

## 2. Exact input identities
- `MISSING_MII_COLLECTION_REGISTER_145_20261225.csv`: 121,933 bytes; SHA-256 `b4b302d0d8d5bda48ce0f6f39b5564459f5d329778140ee5c0fe013ea08e92bf`.
- `MII_ARCHIVE_EXISTING_FILE_AUDIT_20261225.json`: 29,908 bytes; SHA-256 `37889c857922aba245aa49a842d3000750e64e3f9fb2f3219de31f8ea9d0722c`.

## 3. Reconciliation result
- Canonical session spine: 200 sessions.
- Existing archive audit: 60 ZIP archives inspected; 52 unique MII session dates / 52 MII archive members. All 52 archive members have recorded ZIP CRC PASS, gzip PASS and SHA-256 values; however every one has variant `UNKNOWN_RECEIPT_NOT_RETAINED`. A matching filename does not prove NSE_LISTED_ONLY_PRIMARY versus NSE_LISTED_PLUS_BSE_EXCLUSIVE.
- Prior direct MII evidence: 3 dates (2026-11-08, 2026-11-09, 2026-11-20). Their recorded SHA-256 values are respectively `dccdba0c94326ab1f35947143e8f2f4a56097ff51a75967b36711adf82cfa691`, `99cd4f092d1f14a749ba3cb7a98c1bedb5d9d4c74b9bd71bc3b3a0c1baf75c28`, and `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d`. Byte counts are absent; gzip PASS is a prior recorded status, not independently reverified here; receipt/vintage evidence is not present in this audit.
- Missing register: exactly 145 unique session dates and 145 unique expected filenames; all 145 have permission BLOCKED, no raw bytes, no SHA-256, gzip NOT_TESTED, variant receipt NOT_VERIFIED and decision NO_DOWNLOAD_NO_RECEIPT_NO_RAW_BYTES.
- Exact set reconciliation: archive dates (52), prior-direct dates (3) and missing dates (145) are pairwise disjoint; union = 200 canonical sessions. Register dates equal the 145 missing dates exactly (no extra or missing register rows). Covered = 55, missing = 145; 55 + 145 = 200.
- 2026-11-19 is in the missing register as `NSE_CM_security_19112026.csv.gz`, blocked by permission; no raw bytes or hash. 2026-11-20 is separately represented in prior-direct evidence and is not a missing-register row; its SHA is recorded above but byte count, retained receipt and independent raw-byte rehash are absent.

## 4. Gate interpretation
- **Coverage arithmetic:** PASS (200 = 52 + 3 + 145; exact set equality).
- **Register integrity:** PASS for 145 unique rows / dates / filenames and consistent blocked-state fields.
- **Archive member byte/hash/gzip evidence:** PASS as previously recorded for 52 members; not re-executed.
- **Variant identity:** UNKNOWN for all 52 archive members because receipts were not retained.
- **Direct MII provenance:** INCOMPLETE for the 3 prior-direct entries because byte counts, original receipts/publication vintage and independent raw-byte verification are absent.
- **Original NSE source provenance / full 200-session raw acceptance:** BLOCKED.
- **G0 permission:** BLOCKED_NOT_ESTABLISHED; no raw source collection or processing permitted under current project gate.
- **PIT membership and historical session-wise ISIN continuity:** BLOCKED.
- **Matured H+1/H+3/H+5 rolling backtest and 2%–20% capture:** NOT_VALIDATED.

## 5. Actions not taken
No NSE download, website/API access, endpoint probe, automated collection, external contact, raw MII processing, backtest, paid data/API, workflow dispatch, production modification, branch merge or spend. No claim that NSE did not publish any missing file; NOT_FOUND_IN_INSPECTED_ARCHIVES is limited to the inspected archive corpus.

## 6. Next dependency
First obtain explicit project-specific written NSE permission (G0), after user-authorized truthful submission of the existing Part-23 clarification. Then, only within the approved scope, obtain original report-label-specific receipts and publication timestamps, independently rehash raw bytes, verify gzip and NSE-listed-only variant, and row-check dated SYMBOL+SERIES+ISIN / membership. Do not promote the current 55 covered sessions to fully accepted source data until variant and provenance gates pass.

## 7. Invariants
₹0; official/free sources only; no synthetic data, guessed mappings, proxy substitution, fabricated timestamps, forward-fill or look-ahead. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.

**Scope of completion:** Offline 200-session MII coverage/register reconciliation complete. Raw-source acceptance, G0, PIT, ISIN, matured rolling backtest and final project acceptance remain blocked.
