# GCR Continuation 476 — Research Verification 88, Part 2
Date: 2026-12-08
Scope: Advance C475's official market-data acquisition gate by validating current NSE dissemination and index-source routes.
Status: PARTIAL — current official report selectors and a 2026 dissemination change verified; no event-window raw data downloaded or hashed.

## Reused / skipped
- Reused C474/C475 event definition and session map: H+0 26-Oct-2026; H+1 27-Oct; H+2 28-Oct; H+3 29-Oct; H+4 30-Oct; H+5 02-Nov. No re-download/recalculation of UAE HS8, 05–26 Oct prices, Brent H+0–H+5 or the C475 daily FX page values.

## 1. Corrected NSE dissemination facts
- Current official NSE All Reports page visibly lists both “CM-UDiFF Common Bhavcopy Final (zip)” and “Bhavcopy File (DAT)”; it explicitly marks legacy CM Bhavcopy CSV/Common Bhavcopy CSV discontinued from 08-Jul-2024. Current page also retains the old report labels as discontinued, not as a valid current CSV route.
- NSE Circular NSE/MSD/74764 dated 18-Jun-2026 says the website Bhavcopy File (.DAT) will be made available via Extranet from July 2026 onward, using CM file name pattern FCM_INTRM_BCDDMYYYY.DAT and path /cmftp/common/bhavcopy. It further says the Extranet .MS/.MD reports and associated broadcasts will be discontinued effective 12-Oct-2026; other existing modes/formats remain unchanged.
- Consequence: do not use old .MS/.MD filenames or legacy CSV route for Oct/Nov 2026. The old UDiFF ZIP filename template previously documented is not independently confirmed by the current page text; treat it as an unverified candidate, not a captured archive route. Current official UI exposes the UDiFF ZIP selector; exact date-to-download URL still requires a date selection through the official page.
- Sources: https://www.nseindia.com/all-reports ; https://nsearchives.nseindia.com/content/circulars/MSD74764.pdf

## 2. Index source route
- NSE Historical Index Data page provides an Index selector, Custom date range control and Download (.csv) option. It is a valid official UI route for index history, but static page text does not expose the selected-index response or downloaded CSV bytes.
- NSE Indices Advanced Charting page lists both NIFTY 50 and NIFTY ENERGY as supported indices and exposes Historical mode/date controls. The NIFTY ENERGY indexogram factsheet dated 30-Oct-2026 is a dated official contextual document, but its chart is not a substitute for daily OHLC rows.
- Sources: https://www.nseindia.com/reports-indices-historical-index-data ; https://www.niftyindices.com/market-data ; https://niftyindices.com/Factsheet/ind_nifty_energy.pdf

## 3. Acquisition outcome
| Data group | Current route status | Raw event-window bytes/hash |
|---|---|---|
| NSE CM-UDiFF ZIP | Current UI selector verified; exact dated download URL unresolved | NOT_CAPTURED |
| NSE CM Bhavcopy DAT | New current dissemination mode documented; extranet access route, not a freely accessible dated archive export | NOT_CAPTURED |
| Legacy CM CSV / .MS / .MD | Discontinued; reject for Oct/Nov 2026 | NOT_APPLICABLE |
| NIFTY ENERGY + NIFTY50 | Official custom-range CSV UI verified | NOT_CAPTURED |
| Daily USD/INR | C475 source-visible Reference rate-FBIL values retained in report; no raw export | VALUES_ONLY |
| DGCIS FY2025-26 mapping | Link known; workbook bytes/hash not captured | NOT_CAPTURED |
| TIA filter/export receipt | CAPTCHA-completed receipt/timezone absent | NOT_CAPTURED |

## 4. Acceptance
- Current NSE dissemination mode distinction: VERIFIED.
- Legacy format exclusion for target period: VERIFIED.
- Current UDiFF dated raw ZIP retrieval: NOT_CAPTURED.
- NIFTY ENERGY/NIFTY50 raw daily CSV: NOT_CAPTURED.
- Official daily FX raw CSV and SHA-256: NOT_CAPTURED.
- DGCIS mapping bytes and TIA extraction receipt: NOT_CAPTURED.
- BPCL/IOC/HPCL official H+1/H+3/H+5 market-adjusted returns: NOT_TESTED.
- Causal stock-market impact: UNKNOWN.
Overall Part 2: PARTIAL / NOT PASS. No signal.

## Next single action
Use the current official NSE All Reports date selector for CM-UDiFF Common Bhavcopy Final (ZIP) for 27, 28, 29, 30-Oct and 02-Nov 2026, and the official NSE Historical Index Data custom-range selector for NIFTY ENERGY and NIFTY 50 for 26-Oct–02-Nov. Retain the actual downloaded filenames, source URLs, extraction time/timezone and SHA-256; validate ZIP contents and DATE1/symbol/series before any return calculation. In the same controlled acquisition batch, export the daily Reference rate-FBIL rows and retrieve the DGCIS FY2025-26 mapping/TIA receipt. Do not use discontinued CSV/.MS/.MD formats, old guessed ZIP URLs, secondary prices or any automated broad NSE archive crawl.

## Constraints
₹0; free official sources only; no paid APIs/subscriptions; no external contact; no automated broad crawling; no synthetic data, fabricated timestamps, HS8 issuer imputation or proxy promotion; fixed-63 cohort unchanged; Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged; no PR merge or production integration. UNKNOWN is neither PASS nor FAIL.
