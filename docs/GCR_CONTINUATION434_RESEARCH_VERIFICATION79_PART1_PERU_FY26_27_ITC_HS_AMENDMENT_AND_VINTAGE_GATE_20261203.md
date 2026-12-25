# GCR Continuation 434 — Research Verification 79 Part 1
## Peru FY2026-27 ITC(HS) amendment and source-vintage gate
Date: 2026-12-03

### Scope and reuse
- Reused C429-C433, the existing Peru NANDINA 10D→8D crosswalk, FY2025-26 V2/V3 mapped QA, existing market-impact matrix, and the four Library FY2026-27 Apr-Sep India↔Peru HS8 workbooks.
- No prior PASS QA was rerun; no duplicate Library hits were treated as new source bytes.
- The four FY2026-27 workbooks are India-side bilateral HS8 extracts for Peru: Import Value, Import Quantity, Export Value and Export Quantity, each covering April-September 2026. They are not Peru-reporter national 10-digit tariff files and do not establish an official mapping-vintage receipt.

### New official-source findings
1. Department of Commerce TIA public portal states current trade data are classified using the latest DGCIS mapping of FY2026-27. Its public mapping-file list, however, displays years only through FY2025-26. Therefore the portal establishes the current classification context, but the actual FY2026-27 mapping file, version identifier, effective date and dated code-change concordance were not retrieved.
2. DGFT Notification No. 24/2026-27 dated 22-Jul-2026 amends ITC(HS) 2022 Schedule-I (Import Policy) in sync with Finance Act 2026 and states immediate effect. It includes insertions/deletions/amendments/splits/mergers and description changes.
3. DGFT Notification No. 26/2026-27 dated 27-Jul-2026 amends ITC(HS) 2022 Schedule-II (Export Policy) in sync with Finance Act 2026, also with immediate effect, including code and description changes.
4. The official TIA FAQ/manual confirms HS8 extraction and downloadable CSV/XLSX capability. No Peru-specific TIA extraction was submitted in this bounded task; hence no filter receipt, query ID, authenticated export timestamp/timezone or original download hash was generated.

### Data and gate assessment
- FY2026-27 Apr-Sep four-measure Library files: FOUND / REUSED; source receipt and mapping vintage: NOT_CAPTURED.
- FY2026-27 India ITC(HS) amendment evidence: FOUND (two DGFT notifications); code-by-code impact against Peru bilateral HS8 files: NOT_YET_AUDITED.
- FY2026-27 DGCIS mapping file/effective-date concordance: NOT_FOUND in public mapping list; portal statement alone is insufficient for vintage certification.
- India ITCHS8 ↔ Peru NANDINA8/10D official concordance: NOT_FOUND / NOT_CERTIFIED.
- FY2025-26 missing March Export and complete 12-month monthly Import Value/Quantity payloads: STILL_OPEN.
- FY2025-26 Peru market-impact and issuer bridge are not upgraded by the FY2026-27 portal statement or policy notifications.

### Decision
- C434 bounded official amendment/vintage audit: COMPLETED.
- India-side FY2026-27 tariff-policy amendment evidence: FOUND.
- FY2026-27 DGCIS mapping-vintage acceptance: BLOCKED / NOT_CERTIFIED.
- Parent Peru task: BLOCKED / NOT_ACCEPTED.
- Fixed-63 comparable matrix, 40/25/20/10/5 score, country rank, issuer materiality and synchronized NSE response remain NOT_COMPUTED / UNKNOWN. No stock signal.
- No country switch; Peru remains active highest-priority queue item. Next eligible work: compare the two DGFT annexures against only the Peru bilateral HS8 code keys to identify potentially affected codes, then obtain the official DGCIS FY2026-27 mapping file/effective date and a genuine TIA export receipt. Do not promote diagnostic overlaps to a concordance PASS.
- ₹0; fixed-63 cohort unchanged; production selector, RANKING_SCORE, +1 PRESSURE_FADE and UNKNOWN semantics unchanged.

### Official references
- TIA Data Extraction / Data Notes & Mappings: https://trade-analytics.commerce.gov.in/public/de
- TIA FAQ: https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf
- DGFT Notification 24/2026-27: https://egazette.gov.in/WriteReadData/2026/274921.pdf
- DGFT Notification 26/2026-27: https://apeda.gov.in/sites/default/files/dgft_notifications/26_2026_27_Notification.pdf
