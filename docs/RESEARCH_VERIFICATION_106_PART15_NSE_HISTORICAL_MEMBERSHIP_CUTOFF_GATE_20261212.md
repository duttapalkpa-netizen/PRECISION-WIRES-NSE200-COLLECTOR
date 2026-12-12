# Research Verification 106 Part-15 — NSE Historical Membership Cutoff Gate (12-Dec-2026)

## 1. Mandatory Continuity Preflight
- Read Part-14-updated Master Continuity Ledger blob `4971596aa4509654e33199d166aed7e0581399cf`.
- Read Duplicate Work Audit blob `8f6cbd43da854df992a67030b7a25079c0130f37`.
- Read Part-14 report blob `261a5c34d5f3159bc1f39aca84b77df03348f793`.
- Reused Part-12 exact-source PIT-DL regression 9/9 PASS; no rerun.
- Reused Part-10 MII schema/identity and Bhavcopy reconciliation evidence; no replay.
- No ZIP/GZIP test, workflow dispatch, production change, or broad repeat Library search.

## 2. Official NSE page recheck (bounded)
- Official NSE Securities Available for Trading page search result still exposes a separate `List of Active Securities CM And Debt (.csv)` with displayed size 373 KB and page update date `08/12/2026`: https://betanseapi.nseindia.com/static/market-data/securities-available-for-trading
- This is a current 08-Dec page snapshot and cannot establish 20-Nov-2026 membership.
- Opening the official NSE historical capital-market archive page returned an explicit service-unavailable / regional-access message: https://www.nseindia.in/static/resources/historical-reports-capital-market-daily-monthly-archives
- The alternate NSE beta historical archive endpoint was not accessible through the available retrieval surface. No date-specific 20-Nov Active Securities CM and Debt report or downloadable target was exposed.
- Official All Reports results expose dated daily MII Security Files for specific trading dates. These are MII security-master files, not the separate Active Securities CM and Debt membership report. Existing 20-Nov MII evidence is already accepted at its prior scope; it must not be substituted for the missing active-membership source.
- Exact current CSV href remains known from Part-13: https://nsearchives.nseindia.com/content/equities/List_of_Active_Securities_CM_DEBT.csv. No changed source or new retrieval mechanism was available; the prior direct download failure was not repeated.
- Search/open results did not yield any new 20-Nov raw payload, original bytes, receipt, timestamp, or SHA-256. No URL was guessed and no raw acquisition claimed.

## 3. Cutoff gate decision
- Mandatory Continuity Preflight: **PASS** (three controlling records read).
- Part-12 PIT-DL regression: **REUSE_EXISTING_PASS — 9/9**.
- Current Active Securities CM and Debt page route: **SOURCE_ROUTE_PASS**, current page vintage only (08-Dec-2026).
- Historical 20-Nov-2026 Active Membership: **UNKNOWN / BLOCKED — NEW_EVIDENCE_REQUIRED**.
- Original dated CSV bytes / request-final URL receipt / retrieval timestamp / SHA-256: **NOT CAPTURED**.
- Clearing Members PDF remains **REJECTED_FOR_SECURITY_MEMBERSHIP**.
- Expected Symbols: **NOT BUILT**.
- Full-Universe Decision Ledger: **NOT BUILT**.
- No symbol rows or synthetic cohort generated.

## 4. Next bounded action
- Do not repeat the same official page or raw-download attempt without a changed source or access path.
- Next progress requires one of: (a) an authentic 20-Nov-2026 NSE Active Securities CM and Debt original file/receipt supplied in Library/conversation, or (b) an accessible official NSE archive that exposes the exact dated report link and raw bytes.
- On receipt, verify exact report label, original request URL and final URL, publication/retrieval timestamp and receipt, original bytes and byte count, SHA-256, CSV integrity/schema, and Symbol/Series/ISIN fields.
- If neither evidence source becomes available, keep membership UNKNOWN/BLOCKED and do not build Expected Symbols or the Full-Universe Decision Ledger. Do not substitute MII master, Bhavcopy, clearing-members PDF, current 08-Dec list, or debt-segment approved-securities reports.
- Canonical decision-ledger wire contract remains a separate acceptance gate; build the one-cutoff ledger only after both gates pass.

## Invariants
₹0; free official sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps, look-ahead or unsupported PASS. No workflow dispatch, merge, or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.