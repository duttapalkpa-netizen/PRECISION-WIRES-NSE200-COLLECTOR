# Research Verification 108 — Part-68: Primary circular recovery and MII/PIT/G0 gates
Date: 2026-12-25 (Asia/Kolkata)
Priority: 100/100
Branch: research/part68-primary-pdf-mii-pit-g0-gates-20261225
Base: Part-67 ledger commit 489010041b6446e50c383b51941424f39a028391

## 1. Mandatory preflight
- Re-read the Part-67 ledger, report, 34-row evidence register and QA at the exact Part-67 ledger commit.
- Reused the Part-35 43-row identity-gap and rename audit, Part-22–26 MII schema/field crosswalk, and Part-67 ETF circular identity references. No panel rebuild, repeated 20-Nov MII anchor join, or duplicate symbol-history audit.
- The main branch's current ledger and the Part-67 research branch are distinct histories. This Part-68 branch is explicitly based on the Part-67 research ledger commit; no merge or main-branch mutation is made.

## 2. Original NSE listing circular retrieval — incremental results
Direct NSE archive circular PDF content was independently discoverable from NSE-hosted archive URLs for the following issuer mappings:
1. ASHIKA -> ASHIKAG, NSE/CML/75304 (Part-67 prior direct retrieval).
2. LYPSAGEMS -> AURUS, NSE/CML/75101 (Part-67 prior direct retrieval).
3. MIRCELECTR -> ONIDA, NSE/CML/74716.
4. SASTASUNDR -> HEALTHX, NSE/CML/73885.
5. EXCEL -> LANDSMILL, NSE/CML/73456.
6. MANBRO -> KDGREEN, NSE/CML/76019.
7. SILLYMONKS -> CRESTO, NSE/CML/76169.
8. VIRAT -> BRAHMVIRAT, NSE/CML/77472.
NSE-hosted primary issuer disclosure for SHUKRAPHAR -> SHUKRAMED (NSE/LIST/418) remains a distinct issuer-disclosure class, not counted as a retrieved NSE listing circular PDF.

Direct archive URLs indexed in this pass:
- https://nsearchives.nseindia.com/content/circulars/CML74716.pdf
- https://nsearchives.nseindia.com/content/circulars/CML73885.pdf
- https://nsearchives.nseindia.com/content/circulars/CML73456.pdf
- https://nsearchives.nseindia.com/corporate/nsalvi_28082026163550_CML76019.pdf
- https://nsearchives.nseindia.com/corporate/smamodia_04092026165224_CML76169.pdf
- https://nsearchives.nseindia.com/content/circulars/CML77472.pdf
- https://nsearchives.nseindia.com/corporate/cdaga_21072026171527_CML75304.pdf
The LYPSAGEMS direct-PDF retrieval remains inherited from Part-67's recorded evidence; the exact URL/receipt/hash is not upgraded here.

Still not retrieved as original NSE-hosted PDF bytes in this Part:
- NOVARTIND -> EVONILE, reported NSE/CML/77171. Issuer name-change disclosure exists, but primary NSE listing circular PDF remains MISSING.
- AMIRCHAND/CML75196, GFSTEELS/CML76829, GUJGASLTD/CML74850, HEG/CML76359, ICICIPRULI/CML76967, SANGINITA/CML76448 remain indexed source-content references only; no original NSE-hosted PDF bytes captured.
- The two ETF circulars CML/74923 (Axis, 9 mappings) and CML/77115 (SBI, 9 mappings) remain circular-content/transcription evidence only in the retained Part-67 register; this pass did not capture original NSE PDF bytes.
- A browser-indexed PDF text result is evidence that an NSE-hosted document URL/content is discoverable, not a binary download receipt. Container retrieval attempt for CML73885 returned download failure. Therefore no new PDF byte-count, SHA-256, or source-receipt PASS is claimed.
- Current strict result: 8 issuer listing-circular documents have NSE-hosted PDF content references (four inherited, four newly found); 8 other issuer candidates still lack original NSE PDF capture, and 18 ETF mappings still lack original circular PDF capture. SHUKRA issuer disclosure remains separately classified. All-34 original-PDF acquisition remains NOT_PASS.

## 3. MII raw-file acquisition and receipts
- NSE/MSD/60315 (19-Jan-2024) is the primary NSE dissemination circular. It specifies the CM file nomenclature `NSE_CM_security_ddmmyyyy.csv.gz`, display label “CM - MII - Security File (.gz)”, and the public `/all-reports` page; effective 05-Feb-2024.
- NSE All Reports page exposes two same-display-name variants: “NSE Listed securities” and “NSE Listed and BSE Exclusive securities”. The correct variant must be chosen according to the research universe and the exact daily date; the two variants must never be conflated.
- The All Reports page is dynamically rendered and its retrieved text does not expose the exact direct download URL for each daily variant. No exact direct URL, response headers, raw payload, receipt, byte count, or SHA-256 was obtained in this Part. No URL pattern was guessed and no endpoint was probed.
- Reused prior raw MII evidence only: 08-Nov-2026 NSE-only, 08-Nov-2026 NSE+BSE-exclusive, 09-Nov-2026 NSE-only, and 20-Nov-2026 PIT anchor. No new date-specific raw MII files were acquired. The 200-session date spine does not itself authorize assuming every session has a downloaded MII snapshot.
- Required daily MII raw coverage remains 0 newly added / incomplete; receipt and SHA-256 acceptance for each required trading date remains NOT_PASS.

## 4. Historical ISIN continuity
- Historical EQ panel has symbol+series+DATE1 but no per-session ISIN. A current-symbol ISIN anchor from 20-Nov MII or 22-Nov EQUITY_L is not a historical identity bridge.
- No per-session MII sequence was obtained for the old-symbol/new-symbol transition windows. Accepted old/new symbol session-level ISIN continuity rows remain 0.
- No ISIN is backfilled, no symbol-only join is accepted, and no historical mapping is promoted.

## 5. MII schema: status and eligibility remain separate
- Retained MII schema evidence identifies `TckrSymb`, `SctySrs`, `ISIN` as identity fields and keeps `PrtdToTrad`, normal-market status `SctyStsNrmlMkt`, and normal-market eligibility `ElgbltyNrmlMkt` as separate columns.
- `PrtdToTrad=2` is not a normal NSE-tradable PASS; the alternative-venue/BSE-exclusive condition must be retained.
- Market status and market eligibility cannot be collapsed into one Boolean. Values must be validated independently against the exact applicable official MII schema/version.
- MII-specific `DelFlg` semantics remain UNKNOWN; the legacy `security.txt` Delete Flag definition is not transferred to MII CSV without an explicit MII-specific official crosswalk.
- This pass did not obtain a complete official, versioned MII schema document that authoritatively validates every status enum and eligibility value. Full schema validation remains BLOCKED/UNKNOWN, not PASS.

## 6. G0 and fixed rolling backtest
- No independent G0 approval/permission artifact was found. G0 remains BLOCKED_NOT_ESTABLISHED.
- Since daily raw MII receipts/hashes, session-wise ISIN continuity, date-specific Active/Eligible PIT membership, complete MII schema semantics, and G0 are not PASS, Fixed Rolling Backtest is BLOCKED_NOT_RUN.
- No workflow dispatch, backtest, simulation, raw MII endpoint probing, permission bypass, NSE contact, paid API, production modification, branch merge, or spend. ₹0.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR remain unchanged. UNKNOWN is neither PASS nor FAIL.

## 7. Decision and next admissible work
Decision: `PART68_INCREMENTAL_NSE_PRIMARY_PDF_REFERENCES_FOUND__BINARY_RECEIPTS_AND_MII_DAILY_RAW_FILES_NOT_ACQUIRED__ISIN_CONTINUITY_0__PIT_SCHEMA_AND_G0_BLOCKED__BACKTEST_NOT_RUN`.

Next work must use the NSE All Reports user-facing download control to retrieve the exact daily CM MII variant for each required trading date, preserving the download receipt and raw bytes; then hash and parse those files, independently validate schema/version, and build the date+symbol+series+ISIN continuity ledger. If the All Reports UI does not expose the required downloads to the authorized user, G0 remains blocked and no workaround/endpoint probing is permitted.
