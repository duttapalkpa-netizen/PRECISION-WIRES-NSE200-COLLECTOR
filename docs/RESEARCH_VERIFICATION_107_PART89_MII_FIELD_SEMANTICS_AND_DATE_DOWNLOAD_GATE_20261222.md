# PRECISION-WIRES V11.3 — Research Verification 107, Part-89
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — authoritative MII field-semantics boundary and dated-download gate

Decision: PART89_OFFICIAL_MII_BSE_EXCLUSIVE_RULE_CONFIRMED__SECURITY_TXT_VALUE_NOT_TRANSFERABLE_TO_MII_FIELD17__HISTORICAL_PAYLOAD_NOT_EXPOSED__PIT_LEDGER_BLOCKED

## 1. Mandatory continuity preflight and PASS reuse
- Re-fetched Master Continuity Acceptance Ledger; pre-Part-89 blob SHA-256: 12ae35ac3d2a5ba7bfab89485c99fd1ae4e819d4.
- Re-read Part-88 report and QA, Part-87 current ISIN audit, Part-85 primary symbol evidence, and Part-4 official date-selected download recovery report.
- Reused 20-Nov-2026 single-date MII prior PASS: 48,153 rows × 120 columns; archive ZIP SHA-256 941f5c46fc6d6c9c505a152a747bb025134f789265893cfa86e52ef332f32d59; compressed file SHA-256 110d174b344044b1b7f63a3c7ecc943c68dd786d1487483307d5a2f5224fa97d; decompressed CSV SHA-256 63ec4c552e1332aebe3792b8c438185dc645c226aaf7bf2191a0acdabd4de0ad. Reused, not rehashed.
- Reused prior 08/09-Nov 120-column MII schema/identity evidence and existing symbol transition/crosswalk work. No repeated tests, archive rehash, panel rebuild, workflow dispatch or production changes.

## 2. New official-source field-semantics audit
Primary official source: NSE Capital Market Consolidated Circular NSE/CMTR/73927 dated 28-Apr-2026, Part C, Item 5.9 II, pages 90–93; official PDF URL:
https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/55296/NSE-issued-a-circular-regarding-the-Capital-Market-Consolidated-Circular-April282026.pdf
Cross-reference: NSE circular NSE/MSD/67344 dated 28-Mar-2025, and NSE circular NSE/MSD/60315 dated 19-Jan-2024.

Verified from the 2026 consolidated circular:
- BSE-exclusive securities are provisioned at NSE as an alternative trading venue; normal trading there is conditional on invocation communication from BSE.
- In security master, BSE-exclusive symbols are suffixed with `$` (examples in circular).
- The table explicitly assigns value `2 – BSE listed` to legacy `security.txt` / `nnf_security.dat`, field 6 `PermittedToTrade`.
- A separate row names `NSE_CM_security_ddmmyyyy.csv.gz` (MII security file), field 17 `PrtdToTrad`, but the published 'New value provided' and 'New value description' cells are blank in this circular.
- The circular distinguishes the NSE-only MII distribution from the NSE+BSE distribution and says the appropriate master is to be uploaded daily before trading hours.

## 3. Critical non-transferability correction
- The 2026 consolidated circular does NOT explicitly print value `2` in the MII `PrtdToTrad` row; it prints value `2` only in the legacy `security.txt` / `nnf_security.dat` row. Therefore the legacy value cannot be transferred to MII CSV field 17 without a separate explicit MII-specific mapping source.
- Existing Part-25 evidence correctly preserves separate field names and the MII field position, but its summary phrase implying that the circular explicitly assigns value 2 to MII field 17 is too broad. Part-89 records the stricter source-level boundary; it does not delete or rewrite the prior artifact.
- MII `PrtdToTrad` numeric value mapping: UNKNOWN pending explicit MII-specific documentation or a documented source crosswalk.
- MII `DelFlg` semantics: UNKNOWN. Legacy security.txt Delete Flag N/Y semantics are not transferred.
- `SctyStsNrmlMkt`, `ElgbltyNrmlMkt` and other market-specific fields remain distinct; do not infer active/tradable status from a different field or venue.
- BSE-exclusive `Eligible` state plus conditional alternative-venue invocation is not equivalent to unconditional NSE normal-market tradability.

## 4. Official date-selected download gate
- Official NSE All Reports indexed representation exposes a date input and two distinct MII report labels: (1) NSE Listed securities and (2) NSE Listed and BSE Exclusive securities.
- NSE/MSD/60315 confirms daily MII publication, basename pattern `NSE_CM_security_ddmmyyyy.csv.gz`, and All Reports location. NSE/MSD/67344 confirms the two distinct report populations.
- Part-4 previously documented that the date-selected generated response, exact download href, response headers/body, HTTP status and receipt were not exposed in the web-readable representation. Part-89 rechecked the indexed official page and still did not obtain historical 19/20-Nov response bytes or report-specific download receipts.
- Library exact-name search found no original 19-Nov-2026 raw MII payload or archive. It found the existing 20-Nov Part-34 manifest only. No paired 19/20-Nov, two-variant raw dataset was acquired.
- No URL was guessed, no mirror/vendor SFTP used, and no bytes/hash/row count for the missing 19-Nov payload are claimed.

## 5. Identity and PIT acceptance remain unchanged
- SHUKRAMED current ISIN anchor `INE551C01044` and BRAHMVIRAT current ISIN anchor `INE467D01017` remain source-confirmed, but their exact date-aligned 19/20-Nov MII rows are NOT_VERIFIED.
- BRAHMVIRAT current quote anchor is Series BE; no BE→EQ coercion and no inference of its 19/20-Nov MII series.
- Historical per-session ISIN continuity accepted: 0.
- PIT active/eligible membership accepted: 0.
- Full-universe PIT Decision Ledger: NOT_BUILT / BLOCKED.
- V11.4 exact-session / PF07–PF12 / matured-window gate: BLOCKED / NOT_ADMISSIBLE.

## 6. Part-90 next action
1. Obtain an authorized interactive session on official NSE All Reports; choose 19-Nov-2026 and 20-Nov-2026 separately, and select each exact MII report label independently.
2. Capture the actual browser-generated response URL, response status/headers, original filename, download receipt and raw bytes for all four date×variant combinations. If the interface does not provide a historical file, preserve that exact UI result; do not guess an API or archive URL.
3. Verify gzip, compressed/decompressed SHA-256, byte count, exact header and row count; test exact `TckrSymb + SctySrs + ISIN` for SHUKRAMED and BRAHMVIRAT on effective/adjacent dates.
4. Keep MII `PrtdToTrad` and `DelFlg` values raw until their MII-specific semantics are documented. Build PIT ledger only after dated membership and status semantics pass.

## 7. Invariants
₹0; official/free sources only; no paid APIs, external contact, synthetic rows, guessed mappings, forward-fill, fabricated timestamps, workflow dispatch, test execution, production integration or ranking changes. No Engine A–E or CORE-672 rebuild. Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
