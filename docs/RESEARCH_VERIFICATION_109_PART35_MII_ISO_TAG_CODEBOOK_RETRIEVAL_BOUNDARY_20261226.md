# PRECISION-WIRES V11.3 — Research Verification 109, Part-35
**Date:** 26-Dec-2026  
**Priority:** 100/100 — MII ISO-tag/codebook evidence retrieval boundary  
**Mode:** HIGH-IMPACT EVIDENCE-FIRST; read-only official-source audit and research-document update.

## 1. Mandatory continuity preflight
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; branch `main`.
- Latest pre-Part-35 ledger commit: `1457cc8a9cb89a83916ce7c593b9a9c5e0a905cc`.
- Pre-Part-35 Master Ledger blob SHA-1: `d42ffde25635b00d5d164c5edfc1f8bdc15c6054`.
- Part-34 report blob SHA-1: `631c6c069ac64ae660b4e02815639c0e16c6165d`.
- Part-34 QA blob SHA-1: `052dea82a9a443c8c415f75a40912e474275ccd1`.
- Latest commit history, current ledger, Part-34 report and QA were fetched from GitHub. Existing raw-file SHA/gzip/schema/identity PASS work was reused and not repeated.

## 2. New official-source chain findings
### PASS — the ISO-tag workstream is real, but its codebook was not retrieved
1. NSE/MSD/54422 (14-Nov-2022), official PDF: https://nsearchives.nseindia.com/content/circulars/MSD54422.pdf. The circular says ISO tags for the new standardized files would be published separately. The reviewed circular itself does not provide the requested `PrtdToTrad` or `DelFlg` code dictionary.
2. NSE/MSD/57416 (04-Jul-2023), official PDF: https://nsearchives.nseindia.com/content/circulars/MSD57416.pdf. This official circular explicitly references NSE/MSD/54422, NSE/MSD/55276 (17-Jan-2023) and NSE/MSD/56654 (09-May-2023) as the MII standardization-with-ISO-tags circular chain. It confirms compressed MII security-file naming, but its reviewed text does not reproduce the requested field-value codebook.
3. NSE/MSD/60315 (19-Jan-2024), official PDF: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf. It confirms daily website dissemination and the canonical CM filename; it is not a field-value dictionary.
4. NSE/MSD/67344 (28-Mar-2025), official PDF: https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf, page 2. It leaves the MII CSV field-17 `PrtdToTrad` numeric “new value provided” cell blank while explicitly giving value 2 to legacy `security.txt`/ `nnf_security.dat` field 6. Do not transfer the legacy code to MII.
5. NSE/CMTR/73927 (28-Apr-2026), consolidated circular page 92, repeats the same legacy-vs-MII distinction (official document URL recorded in Part-34).

### Bounded retrieval result — unresolved
- Searched the official NSE archive/search surface for the primary circular/attachment chain `NSE/MSD/55276` and `NSE/MSD/56654`, ISO tags, `PrtdToTrad`, and `DelFlg`.
- Search did not return a retrievable official NSE attachment/codebook defining all MII `PrtdToTrad=0/1/2` and `DelFlg=Y/N` values. Directly attempted the two expected NSE archive PDF paths; the browser retrieval returned an internal access error. This is a retrieval limitation, not evidence that the documents do not exist.
- Third-party summaries surfaced, but they are not accepted as authoritative field semantics and were not used to promote any code mapping.
- Therefore the codebook remains NOT_RETRIEVED; semantic values remain UNKNOWN.

## 3. Part-35 acceptance matrix
| Item | Decision |
|---|---|
| Current GitHub ledger / Part-34 artifacts fetched | PASS |
| NSE/MSD/54422 states ISO tags were to be published separately | PASS |
| NSE/MSD/57416 officially references 54422, 55276 and 56654; compressed MII filename confirmed | PASS |
| NSE/MSD/60315 daily website route and filename | PASS_REUSED |
| NSE/MSD/67344 legacy field-6 value 2 vs blank MII field-17 value cell | PASS_REUSED |
| Primary official 55276 / 56654 ISO-tag attachment retrieved and inspected | BLOCKED — not retrievable in this bounded search |
| MII `PrtdToTrad=0` semantics | UNKNOWN |
| MII `PrtdToTrad=1` semantics | UNKNOWN |
| MII `PrtdToTrad=2` semantics | UNKNOWN / NOT ESTABLISHED |
| MII `DelFlg=N/Y` semantics | UNKNOWN |
| Four retained MII files' per-file receipt-to-population binding | UNKNOWN (4/4) |
| Minimum two-ISIN cohort PIT admission | BLOCKED |
| Accepted PIT rows | 0 |
| Backtest | NOT_RUN |

## 4. Minimum cohort — prior evidence retained, no false promotion
- `INE551C01044` (SHUKRAMED/SHUKRAPHAR): 19-Nov MII symbol differs from CM symbol before official 20-Nov symbol-change effective date; MII snapshot cutoff/availability and per-file population receipt remain unknown. 19-Nov PIT remains BLOCKED. 20-Nov symbol+series concordance is a narrow PASS only, not PIT admission; CM source lacks ISIN.
- `INE467D01017` (BRAHMVIRAT): MII EQ vs CM BE remains a non-equivalent series conflict; no coercion.
- Existing four MII payload SHA-256, gzip, 120-column schema and internal ISIN anchor checks remain PASS_REUSED from Parts 28/33. No re-download or rehash was performed in Part-35.
- PIT accepted rows remain zero; no backtest.

## 5. Next evidence-first action
- Continue only with a publicly retrievable primary NSE ISO-tag annexure/codebook or an official per-file dated receipt that binds each retained payload to its exact All Reports population.
- If the primary document cannot be retrieved from a legitimate public route, preserve UNKNOWN/BLOCKED. Do not infer from legacy formats, third-party summaries, filename, size, row count, or observed data values.
- Do not pursue institutional applications, external contact, restricted member extranet or endpoint probing.

## 6. Safeguards and invariants
No new NSE download, scraping, endpoint probing, raw-file reprocessing, rehash, external contact, institutional application, workflow dispatch, backtest, production edit, merge, or spend. ₹0.
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

**Decision:** `PART35_OFFICIAL_ISO_TAG_CIRCULAR_CHAIN_PASS__PRIMARY_55276_56654_ATTACHMENT_NOT_RETRIEVED__MII_PRDTTOTRAD_0_1_2_UNKNOWN__MII_DELFLG_Y_N_UNKNOWN__FOUR_FILE_RECEIPT_BINDING_UNKNOWN__MINIMUM_COHORT_PIT_BLOCKED__NO_BACKTEST`
