# Research Verification 106 Part-14 — Historical Membership Archive Search (12-Dec-2026)

## 1. Mandatory Continuity Preflight
- Read Part-13-updated Master Continuity Ledger blob `29a2f81ad5fa70de0bcfc8ffea9a210d318a48e5`.
- Read Duplicate Work Audit blob `8f6cbd43da854df992a67030b7a25079c0130f37`.
- Read Part-13 report blob `4d50e5ed99feb6a993e5ff0ebaf707c89d4a9d71`.
- Reused Part-12 PIT-DL unit regression result 9/9 PASS without rerun.
- Reused PIT Security Master / Bhavcopy identity results without replay. No ZIP/GZIP replay, workflow dispatch, merge, production modification, or repeated broad membership search.

## 2. Targeted Library evidence search
- Ran a focused Library search for a 20-Nov-2026 dated NSE Active Securities CM and Debt CSV, original bytes, retrieval receipt, SHA-256, and exact report filename.
- Returned conversation records describing earlier source discovery/HTTP 400 failure and unrelated NSE data artifacts; did not return an authentic 20-Nov Active Securities CM and Debt CSV payload or a retrieval receipt.
- Previously inspected 125-page PDF named `20-Nov-2026_Authentic_NSE_Active-Eligible_Membership_Snapshot.pdf` remains rejected: its actual title is `List of Members registered with NSE Clearing Limited as of November 2026`, i.e. clearing-member register, not securities Symbol/Series/ISIN membership. No modification to that file.

## 3. Official NSE historical archive route check
- Search results identify NSE's official Historical Reports page for capital-market daily/monthly archives: https://www.nseindia.in/static/resources/historical-reports-capital-market-daily-monthly-archives
- Opening that official archive page returned `Service Temporarily Unavailable` and says the site is not accessible in the current region. Therefore no date-specific download target or historical membership report could be inspected there.
- Official NSE All Reports search results show dated daily reports and MII security files for other dates, but the indexed results do not expose a 20-Nov-2026 dated Active Securities CM and Debt file. A similarly named Securities Available for Trading item under Debt reports is not accepted as the required CM Active Securities universe; no substitution.
- Exact official current Active Securities CM and Debt href from Part-13 remains known: https://nsearchives.nseindia.com/content/equities/List_of_Active_Securities_CM_DEBT.csv. Its NSE page update date was 08-Dec-2026, not the required 20-Nov cutoff. No successful raw download, bytes, receipt, or hash is available.
- Focused web searches for the exact report/date did not return a dated 20-Nov archive item. No filename/date URL has been guessed.

## 4. Part-14 decision
- Mandatory continuity preflight: PASS (three controlling records read).
- Prior PIT-DL unit tests: REUSE_EXISTING_PASS — 9/9; not rerun.
- Current official report route: known, but current snapshot only; not cutoff-valid.
- 20-Nov-2026 historical Active Membership evidence: **NEW_EVIDENCE_REQUIRED / UNKNOWN / BLOCKED**.
- Raw file bytes / retrieval receipt / SHA-256: **NOT CAPTURED**.
- Clearing Members PDF: **REJECTED_FOR_SECURITY_MEMBERSHIP**.
- Expected Symbols: **NOT BUILT**.
- Full-Universe Decision Ledger: **NOT BUILT**.
- No security symbols or decision rows were generated.

## 5. Next bounded action
1. Continue only if a genuine date-specific 20-Nov-2026 NSE Active Securities CM and Debt archive link or original NSE file/receipt is newly supplied or exposed by an accessible official archive.
2. Required evidence: exact report label; request and final URL; publication/retrieval timestamp and receipt; original bytes and byte count; SHA-256; CSV integrity/schema; Symbol, Series and ISIN semantics.
3. If unavailable, preserve UNKNOWN/BLOCKED. Do not use the current 08-Dec page, Clearing Members register, MII row count, security master, Bhavcopy or Debt-segment report as substitutes.
4. Create Expected Symbols and the one-cutoff PIT ledger only after authentic dated membership evidence and canonical contract acceptance.

## Invariants
₹0; free official sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps, look-ahead or unsupported PASS. No workflow dispatch, merge, or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.