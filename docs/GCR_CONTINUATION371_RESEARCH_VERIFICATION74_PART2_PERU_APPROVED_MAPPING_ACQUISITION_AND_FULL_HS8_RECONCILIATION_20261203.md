# Research Verification 74 — Part 2: Approved Mapping Acquisition & Full HS8 Reconciliation
Date: 2026-12-03
Scope: Peru (PER), FY2026-27 Apr-Sep raw HS8 Value/Quantity workbooks; acquire the official QE/PC mapping, verify effective vintage and TIA extraction receipt, then reconcile all HS8 rows. Research-only.

## 1. Continuity and duplicate-prevention
- Re-read C370 Part-1, Master Continuity Ledger and GCR Master Priority Queue before continuing.
- Active dependency remains Peru. Reused C353/C367 pair-alignment and six-month value-bridge evidence; did not rerun accepted unchanged pair QA.
- Rechecked Library for official FY2026-27 mapping and TIA receipt. Only the FY2025-26 QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx was found; no FY2026-27 mapping bytes or TIA receipt surfaced.
- Four FY2026-27 raw workbooks remain present: Import Value, Import Quantity, Export Value, Export Quantity, all Apr-Sep only.

## 2. Fresh official source review
- Official TIA Data Extraction page (crawled 2026-12-03): https://www.trade-analytics.commerce.gov.in/public/de
  - Data Notes & Mappings explicitly state: current data classified as per latest DGCIS mapping of 2026-27.
  - Visible downloadable mapping-year links are 2021-22, 2022-23, 2023-24, 2024-25 and 2025-26 only.
  - Thus the portal confirms a live 2026-27 classification vintage but does not expose the corresponding mapping file bytes, hash, revision number or effective-from date.
- Official DGCIS home page: https://www.dgciskol.gov.in/Home.aspx
  - Lists QE/PC composition years through 2025-26; latest finalized trade and PC data notices through Aug-2026.
  - No FY2026-27 QE/PC mapping workbook or effective-date notification was located on the reviewed official page.
- Official DGCIS PC-level query route: https://ftddp.dgciskol.gov.in/dgcis/principalcommditysearch.html
  - Public query form supports date range, Export/Import, currency, report type and country of consignment/destination. This is a query endpoint, not an HS8 QE/PC mapping file and not a user-specific TIA extraction receipt.
- Official DGCIS guest portal: https://ftddp.dgciskol.gov.in/dgcis/guestindex.html
  - Exposes metadata, data release calendar, dissemination policy, revision policy, composition of PC commodity HS2012/HS2017/HS2022, FAQ and user manual. It does not itself provide proof that a specific Peru TIA extraction was submitted or exported.
- Official TIA page retrieval via the web reader's open operation returned an internal access error; search-indexed official page content remains readable and supports the classification note above. No claim is made that a direct interactive session was completed.

## 3. Acquisition outcome — strict evidence status
| Required artifact | Result | Acceptance |
|---|---|---|
| FY2026-27 DGCIS QE/PC mapping workbook bytes | Not found in Library or visible official download list | NOT_CAPTURED |
| Mapping SHA-256 / revision identity | Cannot hash absent bytes | NOT_CAPTURED |
| Official effective-from date / dated approval notice | Not located | NOT_CAPTURED |
| TIA actual Filter Parameter receipt | No user-side receipt in Library | NOT_CAPTURED |
| TIA actual CSV/XLSX export receipt / timestamp | No user-side receipt in Library | NOT_CAPTURED |
| Current portal's live classification note | Official page states latest DGCIS mapping 2026-27 | FOUND, but not a mapping artifact |

No file was fabricated, no old mapping was relabelled as 2026-27, no CAPTCHA was bypassed, and no hidden endpoint or user session was impersonated.

## 4. Full HS8 reconciliation — blocked at the authorization gate
The FY2025-26 mapping workbook is explicitly FY2025-26 and cannot be accepted as the FY2026-27 mapping. Therefore applying its QE/PC assignments to FY2026-27 would violate the vintage gate. The cross-vintage code-presence test from C369 remains diagnostic only:
- Import: 124/126 strict HS8 codes present; unmatched 13021939, 84219990.
- Export: 2,216/2,225 strict HS8 codes present; unmatched 13021921, 13021925, 13021939, 29242999, 29333999, 39232999, 84159090, 84219910, 84219990.
- Total unmatched: 11 strict HS8 codes.
- No padding, fuzzy matching, HS6-parent substitution, inferred QE/PC assignment, unit conversion or cross-unit aggregation.
- Full FY2026-27 mapping reconciliation status: BLOCKED / NOT_AUTHORIZED until official mapping bytes and effective vintage are accepted. Do not label full HS8 mapping PASS.

## 5. Existing raw-data gates retained
- Import Value/Quantity and Export Value/Quantity raw workbooks: present, FY2026-27 Apr-Sep (6/12 months).
- Existing pair alignment QA: C353/C367 PASS; reused, not duplicated.
- Strict HS8 row coverage and non-8-digit / blank metadata exceptions remain as previously recorded in C367; not silently repaired.
- Quantity units remain heterogeneous; preserve original units and do not aggregate unlike units.
- This part does not certify a full FY2026-27 dataset, a TIA-originated extraction, country FULL_PASS, or any issuer/market/stock signal.

## 6. Final disposition
- Official live mapping-vintage statement: FOUND.
- Approved FY2026-27 mapping artifact: NOT_CAPTURED.
- Effective date/revision proof: NOT_CAPTURED.
- TIA original filter/export receipt: NOT_CAPTURED.
- 11 unmatched codes: retained exactly; UNRESOLVED.
- Full HS8 QE/PC mapping: BLOCKED / NOT_AUTHORIZED.
- Peru data: PARTIAL / NOT_RANKED; six months only.
- Research action possible without user-side evidence: exhausted within available public official pages and current Library. Next required input is the original official FY2026-27 mapping workbook (or dated official notice with the exact version/effective date) and TIA-generated filter/export receipt plus original downloaded files. Preserve source URL, parameters, local extraction timestamp, original bytes and SHA-256; then rerun all-row joins against the accepted vintage.

## 7. Research invariants
₹0; official/free sources only. Fixed 63-country cohort unchanged. UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A-E and IPO-PLX V2.0 unchanged. No production integration, ranking, issuer score or stock signal.
