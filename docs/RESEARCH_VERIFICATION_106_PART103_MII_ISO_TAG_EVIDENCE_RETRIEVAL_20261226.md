# PRECISION-WIRES V11.3 — Part-103 MII ISO-Tag Documentation Retrieval
Date: 2026-12-26 (Asia/Kolkata)
Base: Part-102 HEAD d92cfa3af0941273fa3b6d2228b2d7d705586b1b
Scope: Complete the next mandatory follow-up recorded after Part-93: inspect NSE MII-member-interface ISO-tag circulars, especially NSE/MSD/55276 and NSE/MSD/56654, for authoritative MII field semantics. Research-only.

## Executive result
Part-103 verified the official circular reference chain and recovered authoritative context about the MII ISO-tag format and file dissemination. It did not recover the complete 55276/56654 attachment payloads or an authoritative MII CSV DelFlg code-value definition. Therefore MII DelFlg remains UNKNOWN; no legacy security.txt mapping is promoted. The documentation retrieval task is PARTIAL, not PASS.

## Reused work
- Part-102 MII population distinction and PrtdToTrad=2 interpretation are reused; not recalculated.
- Part-101 200/200 raw-file byte/hash/DATE1 integrity PASS is reused; not recalculated.
- Prior Page-24/25 evidence boundary is reused. MII DelFlg remains raw/uninterpreted.

## Official NSE evidence recovered
1. NSE/MSD/54422 (14-Nov-2022) official circular states the standardized file formats were introduced for MII-Member Interface; ISO tags for new files were to be published separately. It also says ISO tags as headers were being developed. This is format/process evidence, not a code-value definition for DelFlg.
   URL: https://nsearchives.nseindia.com/content/circulars/MSD54422.pdf
2. NSE/MSD/55276 (17-Jan-2023) is identified by NSE-linked TeamLease notice as the update that started dissemination with ISO tags as headers for Instrument Master files, Trade files and specified Bhavcopy files. The notice says a table of file formats and extranet paths was attached, but the accessible page does not expose the full attachment content.
   URL: https://teamleaseregtech.com/updates/article/21138/nse-updated-on-the-standardisation-of-file-formats-for-the-mii-member-/
3. NSE/MSD/56654 (09-May-2023) is explicitly referenced by later NSE circular NSE/MSD/57416 as part of the MII ISO-tag standardisation reference chain. The original 56654 PDF/annexure was not retrievable from the inspected official archive URL or available Library material during this run.
   Expected archive URL tested: https://nsearchives.nseindia.com/content/circulars/MSD56654.pdf
4. NSE/MSD/57416 (04-Jul-2023), official NSE circular, explicitly references 54422, 55276 and 56654 as the MII ISO-tag standardisation circular chain. It confirms the CM MII security filename transition from NSE_CM_security_ddmmyyyy.csv to NSE_CM_security_ddmmyyyy.csv.gz, with /common/ntneat member extranet path, and says CSV dissemination ceased from 17-Jul-2023. It does not define DelFlg values.
   URL: https://nsearchives.nseindia.com/content/circulars/MSD57416.pdf
5. NSE/MSD/67344 (28-Mar-2025), official NSE circular, directly identifies MII file field 17 PrtdToTrad; value 2 means BSE-listed, tradeable only upon invocation of the alternative trading venue mechanism. It also distinguishes the NSE-listed-only MII report population from the combined NSE-listed+BSE-exclusive report population. This is accepted as the field-17 interpretation and population boundary; it does not define DelFlg.
   URL: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf

## Field-level findings
| Item | Evidence | Disposition |
|---|---|---|
| ISO tags are MII CSV headers | NSE/MSD/54422 and 55276 reference chain | PASS for format/header context |
| CM MII compressed filename | NSE/MSD/57416 | PASS |
| PrtdToTrad field 17, value 2 | NSE/MSD/67344 | PASS; retain Part-102 rule |
| MII DelFlg field identity / column in supplied sample | Existing 120-column user-supplied MII sample audit (Page-25) | Observed only |
| MII DelFlg code values / semantics | No accessible authoritative MII-specific field definition recovered | UNKNOWN |
| Legacy security.txt Delete Flag N/Y mapping to MII DelFlg | No direct MII crosswalk | NOT PROVEN; prohibited |
| Original 55276/56654 attachment files | Not retrieved from official archive or Library in this run | BLOCKED / NOT RECOVERED |

## Retrieval attempts and limits
- Official NSE archive URLs for MSD55276.pdf and MSD56654.pdf were opened via the web retrieval path; both returned inaccessible/internal-error responses. This is a retrieval limitation, not evidence that the circulars do not exist.
- Official NSE MSD57416.pdf was accessible and independently confirms the reference chain.
- NSE MSD67344.pdf was accessible and confirms PrtdToTrad field 17 and separate MII population labels.
- Library search surfaced the existing MII evidence-boundary memo, MII sample/crosswalk artifacts, NSE/MSD/60315 dissemination circular, and UDiFF Trade/Bhavcopy workbook. It did not surface the original 55276/56654 attachment package or an MII Security Master field dictionary.
- No third-party field-code definition was promoted to authoritative evidence. No endpoint was guessed; no raw data downloaded; no external contact.

## Part-103 acceptance
- MII ISO-tag circular reference chain (54422 → 55276 → 56654 → 57416): PASS as documented reference chain.
- MII CSV compressed naming and member path: PASS.
- MII PrtdToTrad=2 interpretation: PASS, reused from official 67344.
- Original 55276/56654 annexure retrieval: BLOCKED / NOT RECOVERED.
- MII DelFlg code semantics: UNKNOWN.
- MII DelFlg = legacy security.txt Delete Flag: NOT PROVEN; do not map.
- Full date-aligned NSE-only PIT / ISIN continuity: BLOCKED / NOT ACCEPTED.
- Matured H+1/H+3/H+5 and fixed rolling backtest: NOT READY / NOT VALIDATED.
- Final Acceptance: BLOCKED.

## Next mandatory action (Part-104)
Obtain the actual 55276/56654 annexure bytes from an authorized NSE circular/document archive or already-authorized member documentation, preserve original file metadata and SHA-256, then inspect the CM MII Security Master field dictionary and permitted-value tables. If the annexures do not define DelFlg code semantics, keep it UNKNOWN and request no inferred mapping. Continue date-aligned NSE-listed-only MII PIT/ISIN acquisition separately; no candidate can pass PIT on schema interpretation alone.

## Invariants
₹0; official/free evidence only; no paid APIs, synthetic rows, guessed URLs/mappings, fabricated timestamps, forward-fill, date relabelling, look-ahead leakage, workflow dispatch, merge or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.
