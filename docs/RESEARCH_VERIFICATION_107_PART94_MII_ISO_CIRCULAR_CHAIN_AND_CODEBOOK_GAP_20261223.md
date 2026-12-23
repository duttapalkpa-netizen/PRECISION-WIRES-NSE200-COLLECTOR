# PRECISION-WIRES V11.3 — Research Verification 107, Part-94
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — MII ISO circular-chain and authoritative field-codebook gap

Decision: PART94_MII_ISO_CIRCULAR_CHAIN_CONFIRMED__PUBLIC_OFFICIAL_FIELD_VALUE_CODEBOOK_NOT_LOCATED__MII_STATUS_FIELDS_UNKNOWN__PIT_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched current Master Continuity Acceptance Ledger; pre-Part-94 blob SHA: 85eee42132d37893c0228756314ce61e659ff80f.
- Re-read Part-93 report and QA. Reused all prior PASS evidence. No duplicate payload parsing, hashing, row counts, identity joins, raw distributions, or Engine A–E/CORE-672 work.
- Selected only the unresolved next task: follow the official NSE MII ISO-tag circular chain and determine whether it exposes an MII security-master value codebook for `PrtdToTrad` and `DelFlg`.

## 2. Official circular-chain findings
1. NSE/MSD/54422 (14-Nov-2022) says ISO tags for the new standardised MII files would be published separately by a separate circular. This establishes an expected later schema publication but does not itself define the requested status values.
2. NSE/MSD/57416 (04-Jul-2023) explicitly cites NSE/MSD/55276 (17-Jan-2023) and NSE/MSD/56654 (09-May-2023) as circulars concerning standardisation of MII-Member Interface files with ISO Tags. It confirms the CM MII Security File as `NSE_CM_security_ddmmyyyy.csv.gz`, and the member extranet path `/common/ntneat`. It does not reproduce the field-level value codebook.
3. NSE/MSD/60315 (19-Jan-2024) confirms daily website dissemination of the MII CM security file using the same basename pattern via All Reports. It does not define `PrtdToTrad` or `DelFlg`.
4. NSE/MSD/67344 (19-Jan-2025), page 3, explicitly distinguishes two MII CM Security File website populations: “NSE Listed securities” and “NSE Listed and BSE Exclusive securities”. This confirms the two population labels, but does not prove which empirical Part-91 Library payload corresponds to which label; no original per-file download receipt/response metadata was supplied.
5. NSE/CMTR/73927 (28-Apr-2026), page 92, preserves the known schema boundary: legacy security.txt / nnf_security.dat field 6 has a stated value mapping, while the separate MII CSV field 17 `PrtdToTrad` table has blank value/description cells. No MII-specific mapping can be inferred from the legacy field.

Official URLs:
- https://nsearchives.nseindia.com/content/circulars/MSD54422.pdf
- https://nsearchives.nseindia.com/content/circulars/MSD57416.pdf
- https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
- https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/55296/NSE-issued-a-circular-regarding-the-Capital-Market-Consolidated-Circular-April282026.pdf

## 3. Retrieval limitation and evidence boundary
- Public official search surfaced references to NSE/MSD/55276 and NSE/MSD/56654 through the official NSE/MSD/57416 circular, and a third-party regulatory index provided metadata describing the subjects of those two circulars. However, the actual 55276/56654 attachments were not retrieved as original official NSE documents in this audit. A third-party description is not accepted as an authoritative field-value source.
- No official, publicly retrievable MII-specific security-master data dictionary / ISO-tag catalogue was located in the reviewed official sources that explicitly maps MII `PrtdToTrad` values or MII `DelFlg` Y/N values.
- NSE's later UDiFF phase-2 guidance and trade/Bhavcopy formats are not treated as a substitute for the earlier MII Security Master field-value dictionary.
- No guessed URL, mirrored codebook, legacy schema transfer, or third-party semantic mapping was used.

## 4. Field and PIT decisions
- MII `PrtdToTrad`: UNKNOWN.
- MII `DelFlg`: UNKNOWN.
- Exact Part-91 empirical-payload-to-official-report-label provenance: UNKNOWN.
- Full-universe PIT accepted rows: 0.
- Full PIT Decision Ledger: BLOCKED_NOT_BUILT.
- V11.4: BLOCKED_NOT_ADMISSIBLE.
- Raw MII field values remain unchanged; no active/deleted or permitted/not-permitted interpretation is applied.

## 5. Completion and invariants
- Completed: official circular-chain trace; confirmed the separate ISO-tag publication chain, MII security-file dissemination route, and two distinct MII population labels; preserved the unresolved MII codebook boundary.
- Not completed: retrieval of original NSE/MSD/55276 and NSE/MSD/56654 attachments, authoritative MII field-value semantics, and exact file-to-report-label receipts.
- Research spend INR 0; official/free sources only; no paid APIs, external contact, synthetic rows, guessed mappings, fabricated receipts/timestamps, workflow dispatch, tests, production changes, ranking changes, Engine A–E rebuild, or CORE-672 rebuild.
- UNKNOWN is neither PASS nor FAIL.

## Next highest-impact task
Acquire the original official NSE/MSD/55276 and NSE/MSD/56654 circular attachments (or NSE-issued MII Security Master field/ISO-tag catalogue) and inspect the exact Capital Market Security Master section for `PrtdToTrad` and `DelFlg` value definitions. If the attachments are only accessible through member extranet, request the user to supply the original documents; do not contact NSE or infer values. Keep PIT and V11.4 blocked until semantics and file-population receipts are both established.
