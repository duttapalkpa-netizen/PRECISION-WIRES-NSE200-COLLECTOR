# PRECISION-WIRES V11.3 — Research Verification 107, Part-90
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — NSE official historical MII payload acquisition feasibility check

Decision: PART90_OFFICIAL_ALL_REPORTS_TWO_VARIANT_PUBLICATION_CONFIRMED__CURRENT_INDEXED_SNAPSHOT_ONLY__HISTORICAL_19NOV_DOWNLOAD_RESPONSE_NOT_AVAILABLE_IN_PUBLIC_CAPTURE__RAW_IDENTITY_QA_BLOCKED

## 1. Continuity preflight and PASS reuse
- Re-read Master Continuity Acceptance Ledger (Part-89 appended) and Part-89 report/QA. Reused prior 20-Nov-2026 48,153×120 MII PASS and all previously accepted hashes; no rehash or duplicate row QA.
- Part-89's field semantics boundary remains binding: legacy security.txt field 6 value 2 is not transferable to MII CSV field 17 `PrtdToTrad`; MII `PrtdToTrad` value semantics and `DelFlg` remain UNKNOWN absent an explicit MII-specific mapping.

## 2. Official NSE publication contract independently reconfirmed
- Official NSE All Reports indexed page (`https://www.nseindia.in/all-reports`) exposes two separate CM MII report labels: `(NSE Listed securities)` and `(NSE Listed and BSE Exclusive securities)`.
- The indexed current-page snapshot returned 17-Dec-2026/18-Dec-2026 latest market files, including separate MII sizes (~1.24 MB and ~1.51 MB) but the same displayed basename pattern `NSE_CM_security_ddmmyyyy.csv.gz`. This confirms two distinct report populations and that filename alone cannot disambiguate them.
- Official NSE circular NSE/MSD/67344 dated 28-Mar-2025, page 3, explicitly lists both display names and the same MII filename nomenclature; it says the appropriate security master should be uploaded daily before trading hours.
- Official NSE circular NSE/CMTR/73927 dated 28-Apr-2026, page 92, confirms the alternative trading venue condition and explicitly prints value 2 only for legacy `security.txt`/`nnf_security.dat` field 6, while the MII field 17 row has blank value/description cells. This confirms Part-89's conservative mapping boundary.

## 3. Historical date acquisition attempt — result
- Rechecked official NSE indexed All Reports page and exact-name Library search for `Reports-Archives-Multiple-19112026.zip`, `Reports-Archives-Multiple-20112026.zip`, `NSE_CM_security_19112026.csv.gz`, and `NSE_CM_security_20112026.csv.gz`.
- No original 19-Nov-2026 raw MII payload or matching archive was located in the bounded Library search. The prior 20-Nov single-date archive/master remains the only reusable accepted anchor.
- Public indexed All Reports representation exposes current report listing and a date input but does not expose the date-selected historical response URL, response status/headers, original payload bytes, or a download receipt for 19/20-Nov.
- The connected GitHub capability is repository-file/workflow access, not an authenticated interactive browser session for NSE All Reports. No authorized interactive session/browser response is available in this run. Therefore the four date×variant payloads could not be downloaded or honestly marked attempted/received.
- No guessed API endpoint, filename URL, archive URL, mirror, proxy, synthetic file, fabricated receipt, or hash was used or claimed.

## 4. Gate status
| Gate | Result |
|---|---|
| Official two-variant MII publication contract | PASS |
| Distinct same-basename populations | PASS |
| Exact 19-Nov historical raw payload | NOT LOCATED |
| Exact 20-Nov two-variant receipt | NOT AVAILABLE IN THIS RUN; prior one-variant anchor reused only |
| Four date×variant raw payloads | 0/4 newly acquired |
| Compressed/decompressed SHA-256 for new files | NOT RUN |
| Dated symbol+series+ISIN identity rows | NOT VERIFIED |
| PIT active/eligible membership | 0 accepted |
| Full-universe PIT Decision Ledger | BLOCKED |
| V11.4 historical validation | BLOCKED / NOT ADMISSIBLE |

## 5. Exact dependency to unblock
An authorized user-side interactive NSE All Reports session or original official NSE downloads are required. For 19-Nov and 20-Nov-2026, select each of the two report labels independently and provide the four original `.csv.gz` files or the actual browser download responses/receipts. Once bytes are present, verify gzip integrity, compressed/decompressed SHA-256, header/120-column schema, row count, and exact `TckrSymb + SctySrs + ISIN` for SHUKRAMED and BRAHMVIRAT. Preserve raw status values; do not infer MII field semantics. Do not construct PIT membership until date-aligned evidence is complete.

## 6. Acceptance and invariants
Historical per-session ISIN accepted: 0. PIT active/eligible membership accepted: 0. Full PIT ledger: NOT_BUILT/BLOCKED. V11.4: BLOCKED/NOT_ADMISSIBLE. ₹0 spend; official/free sources only; no paid API, external contact, synthetic rows, guessed URL/mapping, forward-fill, fabricated timestamp, workflow dispatch, tests, production integration, ranking changes, Engine A–E rebuild or CORE-672 rebuild. Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.

## Sources
- Official NSE All Reports: https://www.nseindia.in/all-reports
- NSE circular NSE/MSD/67344: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
- NSE circular NSE/CMTR/73927: https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/55296/NSE-issued-a-circular-regarding-the-Capital-Market-Consolidated-Circular-April282026.pdf
