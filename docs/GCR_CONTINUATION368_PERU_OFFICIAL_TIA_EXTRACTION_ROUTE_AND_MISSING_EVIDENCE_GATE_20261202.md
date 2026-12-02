# GCR Continuation 368 — Peru official TIA extraction route and missing-evidence gate
Date: 2026-12-02 (Asia/Kolkata)
Scope: PER Peru only; bounded continuation of the active FY2026-27 mapping-vintage / monthly HS8 acquisition gate. No cohort rebuild, no BOP work, no production change.

## 1. Mandatory continuity preflight
- Re-fetched the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, immutable Q2-2026 63-country cohort, and India Market Transmission Country Priority Layer.
- Current blob SHAs: Ledger e75893407adc223eebb4c0bff07a0d851cb1591d; Queue 5e439be8d723a176a59e6b920c6c029e826120c2; Registry 5a5b3cf95dcd053f7be8fdccd6c16a7dcfec5910; fixed cohort 31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8.
- Fixed cohort remains the immutable 63 rows; PER is present. No membership or denominator change.
- Scoped Library semantic search for Peru FY26-27 official mapping, TIA export receipts, filter evidence, FY25-26 March Export and complete monthly Import Value/Quantity. It re-surfaced the already known Apr-Sep FY26-27 raw export workbook and FY25-26 V3 workbook/mapping, not a new 2026-27 mapping, official filter receipt, missing monthly payload or extraction record. No new source bytes accepted.
- Existing C353 pair QA, C355 mapping presence audit, C363 V3 mapping QA, C365 CY HS6 comparison, C366 public mapping-page review and C367 source-metadata check are reused; no duplicate QA or unchanged arithmetic repeated.

## 2. New official extraction-route evidence
- Current Department of Commerce TIA Data Extraction page states that current data is classified using latest DGCIS 2026-27 mapping, while its visible DGCIS Mapping Files list still shows only 2021-22 through 2025-26. This does not provide the 2026-27 mapping bytes or effective-vintage file.
- TIA official FAQ specifies user-side extraction controls: FY/CY, optional months, country, Import/Export/Both, HS/PC-QE level, HS level including HS8, Value/Volume, currency; Submit and enter CAPTCHA; then download Excel or CSV. Filter Parameter can be reviewed before submission. Monthly data can be selected. The portal limits all-country/all-commodity HS8 bulk downloads above 10,000 rows.
- This is an ordinary user-side workflow, not an authorization to bypass CAPTCHA or automate restricted downloads. No credentials, CAPTCHA, paid API, or external contact used.
- Official DGCIS Foreign Trade Data Dissemination Portal advertises free PC-level access. Its Principal Commodity query form supports date range, Import/Export, currency and country filters; the visible page does not establish Peru HS8 mapping-vintage or replace the missing HS8 monthly files. Guest-user login is shown for other foreign-trade data.
- Official DGCI&S home reports finalized and PC-level data uploaded through August 2026. This is general availability, not proof of the specific Peru HS8 filter receipt or missing files.

## 3. Exact user-side TIA extraction receipt needed
Use ordinary public TIA Data Extraction dashboard; for each extraction retain:
1. Financial Year = 2025-26 or 2026-27 as applicable;
2. Months = each month individually or selected full range, including March 2026 for FY25-26 Export and full Apr-2025–Mar-2026 Import Value and Volume;
3. Country = Peru;
4. Direction = Import and Export separately;
5. Classification = HS, level 8 digit;
6. Measure = Value and Volume separately;
7. Currency = USD and INR for Value where selectable; keep source output unchanged;
8. Review Filter Parameter before Submit; enter CAPTCHA manually; download original Excel/CSV;
9. Preserve portal URL, selected filters, extraction timestamp, displayed data vintage/mapping statement, file name, original bytes and SHA-256. Do not edit source files.
For FY26-27, separately capture official 2026-27 QE/PC mapping file bytes or an authoritative effective-vintage statement plus mapping hash. Do not apply FY25-26 mapping by assumption.

## 4. Status / decision
- FY26-27 effective DGCIS mapping: NOT_CAPTURED / NOT_ACCEPTED / UNKNOWN.
- FY26-27 Peru raw Apr-Sep four-file set: C353 structural pair QA PASS reused; six-month only; provenance/filter receipt NOT_CAPTURED; HS8 PARTIAL.
- FY25-26 missing March Export and complete 12-month Import Value+Quantity payloads: NOT_CAPTURED.
- Peru issuer country-origin: Hindalco disclosed Peru as a copper sourcing country; Peru-specific supplier, shipment, tonnage, spend, share and earnings materiality UNKNOWN. Adani reported plans/negotiations are not executed shipment proof.
- Synchronized issuer/sector/FX/commodity/VIX/final FPI-DII panel: NOT_DONE pending issuer materiality gate.
- Fixed-63 four-file manifest and comparable Top-HS8 matrix: NOT_COMPUTED / NOT_CERTIFIED. No country rank, composite, stock signal or 1–5 session edge authorized.
- No source bytes or receipt arrived in this bounded search, so no upstream data task can be accepted as PASS. This is a documented acquisition gate, not a claim that the blocked data task is complete.

## 5. Next action
- Resume immediately when user-side official TIA exports / receipts or official 2026-27 mapping bytes are available in Library.
- Reuse all prior PASS work; process only new bytes, then verify row alignment, HS8 coverage, units, period and totals against the retained receipt.
- Continue issuer attribution only from official executed contract/shipment or company filings with measurable Peru-specific exposure.
- Only then build synchronized market transmission.
- ₹0; free official sources only. No external contact, CAPTCHA bypass, guessed HS8, synthetic data, unit conversion, cohort change or production changes. CORE-672 (56×12), Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.

## Sources
- TIA Data Extraction: https://trade-analytics.commerce.gov.in/public/de
- TIA official FAQ: https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf
- TIA user manual: https://trade-analytics.commerce.gov.in/public/de/quickfiles/User_manual_Public_Dashboard.pdf
- DGCIS free Principal Commodity query: https://ftddp.dgciskol.gov.in/dgcis/principalcommditysearch.html
- DGCIS Foreign Trade Data Dissemination Portal: https://ftddp.dgciskol.gov.in/dgcis/
- DGCI&S home/data availability: https://www.dgciskol.gov.in/Home.aspx
