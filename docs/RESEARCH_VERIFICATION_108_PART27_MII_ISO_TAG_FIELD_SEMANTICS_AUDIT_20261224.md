# Research Verification 108 — Part-27: NSE MII ISO-Tag Specification & Security-Master Field-Semantics Audit
Date: 24-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Preflight main ledger blob SHA-1: 965b2718971b00a75ca80a278d809eecb833a071
Preflight latest main commit: 43d9ffbf1e2c1d5b61178a22db0541f7cd4b6fd1
Decision: PART27_ISO_TAG_STANDARDISATION_CHAIN_PARTIALLY_CORROBORATED__FULL_FIELD_DICTIONARY_NOT_VERIFIED__PIT_GATE_REMAINS_BLOCKED

## 1. Scope and no-repeat control
Part-27 continues the Part-26 next action: official-document-only research into NSE/MSD/55276, NSE/MSD/56654 and subsequent implementation/format circulars. Reused Part-24 and Part-26 evidence. Did not repeat the 18-symbol reconciliation, 20-Nov-2026 PIT anchor join, or the existing 2,958/43 identity results.

## 2. Primary-source findings
1. NSE/MSD/57416 (04-Jul-2023), official NSE archive PDF: https://nsearchives.nseindia.com/content/circulars/MSD57416.pdf
   - Explicitly references NSE/MSD/54422 (14-Nov-2022), NSE/MSD/55276 (17-Jan-2023), and NSE/MSD/56654 (09-May-2023) as the MII ISO-tag standardisation chain.
   - Confirms compressed .csv.gz versions are disseminated alongside the then-existing CSV formats.
   - For CM MII Security File, records filename pattern NSE_CM_security_ddmmyyyy.csv.gz and member extranet path /common/ntneat.
   - This proves dissemination/packaging and reference-chain provenance, not the complete field dictionary.
2. NSE/MSD/60315 (19-Jan-2024), official NSE archive PDF: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
   - Confirms daily website dissemination of the CM MII Security File on All Reports effective 05-Feb-2024.
   - Establishes the date-specific filename pattern NSE_CM_security_ddmmyyyy.csv.gz.
3. NSE/MSD/67344 (28-Mar-2025), official NSE archive PDF: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
   - Distinguishes NSE-only from NSE + BSE-exclusive security-master variants.
   - Documents the narrow PrtdToTrad=2 meaning for BSE-exclusive securities subject to the alternative trading venue mechanism.
   - Does not establish the complete PrtdToTrad value dictionary or MII DelFlg semantics.

## 3. Original circulars 55276 and 56654 — retrieval limitation
- NSE/MSD/55276 is corroborated as dated 17-Jan-2023 and titled as an update on standardisation of MII-Member Interface files with ISO Tags. A secondary legal-update page summarises ISO tags as headers for instrument master files, trade files across segments, and specified Bhavcopy files.
- NSE/MSD/56654 is corroborated as dated 09-May-2023 and as an update to the ISO-tag standardisation chain. A secondary summary describes proposed MII file-format enhancements and says there was no change to the values/content then provided by NSE.
- The original primary PDF bodies and annexures for 55276 and 56654 could not be retrieved and inspected in this audit. NSE/MSD/57416 confirms their references but does not reproduce their complete annexures.
- Therefore no complete 120-column header list, field ordinal-to-tag mapping, datatype/length/nullability table, allowed-value enumeration, or effective-date/version transition matrix is claimed as verified.

Secondary corroboration (not substituted for NSE primary annexures):
- https://teamleaseregtech.com/updates/article/21138/nse-updated-on-the-standardisation-of-file-formats-for-the-mii-member-/
- https://teamleaseregtech.com/updates/article/23555/nse-notified-regarding-the-standardisation-of-file-formats-for-the-mii-mem/

## 4. Proven versus unproven
| Question | Result | Status |
|---|---|---|
| ISO-tag standardisation reference chain | NSE/MSD/57416 cites 54422, 55276, 56654 | CONFIRMED |
| ISO-tag headers introduced for specified MII files | Secondary summary of 55276; primary annexure unavailable | SUPPORTED, NOT PRIMARY-VERIFIED |
| 56654 proposed MII format enhancements | Secondary summary; primary annexure unavailable | SUPPORTED, NOT PRIMARY-VERIFIED |
| Compressed CM MII filename/extranet route | NSE/MSD/57416 | CONFIRMED |
| Daily website publication | NSE/MSD/60315 | CONFIRMED |
| NSE-only vs NSE+BSE-exclusive variants | NSE/MSD/67344 | CONFIRMED |
| Complete official 120-column schema | No complete primary annexure retrieved | UNKNOWN |
| Datatype, width, nullability, code lists, effective dates | Not fully documented by retrieved sources | UNKNOWN |
| Generic PrtdToTrad active/tradable mapping | Not documented | UNKNOWN |
| MII DelFlg semantics | Not documented | UNKNOWN |
| Date-specific active/eligible PIT membership rule | Not documented | UNKNOWN |
| Historical per-session ISIN continuity | Not established by these circulars | NOT ESTABLISHED |

## 5. Operational guardrails
- ISO-tag headers identify fields; header standardisation alone does not prove membership, tradability or active status.
- Preserve TckrSymb, SctySrs, ISIN, PrtdToTrad, market-specific status/eligibility and DelFlg as distinct data elements.
- Do not transfer legacy security.txt Delete Flag semantics to MII CSV DelFlg.
- Do not infer generic PrtdToTrad values from the narrow BSE-exclusive value-2 rule.
- Do not infer historical membership from presence in one dated snapshot.
- Do not infer delisting, suspension or ineligibility from absence in an incomplete snapshot.
- No synthetic crosswalk rows or missing-date fill.

## 6. Gate status after Part-27
- ISO-tag standardisation chain provenance: CONFIRMED.
- Exact original 55276/56654 annexure inspection: NOT RETRIEVED.
- Complete MII field dictionary: UNKNOWN / NOT BUILT.
- Generic PrtdToTrad and MII DelFlg semantics: UNKNOWN.
- PIT accepted rows: 0 (unchanged).
- Historical per-session ISIN continuity accepted: 0 (unchanged).
- Full PIT Decision Ledger: BLOCKED_NOT_BUILT.
- Project-specific NSE data-use permission G0: BLOCKED_NOT_ESTABLISHED.
- NSE-dependent raw acquisition, simulation and backtest: BLOCKED.

## 7. Next admissible high-impact action
1. Continue seeking original NSE-hosted 55276 and 56654 circular PDFs and annexures through official public document indexes only; no member-only extranet access or endpoint probing.
2. If original annexures remain unavailable, keep unverified field definitions UNKNOWN; do not reconstruct a field dictionary from memory or third-party snippets.
3. When primary annexures are available, build a field dictionary with source page, exact ordinal, ISO tag, description, datatype/length, allowed values, null handling, effective date and scope (NSE-only vs NSE+BSE-exclusive).
4. Any acquisition/processing of MII files still requires independently established project-specific written permission and separate user authorisation.
5. PIT admission and Fixed Rolling Backtest remain blocked until dated raw-source coverage, field semantics, identity continuity, permission and matured-label gates pass independently.

## 8. Safety and invariants
No NSE email/application; no download, endpoint probing, member-extranet access, raw MII processing, simulation, backtest, workflow dispatch or production modification. Spend INR 0. No paid APIs, synthetic data, guessed mapping, fabricated timestamps, forward-fill, date substitution or look-ahead. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged.

Final decision: Part-27 successfully documents the official circular reference chain and confirmed dissemination/format facts, while correctly refusing to claim a complete ISO-tag field dictionary. PIT and historical ISIN gates remain BLOCKED/UNKNOWN; no PASS is manufactured.
