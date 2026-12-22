# PRECISION-WIRES V11.3 — Research Verification 107, Part-93
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — Official MII field-codebook gap audit

Decision: PART93_OFFICIAL_LEGACY_DELETEFLAG_DEFINITION_FOUND_BUT_NOT_TRANSFERABLE__MII_PRDTTOTRAD_AND_DELFLG_REMAIN_UNKNOWN__PIT_V11_4_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched current Master Continuity Acceptance Ledger; blob SHA before Part-93: 0838f7138b494bb4acd0da01cb3690ffcd8ab4b9.
- Re-read Part-92 report and QA. Reused all Part-91/92 raw-payload, schema, identity and status-distribution PASS evidence; no duplicate raw parsing, hashing, anchor checks, or distributions.
- Selected only the unresolved next task: official NSE MII-specific field dictionary / member-interface specification search for PrtdToTrad and DelFlg.
- No Engine A–E / CORE-672 rebuild; no Production Selector, RANKING_SCORE or +1 PRESSURE_FADE changes.

## 2. Official source audit
Reviewed the following official NSE/NSE Data & Analytics documents:
1. NSE Data & Analytics, *NSE – Masters Data / Master Data Specification*, Version 1.5, dated 01-Jul-2024, official NSE archive PDF. It documents the pipe-delimited legacy Capital Market `security.txt` master (pages 8–11). It defines legacy `Delete Flag` as `N = Active`, `Y = Deleted` (PDF page 11; extracted source lines 448–454). It separately defines legacy `Permitted To Trade` as 0 = listed but not permitted to trade and 1 = permitted to trade (page 9; lines 229–234). This is NOT the MII CSV schema: the document explicitly describes `security.txt`, pipe-separated records, and the NSE Data & Analytics Master Data product. Therefore neither legacy mapping is transferred to MII `DelFlg` or `PrtdToTrad`.
2. NSE/MSD/54422 (14-Nov-2022), official MII standardisation circular: announces standardised MII formats and says ISO tags would be published separately. The public text reviewed does not define the requested MII status values.
3. NSE/MSD/57416 (04-Jul-2023), official compression circular: confirms MII CM Security File naming and compressed CSV dissemination; it references earlier MII/ISO-tag circulars but does not publish the requested field-value codebook in the reviewed text.
4. NSE/MSD/60315 (19-Jan-2024), official dissemination circular: confirms daily website dissemination of `NSE_CM_security_ddmmyyyy.csv.gz`; it does not define the status values.
5. NSE/MSD/67344 (19-Jan-2025), page 2: identifies legacy `security.txt` / `nnf_security.dat` field 6 `PermittedToTrade` value 2 as BSE listed, while the separate MII CSV field 17 `PrtdToTrad` has blank new-value and description cells. The narrative says BSE-exclusive securities are eligible but tradeable only upon invocation of the alternative trading venue mechanism. This is not a complete MII value codebook.
6. NSE/CMTR/73927 (28-Apr-2026), page 92, repeats the same distinction: legacy field-6 value 2 is explicit; MII field-17 values are blank.

Official URLs:
- https://nsearchives.nseindia.com/web/sites/default/files/inline-files/NSE_MasterData_Technical_Specifications.pdf
- https://nsearchives.nseindia.com/content/circulars/MSD54422.pdf
- https://nsearchives.nseindia.com/content/circulars/MSD57416.pdf
- https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
- https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/55296/NSE-issued-a-circular-regarding-the-Capital-Market-Consolidated-Circular-April282026.pdf

## 3. Field decision
- MII `PrtdToTrad`: UNKNOWN. Do not map 0/1/2 from legacy security master or infer from row membership.
- MII `DelFlg`: UNKNOWN. The legacy `Delete Flag` N/Y definition is real but belongs to a different file schema/product; no explicit MII equivalence was located.
- The 2008 legacy `security.gz` circular and 2024 NSE Data & Analytics legacy master specification are corroborating legacy-only definitions, not MII-specific authority.
- Third-party commentary encountered in search results was not accepted as authority for MII field semantics.
- Raw MII values remain preserved exactly; no status recoding or active/deleted interpretation is applied.

## 4. Impact on PIT and V11.4
- Exact official report-label provenance for the four Part-91 files remains UNKNOWN.
- MII `PrtdToTrad` semantics remain UNKNOWN.
- MII `DelFlg` semantics remain UNKNOWN.
- Full-universe PIT accepted rows remain 0; full PIT Decision Ledger remains BLOCKED_NOT_BUILT; V11.4 remains BLOCKED_NOT_ADMISSIBLE.
- No PIT promotion is justified by the newly found legacy documentation.

## 5. Completion and invariants
- Completed: bounded official-source codebook audit; identified a genuine legacy Delete Flag definition and explicitly prevented schema-crossing inference.
- Not completed: MII-specific value semantics and exact report-label receipt/provenance.
- Research spend INR 0; official/free sources only; no paid APIs, external contact, synthetic rows, guessed mappings, fabricated receipts/timestamps, workflow dispatch, tests, production changes, or ranking changes.
- UNKNOWN is neither PASS nor FAIL.

## Next highest-impact task
Obtain an official MII-specific data dictionary/ISO-tag schema attachment or member-interface specification that explicitly binds MII column `DelFlg` and `PrtdToTrad` to value definitions and version applicability. If the official public record remains unavailable, request user-supplied original NSE member documentation (no external contact without permission); otherwise preserve UNKNOWN and keep PIT/V11.4 blocked.
