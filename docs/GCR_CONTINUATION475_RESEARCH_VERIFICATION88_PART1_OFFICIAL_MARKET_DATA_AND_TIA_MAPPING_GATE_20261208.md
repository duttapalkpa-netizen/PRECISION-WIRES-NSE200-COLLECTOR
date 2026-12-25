# GCR Continuation 475 — Research Verification 88, Part 1
Date: 2026-12-08
Scope: Resume C474 Part 4's single next action. Trade → Commodity → Indian Listed Company → Stock Market Impact.
Status: PARTIAL — official daily FX control values newly surfaced; NSE security/index payloads and DGCIS mapping bytes remain uncaptured.

## Reused / skipped
- Reused C474 Parts 1–4 and the verified UAE FY2025-26 HS8 27090010 Value–Quantity row-level reconciliation. No repeat of UAE monthly pairing, 05–26 Oct market data, Brent H+0–H+5 or secondary price calculations.
- Event H+0 remains 26-Oct-2026; H+1 27-Oct; H+2 28-Oct; H+3 29-Oct; H+4 30-Oct; H+5 02-Nov. 03-Nov is H+6, not H+5.

## Official daily FX control — newly verified
The official NSE India page “RBI Reference Rates Statistics” reports daily “Reference rate-FBIL” values. Values shown for the required event window:
| Date | USD/INR (₹ per USD) | Change vs 26-Oct |
|---|---:|---:|
| 26-Oct-2026 | 95.1549 | baseline |
| 27-Oct-2026 | 95.1623 | +0.0078% |
| 28-Oct-2026 | 95.2278 | +0.0766% |
| 29-Oct-2026 | 95.3688 | +0.2248% |
| 30-Oct-2026 | 95.2492 | +0.0991% |
| 02-Nov-2026 | 94.8755 | -0.2936% |
- Source page: https://www.nseindia.in/report-detail/rbi-reference-rate-statistics
- This is an NSE-published Reference rate-FBIL display, not a downloaded RBI archive workbook. Daily values are available on the page, but the CSV bytes, extraction timestamp and SHA-256 were not retained in this task. Therefore the FX value lookup is source-visible/verified, while raw-file custody is NOT_CAPTURED.
- 26-Oct to 02-Nov change calculated from displayed values: -0.2936%. No causal interpretation.

## NSE security/index acquisition — still blocked
- NSE All Reports page confirms CM-UDiFF Common Bhavcopy Final (ZIP) is the current report; legacy CM Bhavcopy CSV is discontinued from 08-Jul-2024.
- Documented archive filename pattern remains: `https://nsearchives.nseindia.com/content/cm/BhavCopy_NSE_CM_0_0_0_YYYYMMDD_F_0000.csv.zip`.
- Direct access to the 27-Oct archive through the current web retrieval path returned an internal access error; no official ZIP bytes, CSV rows or SHA-256 were captured. Required sessions 27, 28, 29, 30-Oct and 02-Nov remain NOT_CAPTURED.
- NSE Indices official Historical Data page exposes NIFTY ENERGY and date-range CSV export controls, but the required NIFTY ENERGY and NIFTY 50 OHLC export for 26-Oct–02-Nov could not be submitted/downloaded here. Both index payloads remain NOT_CAPTURED.
- Secondary prices from C474 Part 4 remain diagnostic only and are not promoted.

## TIA / DGCIS mapping evidence — route verified, receipt and bytes missing
- Official Department of Commerce TIA Data Extraction page visibly provides FY2025-26, country U ARAB EMTS, Import/Export, HS2/4/6/8, Value/Volume, currency and HS selection controls.
- TIA page explicitly states current data are classified using latest DGCIS 2026-27 mapping and lists separate DGCIS mapping files by vintage, including 2025-26. The direct official link resolves to `https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx`.
- TIA user manual/FAQ states customized extraction requires selecting filters, Submit, CAPTCHA, then Excel/CSV download. The portal's public user manual identifies DGCIS as the primary source and HS8 as India-specific classification.
- The official 2025-26 mapping URL was opened, but the workbook bytes could not be downloaded in this session. No workbook SHA-256 or mapping row-level validation is claimed.
- No TIA CAPTCHA-completed export receipt/screenshot, exact extraction timestamp/timezone, or filter receipt was captured. Existing UAE Value/Quantity workbook hashes and 12-month reconciliation remain unchanged; acquisition provenance stays PARTIAL/UNKNOWN.

## Acceptance
| Gate | Status |
|---|---|
| Reuse C474 UAE HS8 row-level Value–Quantity QA | PASS — reused, not repeated |
| Event-session alignment H+1/H+3/H+5 | VERIFIED |
| Daily USD/INR values visible on official NSE Reference rate-FBIL page | SOURCE-LOOKUP VERIFIED |
| FX raw CSV bytes + extraction metadata + SHA-256 | NOT_CAPTURED |
| NSE UDiFF event-window ZIPs + rows + hashes | NOT_CAPTURED / BLOCKED |
| NIFTY ENERGY and NIFTY 50 event-window OHLC + hashes | NOT_CAPTURED |
| FY2025-26 DGCIS mapping route/link | VERIFIED |
| FY2025-26 mapping workbook bytes/hash/row QA | NOT_CAPTURED |
| TIA extraction receipt/CAPTCHA proof/timezone | NOT_CAPTURED |
| Official H+1/H+3/H+5 stock and market-adjusted returns | NOT_TESTED |
| Event-caused stock impact | UNKNOWN |

Overall Part 1: PARTIAL, NOT PASS. No causal attribution, stock signal, or trading recommendation.

## Next single action
Obtain the raw official NSE UDiFF CM ZIPs for 27, 28, 29, 30-Oct and 02-Nov; NIFTY ENERGY and NIFTY 50 OHLC for 26-Oct–02-Nov; preserve the displayed official NSE Reference rate-FBIL rows as a CSV export with extraction metadata/hash; retrieve the official DGCIS FY2025-26 QE/PC/HS mapping workbook and TIA CAPTCHA-completed filter/export receipt with timestamp and timezone. Then validate raw bytes, date continuity, symbol/series, units and hashes before computing BPCL/IOC/HPCL H+1/H+3/H+5 market-adjusted returns. Do not repeat UAE HS8 or 05–26 Oct work.

## Constraints
₹0; free official sources only; no paid APIs/subscriptions; no external contact; no synthetic data or inferred timestamps; no issuer HS8 imputation; fixed-63 cohort unchanged; Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged; no PR merge or production integration. UNKNOWN is neither PASS nor FAIL.
