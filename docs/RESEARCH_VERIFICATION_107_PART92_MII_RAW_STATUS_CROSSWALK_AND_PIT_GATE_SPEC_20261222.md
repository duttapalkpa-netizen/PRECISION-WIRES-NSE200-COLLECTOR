# PRECISION-WIRES V11.3 — Research Verification 107, Part-92
Date: 22-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — MII raw status field crosswalk and PIT decision gate

Decision: PART92_RAW_STATUS_DISTRIBUTIONS_REPRODUCED__OFFICIAL_MII_SEMANTICS_UNRESOLVED__PIT_MEMBERSHIP_GATE_SPECIFIED_NOT_PROMOTED

## 1. Mandatory continuity preflight
- Re-fetched Master Continuity Acceptance Ledger and re-read Part-91 report and QA before selecting work.
- Part-91 four-payload gzip/schema/composite-key QA and two-symbol dated identity presence are reused as PASS; not repeated.
- Part-89 official-source boundary remains binding. No Engine A–E, CORE-672, Production Selector, RANKING_SCORE or +1 PRESSURE_FADE changes.

## 2. Official-source crosswalk (bounded)
- NSE/MSD/67344 (19-Jan-2025), page 3, identifies two separate MII populations: NSE-listed securities and NSE-listed plus BSE-exclusive securities. Both use the same dated MII filename pattern; filename alone does not establish which population a file represents.
- NSE/CMTR/73927 (28-Apr-2026), Part C, Item 5.9, page 92: legacy security.txt / nnf_security.dat field 6 PermittedToTrade explicitly assigns value 2 = “BSE listed”. The separate MII CSV field 17 PrtdToTrad row has blank “New value provided” and “New value description” cells. The circular states BSE-exclusive securities are in Eligible state but tradeable only upon invocation of the alternative trading venue mechanism.
- Therefore the legacy value 2 mapping MUST NOT be copied to MII PrtdToTrad. Observed MII PrtdToTrad=2 remains an uninterpreted raw value. The BSE-exclusive narrative is not a complete MII field-value codebook.
- No official MII-specific definition for DelFlg values Y/N was located in the reviewed source set. Preserve raw values; do not infer deleted/active semantics.
- Sources:
  - https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf (page 3)
  - https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/55296/NSE-issued-a-circular-regarding-the-Capital-Market-Consolidated-Circular-April282026.pdf (page 92)
  - https://www.nseindia.in/all-reports

## 3. Raw observations from four Part-91 payloads
Counts below are observations only, not interpreted status:
| Date / empirical population | Rows | PrtdToTrad 0 | PrtdToTrad 1 | PrtdToTrad 2 | DelFlg N | DelFlg Y |
|---|---:|---:|---:|---:|---:|---:|
| 19-Nov smaller | 38,487 | 34,936 | 3,551 | 0 | 28,768 | 9,719 |
| 19-Nov larger | 48,144 | 34,936 | 3,551 | 9,657 | 38,425 | 9,719 |
| 20-Nov smaller | 38,495 | 34,944 | 3,551 | 0 | 28,773 | 9,722 |
| 20-Nov larger | 48,153 | 34,944 | 3,551 | 9,658 | 38,431 | 9,722 |

Cross-tab observations:
- In each larger empirical population, all PrtdToTrad=2 rows also have DelFlg=N (19-Nov 9,657; 20-Nov 9,658). This is correlation only and does not prove either field's meaning.
- PrtdToTrad=0 includes both DelFlg=N and Y; PrtdToTrad=1 also includes both N and Y. No active/deleted inference is admissible.
- Smaller populations contain no PrtdToTrad=2 rows; larger populations contain those additional 9,657/9,658 rows. This is consistent with the larger population containing additional securities but does not independently prove exact official report-label provenance.
- Exact All Reports label-to-file receipt remains UNKNOWN.

## 4. PIT decision gate specification
A date-level PIT security row may be promoted to ACCEPTED only when all conditions are satisfied:
1. Original daily MII bytes and SHA-256 are recorded, and date is independently tied to the trading session.
2. Exact All Reports population label (NSE-listed vs NSE-listed+BSE-exclusive) is established by a retained official download receipt/response metadata, not inferred from row count or field values.
3. MII-specific authoritative definitions for every status field used by the inclusion rule are available and version/date applicable. Legacy security.txt mappings are not transferable.
4. Raw values are preserved exactly; unknown/null/unmapped values remain UNKNOWN and cannot be treated as PASS or FAIL.
5. Identity key is date + TckrSymb + SctySrs + ISIN. No BE-to-EQ coercion, symbol-only join, forward-fill, or guessed rename.
6. Active/eligible/tradable are separate concepts. “Eligible” does not imply unconditional normal-market tradability; venue invocation conditions must be modeled only where the official source defines them.
7. Full-universe denominator and excluded/unknown rows are reconciled with a reproducible row-level ledger and independent QA.

Current gate state:
- Four raw date×empirical-population files: payload/schema PASS (reused Part-91).
- Exact official report-label provenance: UNKNOWN.
- MII PrtdToTrad semantics: UNKNOWN.
- MII DelFlg semantics: UNKNOWN.
- Full-universe PIT accepted rows: 0.
- Full PIT Decision Ledger: BLOCKED_NOT_BUILT.
- V11.4: BLOCKED_NOT_ADMISSIBLE.

## 5. Part-92 completion and invariants
- Completed: raw status distributions and cross-tabs documented; conservative field crosswalk and explicit PIT acceptance contract recorded.
- Not completed: authoritative MII status codebook, exact report-label provenance, full-universe PIT membership acceptance.
- No production changes, no selector/ranking/pressure-fade changes, no tests or workflow dispatch, no Engine A–E / CORE-672 rebuild.
- Research spend INR 0; no paid APIs, external contact, synthetic rows, guessed mappings, fabricated timestamps or invented receipts.
- UNKNOWN is neither PASS nor FAIL.

## Next highest-impact task
Locate an official NSE MII-specific field dictionary / member-interface specification that explicitly defines PrtdToTrad and DelFlg. If none is publicly documented, retain UNKNOWN and record the exact evidence gap; do not promote PIT membership or V11.4.


## Part-97 addendum — PIT gate correction from official MII field-17 evidence (23-Dec-2026)
- Pre-Part-97 ledger blob SHA: 63b3e77ae60d98af9da7acc7374ea783e472401f; Part-92 gate blob SHA: 5598c1c70f4db5609207358e5c5e4c1fc0d36f41; Part-96 report/QA read and PASS evidence reused.
- Direct visual inspection of NSE/MSD/67344 (28-Mar-2025), page 2, Sections C.2/C.3 confirms MII CSV field 17 PrtdToTrad value 2 = BSE listed / BSE-exclusive. These securities are eligible but tradeable only upon invocation of the alternative trading venue mechanism.
- This is a direct MII-specific mapping. It supersedes the historical Part-92 sentence saying MII PrtdToTrad=2 is uninterpreted. Historical text remains for audit traceability; this addendum is controlling.
- Corrected PIT handling: PrtdToTrad=2 is BSE-exclusive with venue condition; PrtdToTrad=0/1 remain UNKNOWN; MII DelFlg N/Y remain UNKNOWN. Keep status, eligibility, permission and tradability separate.
- Exact Part-91 empirical payload-to-official All Reports label provenance remains UNKNOWN. Accepted full-universe PIT rows 0; full PIT Decision Ledger BLOCKED_NOT_BUILT; V11.4 BLOCKED_NOT_ADMISSIBLE. No row acceptance promoted.
- Report: docs/RESEARCH_VERIFICATION_107_PART97_PIT_GATE_CORRECTION_MII_PRTDTOTRAD2_20261223.md.
- QA: qa/results/part97_pit_gate_correction_mii_prdttotrad2_qa_20261223.json.
- Decision: PART97_PIT_GATE_CORRECTED_FOR_MII_PRTDTOTRAD_2_BSE_EXCLUSIVE__ZERO_AND_ONE_AND_DELFLG_REMAIN_UNKNOWN__PIT_BLOCKED.
- Next: recover MSD/55276 and MSD/56654, exact official All Reports receipts, and MII-specific definitions for remaining values. No guessed mappings, production changes, Engine A–E or CORE-672 rebuild.
- Invariants: INR 0; no paid APIs, external contact, synthetic rows, fabricated receipts, workflow dispatch, tests, production/ranking changes. UNKNOWN is neither PASS nor FAIL.
