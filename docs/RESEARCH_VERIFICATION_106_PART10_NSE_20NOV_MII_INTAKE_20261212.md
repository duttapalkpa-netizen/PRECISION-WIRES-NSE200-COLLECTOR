# Research Verification 106 Part-10 — NSE 20-Nov-2026 MII Security Intake & Provenance Audit

**Date:** 12-Dec-2026 (Asia/Kolkata)  
**Branch:** `research/pit-dl-adapter-envelope-20261211`  
**Scope:** Bounded offline review of newly supplied Library files, raw archive extraction, one-cutoff identity/schema/eligibility checks, and provenance adjudication. No NSE automated acquisition, workflow dispatch, production change, PR merge, or stock decision.

## 1. Mandatory continuity preflight — PASS

- Re-fetched the Part-9 report and JSON from the research branch and verified the recorded Part-9 follow-up disposition.
- Re-fetched `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md`; ledger blob SHA before Part-10: `75d5efe0aa9bf9b0f49beedebff375c77374127d`.
- Re-opened Library Mother File Continuation 1–53 and Master Research Archive 1–81. The current GitHub ledger remains the progress source of truth.
- Preserved prior Part-2 eight-test PASS, Part-7 exact-branch nine-test PASS (Runs `48935421661`, `48935455222`), PIT Security Master identity/schema checkpoint and same-date Bhavcopy identity checkpoint. None was repeated.
- Part-9 rejected NSE Clearing member-register PDFs remain rejected; this intake is a distinct set of newly supplied files.

## 2. Newly supplied Library materials reviewed

- `Reports-Archives-Multiple-20112026 (1).zip` (13,617,588 bytes; SHA-256 `7346cedf5dab8201f17981c4ddb1ea6638b7cbcb29fe2086fd4f1bace40785f0`).
- `NSE_CM_security_20112026.csv.gz` and duplicate `NSE_CM_security_20112026.csv(1).gz`.
- `NSE_CM_Bhavcopy_2026-11-20.zip` and the same-named Bhavcopy ZIP embedded in the report archive.
- `EQUITY_L.csv`, `SME_EQUITY_L.csv`, `NSE_ETF_Securities_List.csv`, `NSE_Listed_INVITs.csv`, `NSE_Listed_REITs.csv`, `NSE_Mutual_Fund_Close_Ended_Schemes.csv`, `NSE_Illiquid_Equity_Securities_List.csv`, `NSE_Corporate_Name_Change_History.csv`, `NSE_Symbol_Change_History.csv`.
- `NSE_Circular_03-2024_MII_Master_File_Dissemination.pdf` / duplicate `MSD60315.pdf).
- `2026-11-20_NSE_CM_Security_Master_Source_Guide_Screenshot.jpg` (a ChatGPT-screen capture, not an NSE-origin download receipt).

## 3. Correct 20-Nov MII payload found inside the report archive — file integrity/schema PASS

The report ZIP contains `NSE_CM_security_20112026.csv.gz`:
- Original embedded GZIP bytes: **1,564,844**; SHA-256: `110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d`.
- GZIP decompression: PASS; decompressed CSV bytes: **14,287,461**; SHA-256: `63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad`.
- Parsed schema: **48,153 rows × 120 columns**.
- Required identity columns `TckrSymb`, `SctySrs`, `ISIN` are present and nonblank in all 48,153 rows.
- Composite `(TckrSymb, SctySrs)` keys: 48,153 unique; no duplicate composite keys.
- This independently reproduces the previously preserved 48,153 × 120 PIT Security Master checkpoint; prior evidence is preserved, not replaced.

## 4. Critical duplicate-file discrepancy — standalone GZIP copies REJECTED

Both separately uploaded standalone GZIP files have the same SHA-256 `1de55f0d611b0aeaa2edb272c65d7ab764fe4a1bfc6fb785379494bd0b78a40d`, size **1,284,571** bytes and decompress to **38,495 rows × 120 columns**. They do **not** match the archive-embedded 1,564,844-byte GZIP payload or its decompressed content. They are duplicate copies of one another, not duplicates of the archive-embedded 20-Nov MII payload. They are excluded from the accepted source payload.

## 5. Official field semantics and bounded membership diagnostics

- NSE Circular 03/2024 (Download Ref `NSE/MSD/60315`, dated 19-Jan-2024) states that `NSE_CM_security_ddmmyyyy.csv.gz` is the CM MII Security File and that it is disseminated daily on the NSE website under `https://www.nseindia.com/all-reports`.
- NSE Equity CM Pre-open FAQ v2.0, updated 26-Oct-2026, defines `SctyStsNrmlMkt`: 1 Preopen, 2 Open, 3 Suspended, 4 Preopen extended, 5 Stock Open With Market, 6 Price Discovery; and `ElgbltyNrmlMkt`: 0 not eligible / 1 eligible in Normal Market.
- In this cutoff file, `ElgbltyNrmlMkt=1` occurs in 12,752 rows across all series; the corresponding Normal-Market status values are 1 or 6. For series EQ, **3,915** rows satisfy Normal-Market eligibility. These are field-derived diagnostics, not an accepted full membership universe while source retrieval provenance is incomplete.
- `DelFlg` values were counted but not used as a gate because the inspected official NSE FAQ does not define its semantics.
- Same-date final CM Bhavcopy ZIP: **3,742 rows**, all 3,742 exact `(symbol, series, ISIN)` identities found in the embedded MII payload. This is an identity cross-check, not proof of universe completeness.
- `EQUITY_L.csv` / `SME_EQUITY_L.csv` and ETF/InvIT/REIT/MF lists are supporting category files, not a verified 20-Nov cutoff cohort; at least the SME list contains later listings (e.g. 11-Dec-2026). They were not substituted for the dated MII snapshot.
- NSE All Reports page separately lists `CM - MII - Security File (.gz) (NSE Listed securities)` and `List of Active Securities CM And Debt (.csv)`. The latter dated 20-Nov file is not present in this intake. Do not conflate the two report labels.

## 6. Provenance decision — PARTIAL / UNKNOWN, not final membership PASS

Verified:
- Official report family, filename convention and website report path from NSE Circular 03/2024.
- Official normal-market status and eligibility field meanings from NSE FAQ.
- Dated 20-Nov file inside user-supplied NSE report archive; raw embedded bytes, byte count, SHA-256, GZIP integrity, schema and row-level identity checks.
- Exact same-date Bhavcopy identity cross-check.

Still missing:
1. The original direct download URL and final response URL for the exact report ZIP / embedded MII payload.
2. An auditable NSE publication timestamp or original retrieval receipt (the Library created_at timestamp is only the user Library upload time).
3. A dated 20-Nov copy/receipt for the separate `List of Active Securities CM And Debt` report if that separate report is required for the Active-membership leg.

Therefore:
- `mii_payload_integrity_schema_identity = PASS`.
- `normal_market_eligibility_field_semantics = PASS`.
- `source_provenance_and_retrieval_receipt = UNKNOWN`.
- `full_active_eligible_membership_evidence = PARTIAL_NOT_ACCEPTED`.
- No `expected_symbols_by_cutoff`, Full-Universe Decision Ledger, per-symbol decision rows or stock conclusions created.

## 7. Progress Log

**Completed:** continuity preflight; duplicate audit; extraction and hashing of the embedded 20-Nov MII payload; 48,153 × 120 schema/identity validation; official eligibility-field interpretation; 3,742/3,742 same-date Bhavcopy identity reconciliation; standalone-GZIP discrepancy isolated.

**Rejected/skipped:** two 38,495-row standalone GZIP copies; using current category lists as a 20-Nov historical cohort; using Bhavcopy as a full membership universe; treating the ChatGPT screenshot or Library upload timestamp as NSE provenance; repeating accepted Part-2/Part-7 tests; workflow dispatch and production changes.

**Next action:** obtain only the missing exact NSE report download/response receipt and, if the separate Active Securities leg is required, its dated 20-Nov file. Then perform the final bounded provenance gate; do not rebuild the already validated payload.

## 8. Frozen invariants

₹0; free official sources only; no synthetic rows, fabricated timestamps, forward-fill, guessed mappings, look-ahead or unsupported proxy promotion. UNKNOWN is neither PASS nor FAIL. Production Selector, `RANKING_SCORE`, `+1 PRESSURE_FADE`, CORE-672, Engines A–E and IPO-PLX remain unchanged. No PR merge or production integration. GCR 63-country cohort remains PAUSED and preserved.

## Sources
- NSE Circular 03/2024: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- NSE All Reports: https://www.nseindia.com/all-reports
- NSE Equity CM Pre-open FAQ (updated 26-Oct-2026): https://nsearchives.nseindia.com/web/mediaattachment/2026-11/FAQs_on_Pre-open_Session_in_Equity_CM_Segment_Hindi_20261111114830.pdf
