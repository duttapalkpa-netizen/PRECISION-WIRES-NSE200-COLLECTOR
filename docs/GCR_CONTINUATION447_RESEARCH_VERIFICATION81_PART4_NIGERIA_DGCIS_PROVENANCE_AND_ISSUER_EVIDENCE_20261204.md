# Research Verification 81 — Part 4 / GCR Continuation 447
## Nigeria DGCIS provenance gate, residual analysis and listed-issuer evidence extension
Date: 2026-12-04 (Asia/Kolkata)
Country: Nigeria (NGA) | Fixed cohort: 63 | Status: PARTIAL / NOT_FULLY_ACCEPTED | Spend: ₹0

## 1. Mandatory continuity preflight
Re-fetched the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and fixed-63 inventory. Reused the C446 report and the Library Nigeria Import/Export Value/Quantity workbooks. Existing Import pair PASS 373/373 and corrected Export pair PASS 4,965/4,965 were not rerun. C362 erroneous Export 996-row/USD541.144m record remains superseded by C446.

## 2. Official DGCIS/TIA provenance findings
Official Department of Commerce TIA materials establish the following:
- The public Data Extraction flow requires selection of Financial/Calendar Year, optional months, partner country, Export/Import/Both, HS or QE/PC classification, HS level 2/4/6/8, Value/Volume, state (optional), currency, submit, CAPTCHA, then CSV/XLSX download. The filter parameters can be reviewed before submission. The audit did not obtain a Nigeria-specific extraction receipt, downloaded portal file, filter snapshot, or download timestamp; no receipt is fabricated.
- TIA Data Notes state that Indian imports/exports include re-imports/re-exports; unspecified-country transactions include invalid/unspecified origin/consignment/destination records and qualifying re-imports/re-exports; current portal data are classified using the latest DGCIS 2026-27 mapping. The page lists historical mapping files only through 2025-26. Consequently the current portal classification vintage cannot be assumed to match the Library workbook vintage.
- TIA defines FY YTD as April through the latest month available (the partner-country card's FY2025-26 YTD label is not a full-year assertion). Current public portal cards display Nigeria about USD3.13bn exports and USD5.9bn imports, rounded and labelled FY2025-26 YTD.
- The Department's older EIDB TradeStat interface and newer MEIDB interface expose different data periods/refresh states: EIDB FY data list 2017-18 to 2025-26 and last updated 07-Aug-2026; MEIDB monthly data Jan-2018 to Sep-2026, revised-final through Mar-2026 and final through Sep-2026, last updated 18-Nov-2026. They are not interchangeable without recording exact interface, period, status and extraction filters.
- Result: official source methodology and known mapping/period boundaries are now documented; the Nigeria-specific extraction receipt and exact FY25-26 source mapping vintage remain UNKNOWN / NOT_CAPTURED. No DGCIS contact was made and no restricted or login-only data was sought.

## 3. Export residual — quantified, not force-reconciled
C446 Library Value-file totals remain:
- Imports from Nigeria: USD5,895.839771m.
- Exports to Nigeria: USD3,131.822070m.
- Combined: USD9,027.661841m.
High Commission of India Abuja's FY2025-26 table states exports USD3,132.34m, imports USD5,895.84m and total USD9,028.18m.
- Import residual (HCI less Library): USD0.000229m.
- Export residual: USD0.517930m (USD517,930), approximately 0.0165% of HCI's published export figure.
- Combined residual: USD0.518159m.
The TIA Nigeria card is rounded to USD3.13bn / USD5.9bn and explicitly YTD; it cannot explain or validate the USD517,930 difference. Neither rounding nor a specific HS mapping, re-export, re-import, timing, revision or coverage cause is proven. Do not adjust the workbook or allocate the residual to any product/company.

## 4. Listed-issuer evidence extension
### UFlex Limited (NSE: UFLEX)
The FY2025-26 Annual Report provides stronger operating evidence than simple country presence:
- Nigeria Packaging Films manufacturing capacity: 45,000 MTPA.
- Flex Films Africa Private Limited, Nigeria, is identified as a 100%-owned step-down subsidiary.
- Subsidiary statement (year ended 31-Mar-2026) reports turnover INR60,863.91 lakh and PAT INR8,142.78 lakh; the same row reports foreign-currency turnover NGN89,112.60 million and PAT NGN11,922.08 million.
This verifies an operating Nigeria manufacturing and financial channel for UFlex. It does not prove India-to-Nigeria export shipments, national HS8 allocation, or which trade lines are imported/exported by the subsidiary. Do not equate subsidiary turnover with the bilateral export total.

### Bajaj Auto (NSE: BAJAJ-AUTO)
Official Nigeria product catalogue and FY2025-26 annual report record a Nigeria distributor qualifying for BAL TPM Excellence Award. This supports active distributor/product-country presence, not a quantified shipment or FY26 sales allocation.

### TVS Motor (NSE: TVSMOTOR)
Current official Nigeria catalogue lists HLX motorcycles and King/Kargo three-wheelers and retains service/genuine-parts pages. The 13-Sep-2022 management discussion said dispatches to Nigeria had practically stopped while distributor stock was liquidated. Current catalogue/service pages do not establish that FY25-26 exports resumed or quantify dispatches. Current volume remains UNKNOWN.

### IndianOil (NSE: IOC)
High Commission reports historical NNPC–IndianOil G2G term supply contract and cargo non-nomination as a reason for reduced oil purchases in 2024-25. This is a historical channel, not FY25-26 cargo nomination or IOC share of HS27090010.

No public source located in this bounded check gives issuer-specific FY2025-26 Nigeria export dispatch quantity/value or exact customs HS8 line allocation for these companies. UFlex has audited country subsidiary financials and local capacity, but not bilateral shipment attribution. Bajaj has distributor evidence; TVS current product/service channel with a historic dispatch-pause caveat; IOC historical contract only. Exact issuer-to-HS8 mapping remains UNKNOWN.

## 5. GCR disposition and next priority
Nigeria remains a high-materiality Tier-0 research case: crude petroleum + LNG were ~89.55% of Library import Value-file total; bilateral FY25-26 Library total ~USD9.028bn, near the High Commission's published USD9.02818bn total.
- Pair gates: Import PASS 373/373 (inherited); Export PASS 4,965/4,965 (C446 correction).
- HS8 coverage: Import 357/373; Export 4,788/4,965 — PARTIAL.
- Official aggregate cross-check: near-match; period/vintage receipt unresolved.
- Export residual USD0.517930m: OPEN / UNEXPLAINED.
- UFlex country operations/financials: VERIFIED; exact HS8 shipment attribution UNKNOWN.
- Bajaj channel: VERIFIED, exact sales/shipments UNKNOWN.
- TVS channel: catalogue/service presence; current dispatch UNKNOWN.
- IOC channel: historical contract only; current cargo attribution UNKNOWN.
- Market panel, normalized 40/25/20/10/5 score, country rank, GCR composite, 1–5 session predictive edge and stock signal: UNKNOWN / NOT PRODUCED.
- FULL_PASS=NO.

Bounded Nigeria public issuer search is complete for this pass. Do not keep repeating the same generic searches. Preserve residual and receipt as UNKNOWN unless a new official extract or company filing becomes available. The next candidate for the separate trade-to-issuer research lane is Tanzania (TZA): existing C415 pair-QA PASS and four country workbooks are already recorded, with prior analysis showing ~USD9.023bn bilateral Value-file total and substantial fuel-product exports. Reuse C415; do not rerun pairing QA. The next Tanzania task, if selected, is a narrowly bounded public issuer/petroleum exporter attribution check under the 40/25/20/10/5 research-priority policy, not a new country pair audit. This provisional next-candidate selection is not a weighted score or a production rank.

## 6. Protected invariants
₹0; free official/public sources only; no paid APIs/subscriptions, external contact, confidential customs data, legal-restricted data, fabricated receipt/timestamp, HS padding, fuzzy mapping, forced residual reconciliation or issuer attribution. Fixed 63-country cohort/denominator unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN neither PASS nor FAIL. No workflow dispatch, merge or production integration.

## Sources
- Department of Commerce TIA public Data Extraction FAQ: https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf
- Department of Commerce TIA public user manual: https://trade-analytics.commerce.gov.in/public/de/quickfiles/User_manual_Public_Dashboard.pdf
- TIA public portal / Data Notes & Mappings: https://trade-analytics.commerce.gov.in/public/de
- TIA Trade Watch Country: https://trade-analytics.commerce.gov.in/public/country
- Department of Commerce TradeStat EIDB / MEIDB: https://tradestat.commerce.gov.in/eidb/country_wise_export and https://tradestat.commerce.gov.in/meidb/country_wise_export
- High Commission of India, Abuja — India-Nigeria Bilateral Economic & Commercial Relations: https://www.hciabuja.gov.in/page/india-nigeria-bilateral-economic-commercial-relations/
- UFlex FY2025-26 Annual Report: https://beta.uflexltd.com/media/pdf/financials/annual-reports/UFLEX-AR-2025-26.pdf
- Bajaj Auto FY2025-26 Annual Report: https://investors.bajajauto.com/ar26/wp-content/uploads/2026/06/Bajaj-Auto-Annual-Report-2025-26-1.pdf
- TVS Motor Nigeria products: https://www.tvsmotor.com/en/ng/our-products
- TVS Motor management discussion, 13-Sep-2022: https://www.tvsmotor.com/-/media/89eede0275954900b9f7e2ebc129c354.ashx
