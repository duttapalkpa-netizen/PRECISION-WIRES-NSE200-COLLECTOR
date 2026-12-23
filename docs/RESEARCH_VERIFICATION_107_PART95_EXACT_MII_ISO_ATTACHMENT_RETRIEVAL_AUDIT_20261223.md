# PRECISION-WIRES V11.3 — Research Verification 107, Part-95
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Exact official MII ISO-tag attachment retrieval audit

Decision: PART95_OFFICIAL_REFERENCE_CHAIN_RECONFIRMED__MSD55276_AND_MSD56654_ORIGINAL_ATTACHMENTS_NOT_RECOVERED__MII_STATUS_SEMANTICS_UNKNOWN__PIT_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched Master Continuity Acceptance Ledger; pre-Part-95 blob SHA: 2d40cb7c1c8223384c55abba94fef009a671eb31.
- Re-read Part-94 report and QA (report blob f45d01e7f2af525394b4e5163ea5797eb35aa14e; QA blob d3a39f2181d48d243ad79951391311ca574f8961).
- Reused prior PASS evidence. No repeated Part-91 parsing/hash/identity QA, Part-92 raw status distribution, Part-93/94 circular-chain review, Engine A–E or CORE-672 work.

## 2. Bounded official-source retrieval
- Searched exact NSE circular identifiers NSE/MSD/55276 (17-Jan-2023) and NSE/MSD/56654 (09-May-2023), including official NSE archive domains.
- No original official NSE PDF attachment for either identifier was surfaced/retrieved in this bounded search. No attachment was downloaded or hashed.
- Official NSE/MSD/57416 (04-Jul-2023) was retrieved and explicitly references both circulars as part of the MII-Member Interface ISO-tag standardisation chain. It confirms the compressed CM MII Security File naming pattern and /common/ntneat path, but does not reproduce field-level definitions.
- Official NSE/MSD/56202 (29-Mar-2023) independently references NSE/MSD/55276 in the timeline-extension context. It contains no MII status-field value codebook.
- Official NSE/MSD/60315 (19-Jan-2024) confirms daily website dissemination of NSE_CM_security_ddmmyyyy.csv.gz via All Reports; it does not define status-field values.
- The previously established NSE/CMTR/73927 page-92 boundary remains controlling: legacy security.txt field-6 semantics cannot be transferred to MII CSV field-17 PrtdToTrad. No new official MII-specific DelFlg or PrtdToTrad value semantics were located.

## 3. Evidence decisions
- Original NSE/MSD/55276 attachment retrieved: NO.
- Original NSE/MSD/56654 attachment retrieved: NO.
- MII-specific field dictionary / ISO-tag catalogue with explicit PrtdToTrad values: NOT LOCATED.
- MII-specific DelFlg Y/N semantics: UNKNOWN.
- Exact Part-91 empirical payload-to-official report-label provenance: UNKNOWN.
- MII PrtdToTrad: UNKNOWN.
- Accepted full-universe PIT rows: 0.
- Full PIT Decision Ledger: BLOCKED_NOT_BUILT.
- V11.4: BLOCKED_NOT_ADMISSIBLE.
- Raw values remain unchanged; no inferred active/deleted or permitted/not-permitted mapping.

## 4. Sources inspected
- Official NSE/MSD/57416: https://archives.nseindia.com/content/circulars/MSD57416.pdf
- Official NSE/MSD/56202: https://archives.nseindia.com/content/circulars/MSD56202.pdf
- Official NSE/MSD/60315: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- Official NSE/MSD/67344 population-label evidence retained from Part-94.
- Official NSE/CMTR/73927 page 92 field-boundary evidence retained from Part-94.
Search-result metadata and third-party circular descriptions were treated only as leads, not as authoritative field semantics.

## 5. Invariants
- INR 0; free official sources only.
- No paid APIs, external contact, synthetic rows, guessed mappings, fabricated receipts/timestamps, workflow dispatch, tests, production changes, ranking changes, Engine A–E rebuild or CORE-672 rebuild.
- Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
- UNKNOWN is neither PASS nor FAIL.

## Next highest-impact task
The missing original NSE/MSD/55276 and NSE/MSD/56654 attachments (or an NSE-issued MII Security Master ISO-tag catalogue) remain the only acceptable next evidence for field semantics. If they are held only in member extranet, request the user to provide the original files; do not contact NSE, use third-party interpretations, or infer mappings. Separately, exact per-file report-label receipts are still required before PIT population assignment. Keep PIT and V11.4 blocked.
