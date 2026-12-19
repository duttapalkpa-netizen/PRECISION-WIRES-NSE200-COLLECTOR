# PRECISION-WIRES V11.3 — Research Verification 107, Part-3
**Date:** 19-Dec-2026 (Asia/Kolkata) | **Priority:** 100/100
**Task:** January 2026 Week-2 — official NSE raw session recovery
**Decision:** `PART3_OFFICIAL_NSE_REPORT_TYPES_AND_FILE_NOMENCLATURE_CONFIRMED__HISTORICAL_DOWNLOAD_HREF_NOT_EXPOSED__30_RAW_SESSIONS_NOT_ACQUIRED__BACKTEST_BLOCKED`

## 1. Mandatory continuity preflight
- Re-read main-branch Master Continuity Acceptance Ledger, Part-2 report and exact 30-session requirements manifest.
- Reused the frozen dates and the standing verified-session acquisition rule. No prior PASS task was rebuilt; no Engine A–E/CORE-672 rebuild, no archive rebuild, no production change.
- Prior Part-94 canonical archive result (198/200, coverage begins 2026-02-01) does not cover this December 2025 / January 2026 evaluation window. Part-2 merged workbook discovery lead is not promoted to original daily raw evidence.

## 2. Official NSE source discovery — evidence confirmed
1. NSE Raw Data For Research portal (https://data.nseindia.com/raw-data) says end-of-day raw datasets can be selected by dataset and year, prepared and downloaded as CSV. The accessible page representation does not show dataset option values or a date-specific download href.
2. Official NSE All Reports page (https://www.nseindia.com/all-reports) lists both “Full Bhavcopy and Security Deliverable data” and “CM-UDiFF Common Bhavcopy Final (zip)” as Capital Market report types. The accessible search-indexed page is a dynamic date/report selector, not the actual January 2026 download response.
3. Official NSE Circular NSE/CMTR/70563 dated 01-Oct-2025 states that from 13-Oct-2025 the “Bhavcopy (PR)(zip)” website report is on All Reports and the ZIP naming convention is `PRddmmyy.zip`; its member file nomenclature is revised. This establishes a report family and naming convention only. It does NOT establish the January 2026 file URL, bytes, contents or that PR ZIP is a substitute for the Full Bhavcopy + Security Deliverable / UDiFF required dataset.
4. Official NSE Circular NSE/MSD/54028 dated 11-Oct-2022 documents the old CM Common Bhavcopy name `NSE_CM_bhavcopy_ddmmyyyy.csv` on All Reports. This historical nomenclature is not treated as a current exact download URL or a substitute for the post-2024 UDiFF final report.
5. Search for exact indexed official January filenames `PR050126.zip`, `BhavCopy_NSE_CM_0_0_0_20260105_F_0000.csv.zip` and `sec_bhavdata_full_05012026.csv` produced no official search result. Opening the official dynamic All Reports page through the web reader returned inaccessible/internal error. Direct requests from the research container to www.nseindia.com failed DNS resolution before HTTP. No HTTP status or payload bytes were obtained.

## 3. Acquisition result — no false PASS
- No session-specific official download href was exposed. No guessed archive URL was constructed from filename patterns.
- No per-session request was sent; all 30 session records remain `NOT_ATTEMPTED`. Portal and route discovery were attempted at page level only.
- Raw payloads acquired in Part-3: 0/30. Verified: 0/30. Byte count / SHA-256 / DATE1 / schema / row count / duplicate keys: NOT RUN.
- Warm-up 0/20; target 0/5; forward maturity 0/5.
- The 30-session acquisition ledger is append-only and records null source URL, filename, bytes, hash and DATE1 for every unacquired date. It does not infer that a file is absent.

## 4. Current gate status
| Gate | Status |
|---|---|
| Official report types confirmed | PASS |
| Official PR ZIP naming family confirmed | PASS (nomenclature only) |
| Exact January date-specific download href | NOT EXPOSED |
| Raw daily session payloads | 0/30 |
| SHA-256 / bytes / DATE1 / schema | NOT RUN |
| PIT universe and ISIN continuity | NOT ESTABLISHED |
| Matured H+1/H+3/H+5 labels | NOT RUN |
| Fixed rolling backtest | BLOCKED / NOT RUN |

## 5. Next exact recovery action
- Obtain the actual date-selected export response or download href from the official NSE All Reports UI for each required report type/date, or from the official Raw Data For Research selector's generated CSV response.
- Only after the real href is exposed, retrieve each original file, preserve the response receipt, hash the raw bytes, inspect schema/date/rows/duplicate keys and reconcile symbol/series/ISIN.
- Do not assume `PRddmmyy.zip`, the historical legacy CM CSV name, a guessed UDiFF URL, or a merged workbook is interchangeable with the required full raw source.

## 6. Continuous improvement / invariants
- Distinguish `PORTAL_CONFIRMED`, `REPORT_FAMILY_CONFIRMED`, `DOWNLOAD_HREF_EXPOSED`, `RAW_ACQUIRED`, and `RAW_VERIFIED`; do not collapse these into one PASS.
- ₹0; official/free sources only. No paid APIs, external contact, third-party mirror acceptance, guessed URLs, synthetic rows, fabricated timestamps, guessed mappings, forward-fill, date relabelling, workflow dispatch, merge or production integration.
- Engine A–E, CORE-672 (56×12), Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
