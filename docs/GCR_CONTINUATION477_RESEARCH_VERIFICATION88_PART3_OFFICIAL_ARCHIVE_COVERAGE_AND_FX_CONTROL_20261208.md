# GCR Continuation 477 — Research Verification 88, Part 3
Date: 2026-12-08
Scope: Continue C476 Part 2's official NSE UDiFF/index and daily FX data acquisition gate.
Status: PARTIAL — exact official archive inventory and daily FX control rows verified from NSE's public page; raw market files and SHA-256 remain uncaptured.

## Reused / skipped
- Reused event window: H+0 26-Oct-2026; H+1 27-Oct; H+2 28-Oct; H+3 29-Oct; H+4 30-Oct; H+5 02-Nov. 03-Nov is H+6.
- Did not repeat UAE FY2025-26 HS8 27090010 reconciliation, 05–26 Oct security panel, Brent H+0–H+5, C475 FX page lookup, or C476 source-format audit.

## 1. NSE All Reports — exact dated inventory now visible
Official NSE All Reports search result dated 02-Nov-2026 identifies report sections for 02-Nov, 30-Oct and 29-Oct.
- 30-Oct-2026:
  - CM-UDiFF Common Bhavcopy Final ZIP: `BhavCopy_NSE_CM_0_0_0_20261030_F_0000.csv.zip`, displayed size 198.56 KB.
  - Full Bhavcopy and Security Deliverable data: `sec_bhavdata_full_30102026.csv`, displayed size 386.65 KB.
  - Bhavcopy File (DAT): `FCM_INTRM_BC30102026.DAT`, displayed size 693.35 KB.
  - Index Daily Snapshot: `ind_close_all_30102026.csv`, displayed size 15.96 KB.
- 29-Oct-2026:
  - CM-UDiFF Common Bhavcopy Final ZIP: `BhavCopy_NSE_CM_0_0_0_20261029_F_0000.csv.zip`, displayed size 201.62 KB.
  - Full Bhavcopy and Security Deliverable data: `sec_bhavdata_full_29102026.csv`, displayed size 389.48 KB.
  - Bhavcopy File (DAT): `FCM_INTRM_BC29102026.DAT`, displayed size 704.02 KB.
  - Index Daily Snapshot: `ind_close_all_29102026.csv`, displayed size 15.84 KB.
- 02-Nov-2026 section is present, but the search-rendered excerpt shows only VaR, price-band and SME band files; it does not expose a UDiFF/full bhavcopy/index snapshot filename. Do not infer that the files do not exist; mark them NOT_VISIBLE_IN_EXCERPT until the official date selector is inspected.
- 27-Oct and 28-Oct exact dated inventory not exposed by the current search-rendered page excerpt.
- NSE official page identifies legacy CM Bhavcopy CSV and Common Bhavcopy CSV as discontinued since 08-Jul-2024; do not substitute those formats.

## 2. Official daily USD/INR control — source page now covers full window
NSE India “RBI Reference Rates Statistics” source page displays Data for Reference rate-FBIL from 15-10-2026 to 15-11-2026, including the full event window:
| Date | 1 USD (INR) | Change vs H+0 |
|---|---:|---:|
| 26-Oct-2026 (H+0) | 95.1549 | 0.0000% |
| 27-Oct-2026 (H+1) | 95.1623 | +0.0078% |
| 28-Oct-2026 (H+2) | 95.2278 | +0.0766% |
| 29-Oct-2026 (H+3) | 95.3688 | +0.2248% |
| 30-Oct-2026 (H+4) | 95.2492 | +0.0991% |
| 02-Nov-2026 (H+5) | 94.8755 | -0.2936% |
- The NSE page exposes “Download (.csv)” and displays Trade Date, USD, GBP, EURO and JPY columns.
- Raw CSV download, extraction timestamp/timezone and SHA-256 were not captured. Status is source-page rows verified; raw-file custody NOT_CAPTURED. These are FBIL reference rates displayed by NSE, not an independently acquired RBI archive file.

## 3. Index archive route — official source
- NSE All Reports identifies daily index snapshot CSVs for 29-Oct and 30-Oct. These snapshots are all-index daily close reports, not independently selected NIFTY ENERGY/NIFTY50 OHLC.
- NSE Indices Historical Data page lists NIFTY ENERGY in the official index catalogue and provides index selection, date-range inputs, Submit and CSV format table. NIFTY ENERGY is the official index name on that page; the page also exposes NIFTY 50 in the index list.
- No selected 26-Oct–02-Nov index CSV response or raw bytes were retrieved. Index OHLC remains NOT_CAPTURED.

## 4. Retrieval attempts and limitations
- Opened the exact official NSE archive URLs for the 29-Oct and 30-Oct UDiFF ZIPs and the 30-Oct index snapshot URL. The web retrieval service returned “Internal Error / URL not accessible”.
- Attempted direct container downloads of the exact official 30-Oct UDiFF ZIP, 30-Oct Full Bhavcopy CSV, 30-Oct index snapshot CSV and DGCIS FY2025-26 mapping workbook. All downloads failed in this session; no local files were created and no SHA-256 can be claimed.
- No bypass, scraping, broad crawling, non-official substitute, or paid source used.

## 5. Acceptance
| Gate | Status |
|---|---|
| Exact official NSE UDiFF filename and listed size for 29-Oct/30-Oct | SOURCE INVENTORY VERIFIED |
| Exact official Full Bhavcopy filenames and sizes for 29-Oct/30-Oct | SOURCE INVENTORY VERIFIED |
| Exact official index Daily Snapshot filenames for 29-Oct/30-Oct | SOURCE INVENTORY VERIFIED |
| 27-Oct/28-Oct/02-Nov exact UDiFF inventory | NOT_VISIBLE_IN_EXCERPT |
| Raw UDiFF bytes + ZIP member/DATE1/symbol/series QA + SHA-256 | NOT_CAPTURED |
| Raw Full Bhavcopy bytes + symbol/date QA + SHA-256 | NOT_CAPTURED |
| Index snapshot/index OHLC bytes + SHA-256 | NOT_CAPTURED |
| Daily USD/INR values for all six sessions | SOURCE-PAGE VERIFIED |
| USD/INR CSV bytes + extraction metadata + SHA-256 | NOT_CAPTURED |
| DGCIS FY2025-26 mapping bytes/hash/row QA | NOT_CAPTURED |
| TIA CAPTCHA filter receipt/timezone | NOT_CAPTURED |
| Official BPCL/IOC/HPCL H+1/H+3/H+5 market-adjusted returns | NOT_TESTED |
| Causal stock-market impact | UNKNOWN |

Overall Part 3: PARTIAL / NOT PASS. No causal attribution or trading signal.

## Next single action
Use an authorized interactive browser/session to select each date in the official NSE All Reports archive and download the actual UDiFF ZIP plus Full Bhavcopy/Security Deliverable CSV for 27, 28, 29, 30-Oct and 02-Nov; download the NSE Indices 26-Oct–02-Nov daily snapshot/selected NIFTY ENERGY and NIFTY50 CSV; use the visible NSE Reference rate-FBIL Download (.csv) control; and retrieve DGCIS FY2025-26 mapping/TIA export receipt. Preserve each original file, URL, visible file size, extraction time/timezone and SHA-256. Then validate DATE1, symbol/series, session continuity and index/date alignment before any H+1/H+3/H+5 return calculation. Do not repeat prior PASS work.

## Constraints
₹0; official/free sources only; no paid APIs/subscriptions; no external contact; no automated broad crawling or rate-limit bypass; no synthetic data, fabricated timestamps, HS8 issuer imputation or proxy promotion; fixed-63 cohort unchanged; Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged; no PR merge or production integration. UNKNOWN is neither PASS nor FAIL.
