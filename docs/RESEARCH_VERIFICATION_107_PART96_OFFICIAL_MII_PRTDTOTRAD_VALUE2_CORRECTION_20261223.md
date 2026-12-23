# PRECISION-WIRES V11.3 — Research Verification 107, Part-96
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Official MII PrtdToTrad semantic correction and evidence reconciliation

Decision: PART96_OFFICIAL_MSD67344_TABLE_CONFIRMS_MII_PRTDTOTRAD_VALUE_2_AS_BSE_LISTED__VALUES_0_1_AND_DELFLG_REMAIN_UNKNOWN__PIT_STILL_BLOCKED

## 1. Mandatory continuity preflight and duplicate-work prevention
- Re-fetched current Master Continuity Acceptance Ledger; pre-Part-96 blob SHA: 887643ddbff75b5f54393e73a3a4fd3eb8fde14f (verified prior-turn current blob SHA: 887643ddbff75b5f54393e73a3a4fd3eb8fde14f).
- Re-read Part-95 report and QA; report blob SHA aabaaa4e1d18df20d8dfc4a349d7491ff82d95ef; QA blob SHA 027814fbbd3712f0af67723bb6fc674f73217f58.
- Library search reused existing MII evidence boundary pages 23–26 and older source discovery checkpoint. No repeated raw MII payload parsing, hashing, row counts, identity joins, status distributions, Engine A–E or CORE-672 work.

## 2. New authoritative evidence: direct visual inspection of original NSE circular
- Retrieved official NSE/MSD/67344 PDF from https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf.
- Confirmed PDF metadata: Download Ref No NSE/MSD/67344, date 28-Mar-2025.
- Inspected page 2 (zero-indexed PDF page 1) as a rendered page image, not only extracted text.
- Section C.2 says: “A new value ‘2 – BSE listed’ shall be introduced in the existing field of security master” to identify BSE-exclusive securities.
- The table has two file/field rows under the same merged “New value provided” and “New value description” cells:
  1. security.txt / nnf_security.dat — field 6 — PermittedToTrade
  2. NSE_CM_security_ddmmyyyy.csv.gz — field 17 — PrtdToTrad
- The shared merged cells assign value 2 and description “BSE listed” to BOTH rows. This directly confirms the MII CSV field-17 mapping; it is not a transfer inferred from the legacy schema.
- Section C.3 states these exclusive securities are in “Eligible” state but tradeable only upon invocation of the alternative trading venue mechanism.
- Section D separately distinguishes NSE-listed MII file from NSE-listed-and-BSE-exclusive MII file populations.
- Official source URL: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf (page 2).

## 3. Explicit correction to earlier Parts 93–95
- Earlier Parts 93, 94 and 95 treated the MII field-17 value/description cells as blank and concluded PrtdToTrad semantics were entirely UNKNOWN.
- Direct visual inspection of the original page shows the value/description cells are merged across both field rows. The text extraction's row segmentation obscured the shared cell. The earlier “blank cells” conclusion was therefore an extraction/interpretation error.
- Corrected MII-specific decision: PrtdToTrad raw value 2 = BSE listed / BSE-exclusive security. This is a directly documented MII CSV mapping.
- Operational constraint: such securities are not automatically normal NSE-tradable; the circular says trading requires invocation of the alternative trading venue mechanism.
- Do NOT infer meanings for MII PrtdToTrad values 0 or 1; they remain UNKNOWN until an authoritative definition is found.
- MII DelFlg Y/N semantics remain UNKNOWN. The legacy security.txt Delete Flag N/Y mapping is still not transferred to MII DelFlg.
- Part-95's original attachment retrieval finding for MSD/55276 and MSD/56654 remains unchanged: neither original attachment was retrieved in that bounded search. This does not invalidate the direct MII value-2 evidence in MSD/67344.

## 4. Library cross-check and prior artifact disposition
- Library page-23/25 records already noted the value-2 BSE-exclusive interpretation, but Part-93–95 subsequently regressed to UNKNOWN due to the extracted-table reading. Part-96 reconciles the discrepancy in favour of the original circular's visual table.
- Existing raw payloads, SHA-256 values, schema, row counts, identity joins and raw distributions are reused unchanged; no raw-file reprocessing or new data is claimed.
- Exact Part-91 empirical payload-to-official All Reports label provenance remains UNKNOWN. The two daily MII population variants must not be assigned from size/filename or field values alone.
- Accepted full-universe PIT rows: 0. Full PIT Decision Ledger remains BLOCKED_NOT_BUILT. V11.4 remains BLOCKED_NOT_ADMISSIBLE until exact report receipts, full universe reconciliation, status/eligibility semantics and all PIT gates pass.

## 5. Corrected field disposition
| MII field/value | Decision | Safe use |
|---|---|---|
| PrtdToTrad=2 | VERIFIED: BSE listed / BSE-exclusive | Preserve special-venue condition; not normal NSE tradability by default |
| PrtdToTrad=0 | UNKNOWN | Preserve raw value |
| PrtdToTrad=1 | UNKNOWN | Preserve raw value |
| DelFlg=N/Y | UNKNOWN | Preserve raw value; no active/deleted inference |
| Exact report variant label for Part-91 payloads | UNKNOWN | No population assignment |

## 6. Invariants and no-regression boundary
- Research spend INR 0; official/free sources only.
- No paid APIs, external contact, synthetic rows, guessed mappings, fabricated receipts/timestamps, workflow dispatch, tests, production changes, ranking changes, Engine A–E rebuild or CORE-672 rebuild.
- Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
- UNKNOWN is neither PASS nor FAIL.
- This is a research evidence correction only, not production selector authorization or PIT acceptance.

## 7. Next highest-impact task
1. Update downstream research-only PIT crosswalk/gate specification so PrtdToTrad=2 is explicitly BSE-exclusive and venue-invocation conditional; keep 0/1 unknown.
2. Keep DelFlg unknown pending MII-specific official codebook.
3. Recover exact original NSE/MSD/55276 and NSE/MSD/56654 attachments or NSE-issued MII ISO-tag catalogue; no guessed URL or third-party semantic acceptance.
4. Recover original download receipts proving which Part-91 payload maps to which All Reports population.
5. Only then build full PIT Decision Ledger and consider V11.4 admission. No production changes.
