# Part-30 — NSE Official Single-Date EOD Retrieval Route & Permission Boundary
Date: 2026-12-16 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR

## 1. Mandatory continuity preflight
- Re-read GitHub Master Continuity Ledger header/invariants and latest Part-29 report, append, evidence registry and gate result.
- Reused prior Run 45027842316 / Artifact 14757294944; ZIP 31,126,264 bytes; SHA-256 `212a84103f2a9f47681865c7e165fe0247001b02d9563a5cef578636fb0b1898`; 200 manifest entries from 2026-02-16 to 2026-11-20. No duplicate raw archive verification.
- Library search for the exact two expected filenames did not surface either raw CSV. Existing Library calendar is NIFTY50 index-observation reconciliation, not the security EOD file.

## 2. New official-policy finding
NSE's official "Data List Under The NSE Data Sharing Policy For Research And Analysis" distinguishes:
- First Basket research data: historical reports; daily/monthly Capital Market reports including Bhavcopy archives, accessed through NSE All Reports.
- First Basket — Voluminous data (>2GB; Chargeable): Historical End of Day datasets, e.g. Bhavcopy information including security and trade details.

This distinction matters: a single date-selected daily report via the official All Reports page is not the same product as a >2GB bulk historical EOD package. However, the policy list does not guarantee that a particular historic date is currently available, nor does it authorize automated systematic harvesting.

Official policy PDF: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf
Official report UI: https://www.nseindia.com/all-reports#cr_equity_archives

## 3. Official manual retrieval route identified
Use the NSE All Reports page, Capital Market archives section, report label **"Full Bhavcopy and Security Deliverable data"**, and select one date at a time:
- 01-Feb-2026
- 08-Nov-2026

Save the original downloaded bytes without opening/resaving in spreadsheet software. Preserve the exact filename, original download receipt/URL if displayed, file size and SHA-256. Upload the two original files here or into the project Library so they can be checked against Part-28's DATE1 guard and manifest policy.

The direct historical URL pattern `/products/content/sec_bhavdata_full_DDMMYYYY.csv` was found in a third-party code reference only. It is NOT treated as an official verified retrieval contract. Direct web retrieval of the two constructed URLs was inaccessible; no source bytes were returned. Do not rely on a guessed URL.

## 4. Terms / access boundary
The current NSE Terms of Use search result (updated 15-Dec-2026) prohibits systematic or automated data collection (including scraping, data mining, extraction and harvesting) and restricts copying/storage of NSE content without prior written permission, subject to the stated downloadable-content wording. Accordingly:
- No automated download, batch scrape, repeated endpoint probing or bulk historical EOD acquisition was performed.
- No external contact or permission request was made.
- The research-only next step is limited to the user manually selecting and downloading these two individual reports through NSE's official report UI, subject to the UI's current download conditions. If the UI requires a licence, permission, or paid product, stop and keep the files BLOCKED; do not bypass it.
- This is not legal advice or a definitive legal interpretation of the NSE terms.

## 5. Evidence status
- Official source route: IDENTIFIED.
- Specific date availability in NSE UI: NOT VERIFIED by this retrieval channel.
- 01-Feb-2026 security EOD bytes + SHA-256: NOT RETRIEVED.
- 08-Nov-2026 security EOD bytes + SHA-256: NOT RETRIEVED.
- Part-28 DATE1 guard: reused; not rerun without new bytes.
- 200-session semantic acceptance / production acceptance: NOT ACCEPTED.

## Decision
**OFFICIAL_SINGLE_DATE_REPORT_ROUTE_IDENTIFIED__RAW_BYTES_PENDING_MANUAL_USER_DOWNLOAD**

No new NSE download; no paid API; no workflow dispatch; no production changes; no Engine A–E, selector, ranking, or CORE-672 changes; no synthetic rows or forward-fill; ₹0.
