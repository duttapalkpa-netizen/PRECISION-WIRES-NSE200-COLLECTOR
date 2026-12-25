# GCR Continuation 366 — DGCIS 2026-27 mapping-vintage gate and official data availability
Date: 2026-12-02 (Asia/Kolkata)
Scope: Official Government of India portal and notification review for Peru's FY2026-27 HS8 mapping acceptance. Research-only.

## Official-source findings
1. Department of Commerce TIA Data Extraction page states: "Current data classified as per latest DGCIS mapping of 2026-27." Its visible DGCIS mapping-file links enumerate 2021-22, 2022-23, 2023-24, 2024-25 and 2025-26; no downloadable 2026-27 mapping file is listed on the reviewed public page.
   Source: https://trade-analytics.commerce.gov.in/public/de
2. The Government of India's TRADESTAT country-wise export page reports data available Jan 2018 to Sep 2026, revised final through Mar 2026 and final through Sep 2026; last updated 18-Nov-2026.
   Source: https://tradestat.commerce.gov.in/meidb/country_wise_export
3. Official Gazette / DGFT Notification No. 24/2026-27 dated 22-Jul-2026 amended ITC(HS) 2022 Schedule-I (Import Policy) in sync with Finance Act 2026, including codes inserted/deleted/amended/split/merged, effective immediately.
   Source: https://egazette.gov.in/WriteReadData/2026/274921.pdf
4. DGFT Notification No. 26/2026-27 dated 27-Jul-2026 similarly amended Schedule-II (Export Policy), with code changes, effective immediately.
   Source: https://apeda.gov.in/sites/default/files/dgft_notifications/26_2026_27_Notification.pdf

## Gate conclusion
- The FY2025-26 QE/PC HS mapping workbook in Library is not evidence of the effective FY2026-27 DGCIS mapping. Do not carry forward the FY25-26 mapping or prefix/restore HS digits into FY26-27 without official mapping/version evidence.
- Official TIA portal says its current data is classified under DGCIS 2026-27, but the reviewed public page does not expose a 2026-27 downloadable mapping file among the visible links. DGFT policy-schedule amendments corroborate that 2026 classification/policy codes changed, but they are not a substitute for the DGCIS trade-statistical QE/PC mapping.
- Thus FY2026-27 mapping-vintage acceptance remains NOT_ACCEPTED / UNKNOWN. Existing Apr-Sep FY26-27 value/quantity pairs remain usable only as source snapshots with their original codes, descriptions, units and months preserved; they are not yet validated for HS8 commodity-group comparison.
- TRADESTAT final availability through Sep 2026 means the source period exists at portal level, but it does not prove the user's exact Peru filters, extraction receipt, row completeness or monthly pair integrity.

## Required evidence to close
- Official DGCIS 2026-27 QE/PC mapping workbook or a verifiable portal export showing mapping vintage and effective date.
- Source-side filter/export receipt for Peru, direction, FY, months, HS level and value/quantity selection; retrieval timestamp and file hash.
- Reconcile the exact 6-month value and quantity source pairs against row keys and units without changing raw files.
- Obtain FY2025-26 missing monthly periods and official filter receipt separately; do not substitute CY2025 or FY2026-27.

## Controls
No fabricated mapping, guessed HS8, fuzzy joins, silent code normalization, unit conversion, synthetic values, issuer inference or production integration. No country ranking or 63-country composite until common-vintage comparable coverage is certified. ₹0 spend; free official sources only; no external contact. Fixed 63-country cohort and denominator unchanged; UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
