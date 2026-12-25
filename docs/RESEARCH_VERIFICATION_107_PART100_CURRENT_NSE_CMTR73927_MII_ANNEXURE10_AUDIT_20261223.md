# PRECISION-WIRES V11.3 — Research Verification 107, Part-100
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Current NSE consolidated circular audit for MII security-master authority and access scope

Decision: PART100_CURRENT_NSE_CMTR73927_RECONFIRMS_MII_DUAL_POPULATION_AND_MEMBER_PATHS__NO_MII_DELFLG_CODEBOOK_IN_CONSOLIDATED_PDF__PIT_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched Master Continuity Ledger; pre-Part-100 blob SHA: f6342d0cc01735643e29dfc1756efc291c6ff166.
- Re-read Part-99 report and QA; report blob SHA cb3310f43d4f41e7d2304b3430aa374b0b15cc66; QA blob SHA 30b0e0ad7694b75fd44611eea13a66766b146d71.
- Re-searched Library for Part-91 original receipts, original MSD/55276 and MSD/56654, MII field catalogue, Part-23/24/25/26 evidence. Reused all prior PASS; no raw MII payload parsing, hashing, identity joins or distributions repeated; no Engine A–E/CORE-672 work.

## 2. New authoritative current-source audit
- Retrieved the 101-page Capital Market Consolidated Circular NSE/CMTR/73927, dated 28-Apr-2026, official NSE-issued circular copy.
- The circular explicitly says it replaces the prior consolidated circular NSE/CMTR/67774 dated 30-Apr-2025 and compiles instructions through 31-Mar-2026.
- Part C, Item 5.7, pages 91–93 reproduces the MII/interop provisions from NSE/MSD/67344 dated 28-Mar-2025.
- It confirms: (1) BSE-exclusive securities have a dollar-sign suffix in NSE-side symbol; (2) MII field 17 is PrtdToTrad; value 2 denotes BSE listed/BSE-exclusive; such securities are eligible but tradeable only after invocation of alternative trading venue; (3) NSE-only MII population display label is CM- MII- Security File (.gz) - (NSE Listed securities), for members exclusively registered/enabled on NSE; (4) NSE+BSE population display label is CM- MII- Security File (.gz) - (NSE Listed and BSE Exclusive securities), with member extranet path /cmftp/common/ntneat/interop; (5) both website report rows point to All Reports and use same date-based MII basename pattern; (6) members should upload appropriate security master daily before trading hours.
- The consolidated circular's final annexure index lists Structure of security master file (MII - Security File) as Annexure 10, but the retrieved 101-page PDF terminates at page 101 with an annexure index; no Annexure 10 field-by-field schema table is included in the retrieved PDF text. Text find for DelFlg returns no match. This is a documented retrieval boundary, not proof that no separate attachment exists.
- Source PDF: https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/55296/NSE-issued-a-circular-regarding-the-Capital-Market-Consolidated-Circular-April282026.pdf
- NSE circular index: https://www.nseindia.com/static/resources/consolidated-master-circulars

## 3. MII field-semantic decision unchanged
- PrtdToTrad=2: VERIFIED BSE-listed/BSE-exclusive with alternative-venue invocation condition.
- PrtdToTrad=0/1: UNKNOWN.
- MII DelFlg=N/Y: UNKNOWN. Consolidated PDF has no DelFlg match; legacy security.txt Delete Flag semantics are not transferred.
- Keep normal-market status, market-specific eligibility, permitted-to-trade and venue-invocation state separate. Eligible does not mean currently tradeable.
- Consolidated circular does not resolve exact Part-91 per-file All Reports receipt or population assignment.

## 4. PIT gate status
| Gate | State |
|---|---|
| Part-91 schema/composite-key QA | PASS (reused) |
| Dual MII population labels and separate member paths | PASS |
| PrtdToTrad=2 meaning | VERIFIED |
| PrtdToTrad=0/1 meaning | UNKNOWN |
| MII DelFlg Y/N | UNKNOWN |
| Original MSD/55276 and MSD/56654 attachment retrieval | NOT_RECOVERED |
| Annexure 10 MII schema table within retrieved consolidated PDF | NOT_PRESENT_IN_RETRIEVED_PDF |
| Exact Part-91 file-to-population receipt | UNKNOWN |
| Accepted full-universe PIT rows | 0 |
| Full PIT Decision Ledger | BLOCKED_NOT_BUILT |
| V11.4 | BLOCKED_NOT_ADMISSIBLE |

## 5. Invariants
- INR 0; official/free sources only.
- No paid APIs, external contact, synthetic data, guessed mapping, fabricated receipts/timestamps, workflow dispatch or tests.
- No production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 or Engine A–E changes.
- No population assignment by filename, size, row count or status distribution.
- UNKNOWN is neither PASS nor FAIL.

## 6. Next highest-impact task
1. Obtain Annexure 10 / original member-interface MII structure attachment and original MSD/55276, MSD/56654 through user-provided member-side documents or a directly accessible official attachment.
2. Obtain original Part-91 per-file All Reports receipts/response metadata identifying exact display label.
3. Only after these artifacts exist, resolve MII DelFlg and remaining PrtdToTrad values, then build and independently reconcile full PIT Decision Ledger.
4. Keep V11.4 blocked until all gates pass; no Engine A–E rebuild.