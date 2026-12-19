# Research Verification 106 — Part-89 Next-Step Official NSE Retrieval Path Audit
Date: 2026-12-19 (Asia/Kolkata)
Branch: audit/part89-jan2026-nse-acquisition-attempt

## Continuity and reuse
- Reused the Part-89 ledger, Part-33 200-session research-only manifest, and existing collector/nse_download.py; no old Engine A-E/CORE-672 work or archive rebuild.
- Existing collector already implements official NSE retrieval paths: Full Bhavcopy + Security Deliverable at nsearchives.nseindia.com/products/content/sec_bhavdata_full_{DDMMYYYY}.csv and archives.nseindia.com equivalent; CM-UDiFF ZIP at nsearchives.nseindia.com/content/cm/BhavCopy_NSE_CM_0_0_0_{YYYYMMDD}_F_0000.csv.zip. It validates schema/date and preserves missing delivery as blank where not supplied.

## Fresh official-source verification
- NSE Raw Data for Research page is indexed and describes EOD raw datasets downloadable as CSV after choosing dataset and year (2026 visible). Source: https://data.nseindia.com/raw-data
- NSE All Reports official page lists Full Bhavcopy and Security Deliverable data and CM-UDiFF Common Bhavcopy Final ZIP; legacy CM Bhavcopy and CM Common Bhavcopy are marked discontinued from 08-Jul-2024. Source: https://betanseapi.nseindia.com/all-reports
- NSE circular MSD74764 (18-Jun-2026) states CM Bhavcopy File (DAT) is accessible via /all-reports and Extranet path /cmftp/common/bhavcopy from phased July 2026 rollout; it does not establish historical Jan-2026 CSV availability.
- NSE circular CMTR70563 (01-Oct-2025) documents PRddmmyy.zip historical press-file naming and /all-reports path.
- NSE's research policy material identifies historical reports, daily archives, and security-wise price-volume as research data categories. However, its research initiative page says some research datasets require an application and are restricted to academic/non-commercial use; not assumed accessible or free for this project without eligibility/terms review.

## Exact retrieval attempts
- Web retrieval of official direct URLs for 2026-01-02 Full Bhavcopy at both nsearchives and archives hosts returned inaccessible/Internal Error.
- Web retrieval of official CM-UDiFF ZIP URL for 2026-01-02 returned inaccessible/Internal Error.
- Previous runtime HTTP attempt to the nsearchives Full Bhavcopy URL failed DNS resolution.
- No file bytes obtained in this step. No SHA-256, schema, DATE1, row-count or duplicate QA can be claimed.
- January target dates 01, 02, 05, 06, 07 remain candidates only; no assertion they were all actual sessions.

## Result and decision
Official source path audit: PASS (sources and collector-supported endpoints identified).
Raw file acquisition: BLOCKED (0 bytes retrieved).
January 2026 Week-1 backtest: BLOCKED / NOT RUN.
Prior 20 December 2025 sessions, PIT universe/security master, ISIN continuity and forward H+1/H+3/H+5 labels: NOT ESTABLISHED.
No backtest metrics; performance UNKNOWN, not strategy FAIL.

## Next valid path
Use NSE Raw Data for Research interactive dataset/year export if its download control exposes the relevant public dataset without application, paid access or prohibited terms. Otherwise use NSE All Reports historical daily archives to retrieve individual dates. Capture original download bytes, URL, retrieval time, filename and embedded trade date before QA. Do not use the NSE research application/email route without explicit user approval because it entails external contact.

## Invariants
₹0, official/free only; no synthetic rows, fabricated timestamps, guessed mappings, proxy substitutions, external contact, workflow dispatch, merge or production change. Engine A-E, CORE-672, selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. UNKNOWN is neither PASS nor FAIL.
Decision: PART89_OFFICIAL_NSE_SOURCE_PATH_AUDIT_PASS__JAN2026_W1_RAW_ACQUISITION_BLOCKED__BACKTEST_NOT_RUN.
