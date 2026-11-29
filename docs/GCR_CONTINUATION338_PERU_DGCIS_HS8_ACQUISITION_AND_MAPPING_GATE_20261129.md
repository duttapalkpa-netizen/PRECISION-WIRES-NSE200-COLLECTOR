# GCR Continuation 338 — Peru DGCIS FY2025-26 HS8 acquisition and mapping gate
Date: 29-Nov-2026 (Asia/Kolkata)
Country: Peru (PER)
Status: SOURCE ROUTE VERIFIED; RAW HS8 PAYLOAD NOT_CAPTURED; MAPPING FILE LOCATED BUT BYTES NOT_CAPTURED.
Scope: Research-only continuation of C337; official free sources only; no production or BOP changes.

## 1. Mandatory continuity / duplicate-prevention preflight
- Re-fetched current main-branch Master Continuity Ledger (pre-task blob ec67261ea8bfeca7966b1f1dcb9635652236fbd5), GCR Master Priority Queue (pre-task blob 0d7bd8043d24fc055d20264a0e3a2c567867010a), Historical Task Registry (pre-task blob 196c3d4bb9f479c0c5ede431577c7251dd399e35), and fixed 63-country national validation matrix (blob 6f477fe10abbd9c0bd5ff5ee192d9feab03dade0).
- Re-read C337 Peru trade-to-equity report and its exact next-action instruction.
- Reused C337 bilateral totals, FY2024-25 commodity shares, Peru cohort membership and BOP gate state; no duplicate calculation, no IMF query, no national asset-side BOP retry, no cohort rebuild.
- PER remains in fixed cohort; BOP: DATA_CAPTURED; liability numeric PASS; asset NOT_STARTED / NOT PASS; vintage PENDING; FULL_PASS=NO; aggregate NOT_AUTHORIZED.
- New task is strictly the separate FY2025-26 DGCIS HS8 monthly trade payload and mapping/vintage gate.

## 2. Official source-route verification
### MEIDB monthly trade database
- Official Department of Commerce MEIDB route: https://tradestat.commerce.gov.in/meidb/country_wise_principal_commoditywiseall_hscode_export
- Portal states data available Jan-2018 to Sep-2026; Revised Final through Mar-2026 and Final through Sep-2026; last updated 18-Nov-2026.
- Country-wise Principal Commodity-wise all HSCode report exposes Month, Year, Country, Principal Commodity, Values and Year Type selectors.
- Official TIA HS8 interface also exposes Financial Year, Month(s), Country, Import/Export, HS Type (HS2/HS4/HS6/HS8), HS Codes, Value and Volume selectors; PERU is present in its country list.
- MEIDB warns ITC HS codes may be dropped/reallocated and units may change from Apr-2026. Do not join across this boundary without a validated concordance.

### DGCIS mapping
- Official TIA Data Notes & Mappings lists DGCIS mapping files for 2021-22 through 2025-26 and states current data is classified under latest DGCIS mapping 2026-27.
- Exact 2025-26 mapping locator found: https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx
- The web retrieval surface returned only a JavaScript loading page for this XLSX; direct raw-byte download attempt failed. Therefore mapping is SOURCE_FOUND, not DATA_CAPTURED; no hash or code rows claimed.
- The portal's statement that current data uses 2026-27 mapping creates a mapping-vintage applicability question for FY2025-26. Do not assume the FY2025-26 historical mapping is what the interactive extract actually applies until verified from raw metadata or the mapping workbook.

## 3. Exact extraction specification (not yet executed)
- Financial year: FY2025-26 (Apr-2025 through Mar-2026).
- Country: PERU.
- Trade direction: EXPORT and IMPORT as separate extracts.
- HS level: HS8.
- Measures: Value and Volume as separate fields; preserve original unit for every HS8 item.
- Time grain: monthly; retain all 12 months and the portal's Year Type / vintage label for each result.
- Preserve untouched original export bytes, exact filters, page/export metadata, retrieval timestamp (Asia/Kolkata and UTC), source URL, file size and SHA-256.
- QA: 12-month coverage per direction; duplicate HS8-month keys; null/zero/negative values; currency and quantity-unit consistency; HS8 code length; mapping join completeness; totals reconciled to same-vintage official country totals without forced reconciliation to the Embassy FY26 USD10.02bn aggregate.
- If the portal imposes result-size limits, split only by month and/or documented principal-commodity partitions; record each filter and prove no missing/overlapping HS8 keys.

## 4. Acquisition outcome and blocker
- SOURCE_DISCOVERY: PASS.
- PERU filter availability: PASS (visible in official TIA filter inventory).
- HS8 selector and Value/Volume fields: PASS (visible in official TIA interface).
- FY2025-26 mapping locator: SOURCE_FOUND.
- Raw FY2025-26 Peru monthly HS8 export/import payload: NOT_CAPTURED.
- Mapping workbook raw bytes / SHA-256 / detailed code-unit rows: NOT_CAPTURED.
- FY2025-26 mapping applicability versus portal-wide 2026-27 classification: UNKNOWN.
- Issuer-level exposure and synchronized NSE confirmation: NOT_STARTED.
- No values were inferred, no synthetic rows created, no HS8 codes guessed, and no stock signal issued.

The public retrieval interface exposed the filters but did not return the post-submit result/export in this session. The XLSX mapping locator was found, but its raw bytes could not be retrieved. Do not label the dataset acquired or launch an issuer join until those artifacts exist.

## 5. Next action
1. Capture the FY2025-26 mapping workbook original bytes and SHA-256; inspect code additions/deletions/reallocations and units.
2. Execute the official TIA/MEIDB export for PERU, FY2025-26, monthly, HS8, Value and Volume, Import and Export separately; retain raw bytes and all filter metadata.
3. Reconcile HS8 coverage and source totals; only then map gold, copper, ores/minerals and other material lines to Indian issuer procurement/revenue disclosures.
4. Require issuer filing evidence and synchronized NSE price-volume/sector-relative-strength/FPI-DII confirmation before any equity transmission conclusion.

## 6. Invariants
₹0; free official sources only; no external contact; no paid API, synthetic data or guessed mapping. Fixed 63-country cohort/denominator unchanged. National BOP matrix unchanged. CORE-672 (56×12), Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, production integration or trading-rule change.

## 7. Official source references
- MEIDB country-wise principal commodity-wise all HSCode: https://tradestat.commerce.gov.in/meidb/country_wise_principal_commoditywiseall_hscode_export
- TIA portal and data notes/mapping list: https://www.trade-analytics.commerce.gov.in/public/de?pg=de
- DGCIS FY2025-26 mapping workbook locator: https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx
- DGCIS home/data dissemination notice: https://www.dgciskol.gov.in/Home.aspx
