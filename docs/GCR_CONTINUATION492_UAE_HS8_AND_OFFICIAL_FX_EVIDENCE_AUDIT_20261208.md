# GCR Continuation 492 — UAE HS8 and Official FX Evidence Audit
Date: 2026-12-08 (Asia/Kolkata)

## Preflight
Reopened Master Continuity Ledger through C491. Reused existing UAE FY2025-26 workbooks; no repeated trade extraction. Existing C485–C490 event outputs and C491 robustness audit remain unchanged. No workflow dispatch, PR merge or production integration.

## UAE import workbook integrity
- Import Value workbook: 4,133 data rows, 634,473 bytes; SHA-256 12a16d9bb3bf17d41bccddb1e57d12c8eb443407e1fd119a1218d86f5fe84d4e.
- Import Quantity workbook: 4,133 data rows, 385,095 bytes; SHA-256 09268b10928422b7642dd523d3071ca776a3f35ee80e34dd6374e97497e50487.
- Same HS Code sequence/order; 4,025 strict 8-digit codes; zero duplicate HS Codes in either workbook.
- Country label: U ARAB EMTS. All 12 monthly Value/Quantity columns align by row/HS code.

## HS 27090010 — Petroleum Crude
Annual FY2025-26 UAE-origin national aggregate: USD 15,117,320,080; INR 1,332,314,210,054; quantity 27,316,298,328 KGS. Monthly pair retained in data/gcr/GCR_C492_UAE_HS27090010_MONTHLY_VALUE_QUANTITY_AUDIT_20261208.csv; SHA-256 1da19cc74bc5ab4b2cf6e1b7dbb382a6729933b7f3b2880ba7c9db36e1bd896d. Boundary: national trade aggregate only; not importer-level BOE, not company-specific purchase, and not evidence of a specific cargo or stock impact.

## TIA extraction receipt
Official TIA Data Extraction manual documents filters for Financial Year, Month, Country, Import/Export, HS8 and Value/Volume, plus CSV/Excel export. TIA FAQ confirms granular HS8 extraction is supported. Sources:
- https://trade-analytics.commerce.gov.in/public/de/quickfiles/User_manual_Public_Dashboard.pdf#page=22
- https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf#page=5
- https://trade-analytics.commerce.gov.in/public/de
Library /GCR contains four DGCIS_DATA CSVs that are Peru datasets, not UAE receipts. No UAE user-side filter receipt, CAPTCHA/session completion receipt, extraction timestamp, filter payload or original export manifest was found. Retained workbooks are verified at workbook-level; TIA receipt/provenance remains NOT_CAPTURED / NOT_ACCEPTED.

## Official USD/INR evidence
- RBI Reference Rate Archive page provides currency/date selectors and an Excel control: https://www.rbi.org.in/Scripts/ReferenceRateArchive.aspx
- RBI states FBIL took over computation/publication of USD/INR, EUR/INR, GBP/INR and JPY/INR reference rates from 10-Jul-2018: https://www.rbi.org.in/scripts/bs_viewcontent.aspx?Id=624
- FBIL official November-2026 newsletter gives monthly-average USD/INR rates: Jun-2026 94.9695; Jul-2026 95.8210; Aug-2026 95.4741: https://www.fbil.org.in/uploads/Newsletter_for_the_month_of_November_2026_1_53864e1ec6.pdf#page=13
These are monthly averages only, not daily event observations or timestamped raw data. Previously retained official FBIL raw JSON is October-only. June/July/August daily FBIL raw payload was not found. RBI interbank OHLC table identity/raw export remains unverified. Reference fixing and interbank OHLC remain separate.

## Acceptance
| Gate | Result |
|---|---|
| UAE import value/quantity row alignment | PASS |
| Strict HS8 coverage | PASS — 4,025/4,133 |
| HS27090010 monthly Value/Quantity | PASS — 12/12 |
| UAE TIA extraction receipt | NOT_CAPTURED |
| TIA original retrieval metadata | PARTIAL |
| FBIL Jun–Aug monthly average context | OFFICIAL MONTHLY CONTEXT PASS |
| FBIL daily raw event-window payload | NOT_CAPTURED |
| RBI interbank OHLC official table/export | UNKNOWN |
| UAE issuer-specific procurement from HS8 | UNKNOWN |
| Causal stock impact | UNKNOWN |

Overall GCR: PARTIAL / NOT_ACCEPTED / NOT_100_PERCENT_COMPLETE.

## Next action
Do not repeat the UAE workbook audit. Obtain the TIA receipt/filter summary and original export provenance from the user's normal TIA portal session or existing Library artifact. Obtain official daily FBIL reference-rate raw bytes for 11-Jun, 29-Jul and 13-Aug 2026 with retrieval metadata; do not use monthly averages or mirrors as daily substitutes. Do not bypass CAPTCHA, automate protected sessions, contact external parties or pay for data.

₹0; official/free sources only; no fabricated data/timestamps; no HS8 issuer imputation; UNKNOWN neither PASS nor FAIL. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
