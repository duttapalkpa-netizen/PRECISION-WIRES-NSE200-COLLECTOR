# GCR Continuation 466 — Peru HS73082011 official unit evidence audit
Date: 2026-12-07 (Asia/Kolkata)
Research Verification: 84 — Part 2
Status: OFFICIAL MAPPING UNIT EVIDENCE FOUND; SOURCE-RECORD CONFLICT UNRESOLVED
Scope: One highest-value Peru FY2025-26 export unit mismatch only. No other mismatch rows were adjudicated in this task.

## 1. Continuity preflight
- Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`; default branch `main`.
- Main HEAD before this task: `8a33efde31246dc452328986885af3812b58c53b`.
- Re-read Master Continuity Ledger; pre-update blob SHA: `50a57fe3fac0348961bed626f45501780e44f36e`.
- Re-read GCR Master Priority Queue; pre-update blob SHA: `be26d769ec83218c3011b33e70554c609d1a3efe`.
- Re-read Library Master Research Archive 1–81 and the GitHub Master Historical Audit 1–84.
- Reused accepted C363 annual Value–Quantity pair QA, C463 immutable description register, C464 mismatch inventory and C465 source-route discovery. No accepted PASS work was repeated.
- Active country remains PERU (PER); fixed 63-country cohort unchanged.

## 2. Source artifacts and immutable identifiers
- DGCIS FY2025-26 mapping workbook in Library: `QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx`; SHA-256 `0157c5eb4f1660cca18fe30d3f4f550ae2baa24c1c3f5d5ec02f55f20f92d7a8`; bytes 953,364.
- Peru export quantity raw workbook: `Peru_EXPORT_HS8_2025-26_Quantity.xlsx`; SHA-256 `22eb0bbbc5e36a6f7bdfc8eb16caef55774ee8d5ca36c185dcb5f48f07be7661`; bytes 135,260.
- Peru V3 mapped workbook: `PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx`; SHA-256 `c1ea952c0e064d28b4e0994e20aac7cab4ba40b4ac3a099a2ef775850ad5d86d`; bytes 411,314.
- Source quantity row: sheet `Data`, Excel row 2548; values `[2547,73082011,"TOWERS FOR TRANSMISSION LINE W/N ASSEMBLED","PERU","KGS",2434]`; canonical JSON row SHA-256 `5ac5d265803cc5b1344153d6767e16fb0b1359a9e07f9f22e156c1739d67bddf`.
- Mapped row: sheet `EXPORT_MAPPED`, Excel row 2548; USD value 5,400,719; quantity 2,434; source unit KGS; mapping unit NOS; row SHA-256 `efb960e9118cc7c4cc28c7d29513e5cdaf903494825c81d98ff862fbad144f0c`.
- DGCIS mapping workbook row: EXPORT sheet row 2625; ITCHS 73082011; unit NOS; row SHA-256 `e09008a4f54440eaac8f2438614577a502200ac8cc440a37ababe976073ad7ee`.
- DGCIS mapping workbook row: IMPORT sheet row 2450; ITCHS 73082011; unit NOS; row SHA-256 `ae9c29c59f032c946990f397a710cf7b12d25358f6ba7914280f74365759fe72`.
- Existing V3 workbook confirms the same row was previously flagged `UNIT_MISMATCH`; no source or workbook cell was modified.

## 3. Official evidence
1. Department of Commerce TIA Data Extraction page links the FY2025-26 DGCIS mapping workbook. The page separately states that current live data use the latest DGCIS FY2026-27 mapping; therefore this audit uses the FY2025-26 vintage only. URL: https://trade-analytics.commerce.gov.in/public/de?pg=de
2. The linked official DGCIS workbook URL resolves to `https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx`. Browser retrieval returned a JavaScript application shell, not the workbook bytes. The Library workbook has the exact linked filename and its known SHA-256 is recorded above, but official-download byte equivalence was NOT independently verified in this task.
3. The FY2025-26 DGCIS mapping workbook records ITCHS 73082011 as `NOS` in both EXPORT and IMPORT sheets.
4. DGFT Appendix 4RE, effective 01-Jun-2025, lists ITCHS 73082011 “For transmission line” with unit `u`. The parallel Appendix 4R also lists `u`. These are official 2025 tariff-schedule unit fields; this audit does not assume an undocumented formal equivalence between the symbol `u` and the DGCIS label `NOS`.
   - Appendix 4RE: https://content.dgft.gov.in/Website/dgftprod/13be3318-2140-49c1-acfd-6fbd1f3f8b28/Appendix%204RE%20%281%29.pdf
   - Appendix 4R: https://content.dgft.gov.in/Website/dgftprod/0f9aa468-8345-4b09-a8d0-9b7c8be5920f/Appendix%204R%20%281%29.pdf
5. A historical DGCIS ITC(HS) Chapter 73 document effective 01-Apr-2007 lists 73082011 in kg. This is a historical classification vintage and is NOT evidence that kg remained the valid FY2025-26 unit. URL: https://www.dgciskol.gov.in/Writereaddata/Downloads/2007/CHP_73.pdf

## 4. Adjudication
- DGCIS FY2025-26 mapping evidence: NOS (both import and export).
- DGFT 2025 Appendix 4RE/4R evidence: `u`.
- Peru bilateral raw quantity record: KGS, quantity 2,434.
- USD exposure: 5,400,719.
- Conclusion: the mapping-side official FY2025-26 evidence supports NOS, and the 2025 DGFT schedule independently records `u`; the source row remains KGS. This is a confirmed source-vs-current-mapping unit conflict, not a KG/KGS spelling normalization.
- The old 2007 kg schedule is retained as historical context only and is not allowed to override FY2025-26 mapping evidence.
- No conversion factor, physical equivalence, source error cause, corrected quantity or corrected unit has been established.
- No data was edited, converted, imputed or overwritten. Original raw quantity 2,434 KGS remains unchanged.

## 5. Acceptance status
- Official FY2025-26 mapping unit evidence: BOUNDED PASS (Library copy's internal content inspected; official web link confirmed; official byte-for-byte equivalence NOT_VERIFIED).
- 2025 DGFT schedule corroboration: PASS for the published `u` field.
- Source-record unit conflict: CONFIRMED / UNRESOLVED.
- HS73082011 row correction: NOT_AUTHORIZED / NOT_DONE.
- C464 inventory: still 28 Export + 1 Import unit mismatch rows; this task does not remove the HS73082011 exception.
- Peru parent: BLOCKED / NOT_ACCEPTED.
- No country score, GCR rank, issuer attribution, composite, stock signal or production change.

## 6. Next actions
1. Keep HS73082011 as an immutable exception; seek a publicly available official FY2025-26 raw-source schema/metadata note that explains why the record says KGS despite the DGCIS mapping unit NOS.
2. Continue with the next-highest-value mismatch only after preserving this evidence; do not generalize this one-code finding to other codes.
3. Continue the separately queued ordinary TIA/TradeStat recovery for March-2026 Peru Export and missing monthly Import Value–Quantity pairs, with actual receipt, timestamp/timezone, query filters, schema, units, mapping vintage and raw hashes.
4. No CAPTCHA bypass, scraping, reverse engineering, external contact, paid source or guessed correction.

## 7. Project invariants
₹0; free official sources only; no synthetic data; UNKNOWN is neither PASS nor FAIL; preserve all prior PASS artifacts, Run IDs, Commit SHAs and SHA-256 values; fixed 63-country cohort; Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged; no PR merge or production integration without explicit user approval.
