# PRECISION-WIRES V11.3 — Research Verification 108, Part-1
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Annexure 10 / original MII ISO attachment recovery delta audit

Decision: PART1_ANNEXURE10_AND_MSD55276_MSD56654_ORIGINAL_BYTES_NOT_RECOVERED__PART91_RECEIPTS_NOT_FOUND__MII_PIT_GATE_REMAINS_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched current Master Continuity Acceptance Ledger on main; pre-Part-1 blob SHA: b09b8f49dbd06dcea357cf41de5984b1ae85274f.
- Re-read Part-100 report, Part-95 exact attachment retrieval audit, and Part-93 codebook-gap audit.
- Reused Part-97/Part-100 accepted interpretation: MII PrtdToTrad=2 is VERIFIED as BSE-listed/BSE-exclusive with alternative-trading-venue invocation condition; PrtdToTrad=0/1 remain UNKNOWN; MII DelFlg N/Y remain UNKNOWN.
- Reused Part-91 schema/composite-key PASS and Part-98 dual-label boundary. No raw payload parsing, rehashing, identity joins, status distributions, or already completed Part-93/95/100 work was repeated.

## 2. New bounded source-retrieval delta check
- Re-ran exact-identifier discovery for NSE/MSD/55276 (17-Jan-2023), NSE/MSD/56654 (09-May-2023), and the Annexure 10 MII security-file structure.
- Official NSE/MSD/57416 (04-Jul-2023) was independently retrieved. It explicitly references both MSD/55276 and MSD/56654 as the ISO-tag standardisation chain and confirms the compressed CM MII security-file naming pattern and member path /common/ntneat. It does not reproduce the original attachments or field-value codebook.
- Official NSE/MSD/60315 (19-Jan-2024) was independently retrieved. It confirms daily All Reports dissemination of NSE_CM_security_ddmmyyyy.csv.gz under the CM MII Security File display label. It does not identify the per-download population receipt for the four Part-91 files or define DelFlg/PrtdToTrad values.
- Official NSE/MSD/54422 (14-Nov-2022) was retrieved as the earlier standardisation notice. It says ISO tags were to be published separately; it is not the missing ISO-tag attachment.
- Exact official archive URL candidates for MSD55276.pdf and MSD56654.pdf were tested through the research browser but could not be opened. This is a tool-access result only; it is not represented as an HTTP 404 or proof that the files do not exist.
- Bounded Library search across Library and current conversation did not surface either original attachment, the separate Annexure 10 table, or the four original Part-91 per-file download receipts/response metadata.

## 3. Evidence and decision table
| Item | State | Basis |
|---|---|---|
| Current NSE CMTR/73927 Annexure-10 index reference | PASS (reused) | Part-100; retrieved 101-page circular ends at index, not the field table |
| Original Annexure-10 MII field-level specification bytes | NOT_RECOVERED | No separate attachment surfaced |
| Original NSE/MSD/55276 attachment bytes | NOT_RECOVERED | Exact-identifier search and archive URL attempt |
| Original NSE/MSD/56654 attachment bytes | NOT_RECOVERED | Exact-identifier search and archive URL attempt |
| MSD/57416 reference chain to both circulars | PASS | Official NSE circular retrieved |
| Daily All Reports MII publication route | PASS | Official NSE/MSD/60315 retrieved |
| Part-91 four per-file download receipts / population binding | UNKNOWN / NOT_FOUND | No original response metadata or label binding surfaced |
| MII PrtdToTrad=2 | VERIFIED | Part-97/100 accepted evidence; BSE-exclusive with alternative-venue condition |
| MII PrtdToTrad=0/1 | UNKNOWN | No MII-specific value definitions recovered |
| MII DelFlg N/Y | UNKNOWN | No MII-specific value definitions recovered |
| Accepted full-universe PIT rows | 0 | Current continuity ledger |
| Full PIT Decision Ledger | BLOCKED_NOT_BUILT | Missing authoritative population/field evidence |
| V11.4 | BLOCKED_NOT_ADMISSIBLE | PIT acceptance gates not met |

## 4. Official sources inspected
- NSE/MSD/54422: https://nsearchives.nseindia.com/content/circulars/MSD54422.pdf
- NSE/MSD/57416: https://nsearchives.nseindia.com/content/circulars/MSD57416.pdf
- NSE/MSD/56202: https://archives.nseindia.com/content/circulars/MSD56202.pdf
- NSE/MSD/60315: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- NSE/MSD/67344: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
- NSE/CMTR/73927 official-issued copy: https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/55296/NSE-issued-a-circular-regarding-the-Capital-Market-Consolidated-Circular-April282026.pdf

Search-result metadata and third-party circular summaries were treated only as leads, not as authority for MII field semantics.

## 5. Invariants
- Research spend INR 0; free official sources only.
- No paid APIs, external contact, synthetic data, guessed mappings, fabricated timestamps/receipts, or population assignment by filename/size/row count.
- No workflow dispatch, tests, production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engine A-E, or IPO-PLX V2 changes.
- No Part-91 raw payload rerun or duplication of completed Part-93/95/100 audits.
- UNKNOWN is neither PASS nor FAIL.

## 6. Next actionable dependency
The missing items are not recoverable from the public circular chain inspected in this part. To proceed without fabricating evidence, the original NSE member-side Annexure-10 / MII ISO-tag specification and the four Part-91 download receipt/response records must be supplied from the original source location or surfaced through an official public attachment. Once available, verify byte count, SHA-256, document/version/date, and explicit field definitions; independently reconcile the four payload-to-report-label bindings before constructing the Full PIT Decision Ledger. Keep PIT and V11.4 blocked until then.
