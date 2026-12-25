# GCR Continuation 474 — Research Verification 86, Part 3
Date: 2026-12-08
Scope: UAE-origin crude petroleum, India imports, ITC-HS 27090010.

## New work completed
1. Rechecked the existing Library for UAE/U ARAB EMTS FY2025-26 HS8 27090010 Value and Volume exports. No matching UAE pair was present. No existing data was overwritten or reinterpreted.
2. Verified the official TIA extraction route and exact selection requirements from the Department of Commerce public FAQ and dashboard:
   - Financial Year: 2025-26
   - Country: U ARAB EMTS
   - Flow: Import
   - Classification: HS8
   - Commodity: 27090010 (Petroleum Crude)
   - Measures: Value and Volume
   - Currency: USD million / INR crore as needed
   - Submit, inspect filter parameters, then download Excel/CSV; CAPTCHA is required at submit and final download.
   - TIA FAQ confirms source data is DGCIS and HS8 is India-specific classification. TIA current page says mapping files are available by year; use 2025-26 mapping file for this vintage, not the current 2026-27 mapping.
3. Verified a second official route exists: Government of India TradeStat EIDB Commodity × Country-wise Import dashboard, data availability 2017-18 to 2025-26, with HS Code, Year, Country/Region and value selection. The public web view exposes controls but does not return a query result without form submission.

## Independent context check — NOT the requested FY/HS8 dataset
WITS/UN Comtrade CY2025 India imports, HS4 2709, reports UAE-origin crude at USD 14.973bn and 26.655 MT. Against CY2025 India total HS4 2709 imports of USD 138.860bn and 262.977 MT, that is approximately 10.78% of value and 10.14% of quantity.
This is only a calendar-year HS4 cross-check. It is NOT FY2025-26, NOT HS8 27090010, and must not be substituted for the requested DGCIS/TIA country-HS8 data or combined with the Russia/Iraq FY25-26 HS8 totals.

## Issuer and market impact
No new official issuer-level procurement allocation or official NSE event-window evidence was established in this part. Reuse prior UAE issuer leads HPCL and IOC only as previously recorded leads; company-specific national HS8 allocation remains UNKNOWN. H+0/H+1/H+3/H+5 remain NOT_TESTED. No causal market impact or trade signal is authorized.

## Acceptance
- UAE exact Library file recovery: NO MATCH.
- Official TIA extraction method and required filter set: VERIFIED.
- Official TradeStat alternative route: VERIFIED.
- CY2025 HS4 external cross-check: CONTEXT ONLY.
- UAE FY2025-26 HS8 value/quantity capture: BLOCKED pending CAPTCHA-completed public extraction.
- Company-specific allocation: UNKNOWN.
- Official NSE event-window: NOT_TESTED.
- Part 3 result: PARTIAL; no UAE HS8 PASS and no market-impact conclusion.

## Next action
Complete the public TIA extraction using the exact filters above and provide the downloaded UAE Value and Volume files plus the filter-parameter screenshot/receipt. Then validate row count, 12-month coverage, units, 2025-26 mapping vintage and SHA-256 before any NSE event-window join.

No paid source, API, external contact, production changes, cohort changes or PR merge.