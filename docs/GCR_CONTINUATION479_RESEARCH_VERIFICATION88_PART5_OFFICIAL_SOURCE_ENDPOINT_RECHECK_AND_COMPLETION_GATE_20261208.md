# GCR Continuation 479 — Research Verification 88, Part 5
Date: 2026-12-08
Scope: Re-open the exact GCR C478 blocker and independently recheck the official NSE, NSE Indices and RBI source endpoints before determining whether the commodity-to-company market-impact study can be closed.
Status: PARTIAL / NOT PASS. Official endpoint controls reconfirmed; raw historical market payloads, DGCIS mapping bytes and TIA receipt still not captured. GCR cannot be marked complete.

## Reused / skipped
- Reused C474–C478 event definition and all previously recorded UAE HS8, Brent and FBIL page calculations. No duplicate re-calculation of these PASS/source-page observations.
- Event H+0 26-Oct-2026; H+1 27-Oct; H+2 28-Oct; H+3 29-Oct; H+4 30-Oct; H+5 02-Nov.

## 1. Official NSE endpoint recheck
- Current NSE All Reports official endpoint is https://www.nse.in/all-reports-derivatives and the equities report tab is linked from the All Reports page.
- The current page exposes report category controls, historical report/date inputs, and the current CM-UDiFF Common Bhavcopy Final (ZIP) report category. It explicitly marks legacy CM Bhavcopy CSV/Common Bhavcopy CSV discontinued w.e.f. 08-Jul-2024. (Web inspection lines 130–162, 185–227.)
- The current crawl/search index is populated with late-November 2026 reports, not the requested five October/November dates. It does not expose the target five-date selected file rows or download hrefs through the readable page output. The prior C477 exact inventory for 29/30-Oct remains source-inventory evidence only; it is not a downloaded payload.
- Official NSE Circular NSE/MSD/74764 dated 18-Jun-2026 confirms CM .DAT dissemination path /cmftp/common/bhavcopy and the format changes; no access to Extranet is assumed.

## 2. Official NSE Indices endpoint recheck
- Official NSE Indices Historical Data page: https://www.niftyindices.com/reports/historical-data
- The page's index catalogue explicitly lists NIFTY ENERGY (catalogue item) and NIFTY 50; the historical form has Index Type, Sub-Index Type, Index selector, From/To date inputs and Submit, followed by CSV-format OHLC output table.
- This verifies a supported official route, not a completed query. The requested 26-Oct–02-Nov selected index response and its downloadable CSV bytes are still absent. The NIFTY ENERGY index factsheet or non-official historical charts are not substitutes for official daily OHLC.
- No NIFTY Energy/NIFTY50 event-window raw file, extraction timestamp or SHA-256 was created.

## 3. Official RBI endpoint recheck
- RBI Reference Rate Archive: https://www.rbi.org.in/scripts/ReferenceRateArchive.aspx
- Official archive form supports All/USD/GBP/EUR/JPY/AED/IDR/RUB, From Date and To Date, and Download to Excel. This is the appropriate official route for the daily exchange-rate file rather than treating a page-displayed NSE/FBIL row as raw RBI export.
- Form controls were visible but no submitted date-range result or Excel bytes were retrieved. C475/C477/C478 displayed FBIL values remain page-source observations/calculations only; raw RBI Excel + extraction metadata + SHA-256 remain NOT_CAPTURED.

## 4. Company and commodity link — causal limit
- The existing UAE HS8 27090010 Value–Quantity reconciliation is a country-level import/export trade dataset. It does not identify which Indian listed refiner bought each cargo or the importer-level quantity/value for BPCL, IOC or HPCL.
- A national UAE crude-import series cannot be allocated to the three companies without a primary issuer/customs/port/cargo disclosure. No company-specific procurement attribution or causal stock-price effect is established by this event window.
- Brent benchmark movement and FX movement are contextual covariates, not the actual landed price paid by any one refinery.

## 5. Completion matrix
| Required proof | Status |
|---|---|
| UAE HS8 27090010 row-level Value–Quantity reconciliation from prior verified work | REUSED / PASS (no repeat) |
| Brent H+0–H+5 source observations from prior verified work | REUSED / PASS (no repeat) |
| FBIL page values and H+1/H+3/H+5 cross-control calculations | SOURCE-PAGE VERIFIED / CALCULATED |
| RBI Reference Rate Archive raw Excel + metadata + SHA-256 | NOT_CAPTURED |
| NSE CM UDiFF raw files for 27/28/29/30-Oct and 02-Nov | NOT_CAPTURED |
| NSE Full Bhavcopy/security-deliverable raw files for those sessions | NOT_CAPTURED |
| Official NIFTY ENERGY + NIFTY50 OHLC CSV 26-Oct–02-Nov | NOT_CAPTURED |
| DGCIS FY2025-26 mapping workbook bytes/hash/row QA | NOT_CAPTURED |
| TIA CAPTCHA-completed filter/export receipt + timestamp/timezone | NOT_CAPTURED |
| Company-specific UAE crude procurement proof for BPCL/IOC/HPCL | NOT_CAPTURED |
| Official security H+1/H+3/H+5 returns and market-adjusted returns | NOT_TESTED |
| Event-caused impact on BPCL/IOC/HPCL | UNKNOWN |

## 6. Why GCR cannot be closed
The core chain requires verified company-specific linkage and official synchronized stock/index raw data. Neither is available in the inspected sources. Completing a numerical stock-impact report with secondary prices, guessed archive links, issuer HS8 imputation, or inferred procurement would violate the project's source and evidence rules. Therefore no completion/causal PASS is defensible.

## Next single action
A user-authorized interactive browser session is required to submit the historical NSE date selector, NSE Indices custom-range form and RBI Reference Rate Archive date form; a user-completed TIA CAPTCHA export is also required. Acquire the five-session UDiFF and Full Bhavcopy files, 26-Oct–02-Nov NIFTY ENERGY/NIFTY50 CSV, RBI Excel and DGCIS FY2025-26 mapping/TIA receipt; preserve original bytes, exact URLs, filenames, visible extraction time/timezone and SHA-256. Then validate date/symbol/series/index joins and search primary issuer disclosures for actual UAE crude cargo/procurement linkage before computing market-adjusted returns.

## Constraints
₹0; official/free sources only; no paid APIs/subscriptions; no external contact; no automated broad crawling or rate-limit/access-control bypass; no synthetic data, fabricated timestamps, issuer HS8 imputation or proxy promotion; fixed-63 cohort unchanged; Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged; no PR merge or production integration. UNKNOWN is neither PASS nor FAIL.
