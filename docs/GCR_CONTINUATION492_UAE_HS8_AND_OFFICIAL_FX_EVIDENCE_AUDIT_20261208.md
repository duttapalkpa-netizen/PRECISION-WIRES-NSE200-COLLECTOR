# GCR Continuation 492 — UAE HS8 and Official FX Evidence Audit
Date: 2026-12-08 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Scope: bounded verification of retained UAE FY2025-26 import workbooks, TIA extraction-receipt provenance, and official USD/INR event-window FX evidence. Research-only; no production changes.

## 1. Preflight / reuse
- Reopened the Master Continuity Ledger through C491 and the C485–C490 evidence chain.
- Reused the four UAE FY2025-26 workbooks already in Library; no re-upload or fresh trade extraction.
- `/GCR/DGCIS_DATA (1)-(4).csv` remain Peru-country files, not UAE TIA extraction receipts.
- Reused existing NSE/index/event-window work. No workflow dispatch, PR merge, or production integration.

## 2. UAE import workbook integrity and structure
Source files (original bytes materialized from Library):
- `United_Arab_Emirates_Import_Value_INR_USD_FY2025-26.xlsx`: 634,473 bytes; SHA-256 `12a16d9bb3bf17d41bccddb1e57d12c8eb443407e1fd119a1218d86f5fe84d4e`.
- `United_Arab_Emirates_Import_Quantity_FY2025-26.xlsx`: 385,095 bytes; SHA-256 `09268b10928422b7642dd523d3071ca776a3f35ee80e34dd6374e97497e50487`.

Independent workbook parse:
- Both sheets contain 4,133 data rows (excluding header), same HS Code sequence and same row order.
- 4,025 rows have exactly eight numeric HS digits; no duplicate HS Code in either file.
- Country label in both files: `U ARAB EMTS`.
- Value workbook contains monthly INR and USD columns; quantity workbook contains monthly quantity and explicit unit.
- All 12 month columns pair by the same HS8 row key; no row remapping or issuer allocation was applied.

## 3. HS 27090010 — Petroleum Crude national aggregate
The UAE import value/quantity row for HS 27090010 reconciles across all 12 FY2025-26 months:
- USD value: 15,117,320,080
- INR value: 1,332,314,210,054
- Quantity: 27,316,298,328 KGS

Monthly paired output is retained in `data/gcr/GCR_C492_UAE_HS27090010_MONTHLY_VALUE_QUANTITY_AUDIT_20261208.csv`.
CSV SHA-256: `1da19cc74bc5ab4b2cf6e1b7dbb382a6729933b7f3b2880ba7c9db36e1bd896d`.

Boundary: this is an India-reported national UAE-origin HS8 aggregate, not an importer-level bill of entry, not a named Indian company's purchase, and not proof of any specific cargo or stock impact.

## 4. TIA extraction receipt / source provenance
Official TIA public dashboard manual describes Data Extraction filters including Financial Year, Month, Country, Import/Export, HS8, Value/Volume, plus Submit/Reset and CSV/Excel export controls. Official TIA FAQ says customized granular HS8 data can be viewed and exported from Data Extraction; the TIA portal's public page reports data availability through September 2026 at time of review.

Evidence links:
- TIA portal: https://trade-analytics.commerce.gov.in/public/de
- TIA User Manual, Data Extraction page: https://trade-analytics.commerce.gov.in/public/de/quickfiles/User_manual_Public_Dashboard.pdf#page=22
- TIA FAQ: https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf#page=5

But the Library contains no UAE-specific user-side filter receipt, CAPTCHA/session completion receipt, extraction timestamp, request/filter payload, or raw export manifest. The four UAE workbooks are retained data, but the portal-side receipt and original retrieval provenance cannot be reconstructed from those files alone. Status: UAE HS8 dataset content PASS at workbook-level; TIA receipt/provenance NOT_CAPTURED / NOT_ACCEPTED.

## 5. Official USD/INR FX evidence
- RBI's Reference Rate Archive page exposes currency and date selectors plus an Excel download control: https://www.rbi.org.in/Scripts/ReferenceRateArchive.aspx
- RBI states that FBIL took over computation/publication of USD/INR, EUR/INR, GBP/INR and JPY/INR reference rates from 10-Jul-2018; therefore post-2018 event-window USD/INR reference rates must be attributed to FBIL, not described as RBI-computed rates.
- FBIL official November-2026 newsletter reports monthly-average USD/INR reference rates: Jun-2026 94.9695; Jul-2026 95.8210; Aug-2026 95.4741. Source: https://www.fbil.org.in/uploads/Newsletter_for_the_month_of_November_2026_1_53864e1ec6.pdf#page=13
- Those three official monthly averages are a useful coarse control only. They are not daily observations, do not provide event-day FX values or publication timestamps, and cannot replace raw daily FBIL files.
- Previously retained official FBIL raw JSON covers October only; no June/July/August daily raw FBIL payload with retrieval metadata and SHA-256 was found in the searched evidence. RBI daily interbank USD/INR OHLC table identity and raw export also remain unverified. RBI reference fixing, FBIL reference rate, and interbank OHLC remain distinct fields.

Status: Official monthly reference-rate context DISCOVERED; daily event-window FX raw payload NOT_CAPTURED; daily FX control NOT_TESTED. No proxy or community mirror promoted.

## 6. Acceptance matrix
| Gate | Status | Boundary |
|---|---|---|
| UAE Import Value/Quantity workbook row alignment | PASS | 4,133 rows, exact sequence |
| Strict HS8 coverage | PASS | 4,025/4,133 rows |
| HS 27090010 monthly Value–Quantity | PASS | 12/12 months; national aggregate only |
| TIA UAE filter/extraction receipt | NOT_CAPTURED | No receipt/session/filter payload |
| TIA original export retrieval metadata/hash | PARTIAL | Retained workbook bytes hashed; portal receipt absent |
| FBIL Jun–Aug 2026 monthly averages | OFFICIAL MONTHLY CONTEXT PASS | Not daily event controls |
| FBIL Jun/Jul/Aug daily raw payload | NOT_CAPTURED | October-only raw JSON retained |
| RBI interbank OHLC official table/export | UNKNOWN | No verified table identity/raw file |
| UAE issuer-specific procurement from HS8 | UNKNOWN | Country aggregate cannot be allocated to issuer |
| Causal stock impact | UNKNOWN | No causal claim admitted |

Overall GCR remains `PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE`.

## 7. Next action
Do not repeat the UAE workbook audit. The next admissible step is to obtain (through the user's own normal TIA portal session) the UAE Data Extraction receipt/filter summary and original export provenance, or to place an already-existing receipt/export in Library. For FX, obtain official daily FBIL reference-rate raw bytes for 11-Jun, 29-Jul and 13-Aug 2026 with retrieval metadata; keep daily reference rates separate from interbank OHLC. Do not bypass CAPTCHA, automate a protected session, contact external parties, pay for data, or substitute monthly averages/mirrors for daily observations.

## 8. Invariants
₹0 spend; free official sources only; no external contact; no fabricated rows/timestamps; no HS8-to-issuer imputation; no unsupported source promotion; UNKNOWN is neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, PR merge or production integration.