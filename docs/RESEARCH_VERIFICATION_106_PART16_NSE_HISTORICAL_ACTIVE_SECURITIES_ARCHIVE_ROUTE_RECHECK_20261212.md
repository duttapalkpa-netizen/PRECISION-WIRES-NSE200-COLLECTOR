# Research Verification 106 Part-16 — NSE Historical Active Securities Archive Route Recheck (12-Dec-2026)

## 1. Continuity and duplicate control
- Based on Part-15 commit a787d220e3fb2c4b811da397b4b7fc08be8d0ace and report blob 41fc4c926cd63df3e7dc4b6a5eba6148ff13da42.
- Part-15 records prior Duplicate Work Audit blob 8f6cbd43da854df992a67030b7a25079c0130f37, Part-14 report blob 261a5c34d5f3159bc1f39aca84b77df03348f793, and Part-12 PIT-DL regression 9/9 PASS. Reused; no regression rerun or repeated broad Library search.
- Production, prior PASS artifacts, MII/Bhavcopy evidence, and all research invariants remain unchanged.

## 2. New official archive route discovery
- Search index surfaced NSE beta archive route: https://betanseapi.nseindia.com/resources/historical-reports-capital-market-daily-monthly-archives
- Indexed page title: Daily Market Reports — Capital Market. It lists archive categories including Archives of Daily/Monthly Reports (EQ), Most Active Securities and related historical report sections.
- Direct open through the available retrieval surface returned inaccessible/internal error; no date filter result, report-specific target, direct downloadable link, or raw bytes were exposed.
- NSE All Reports indexed results show weekly reports for 20-Nov-2026, but no result identifying the required List of Active Securities CM And Debt CSV for that cutoff. Focused exact-title/date searches returned no matching result.
- Existing current Active Securities CM and Debt CSV URL remains https://nsearchives.nseindia.com/content/equities/List_of_Active_Securities_CM_DEBT.csv; its known page vintage is 08-Dec-2026 only. No repeated raw-download attempt was made.
- Dated MII files and Debt-segment securities-available reports remain distinct products and are not substitutes.

## 3. Decision
- New archive route discovery: PARTIAL (official NSE beta route identified from indexed search result).
- Archive page retrieval / date-specific target resolution: BLOCKED (direct page inaccessible).
- 20-Nov-2026 Active Securities CM and Debt raw payload: NOT FOUND in this bounded search.
- Original request/final URL receipt, publication/retrieval timestamp, raw bytes, byte count and SHA-256: NOT CAPTURED.
- Historical Active Membership: UNKNOWN / BLOCKED — NEW_EVIDENCE_REQUIRED.
- Expected Symbols: NOT BUILT.
- Full-Universe Decision Ledger: NOT BUILT.
- No symbols, synthetic cohort or decision rows generated.

## 4. Next action
- Do not repeat the same inaccessible archive route or current CSV download attempt absent a changed access path or newly supplied original file/receipt.
- Proceed only when an authentic 20-Nov-2026 NSE Active Securities CM and Debt original file or accessible official date-specific report link is available. Then verify report label, request/final URL, receipt and timestamps, original bytes/size/SHA-256, CSV integrity/schema, and Symbol/Series/ISIN.
- Build Expected Symbols and the one-cutoff Full-Universe Decision Ledger only after both historical membership and canonical wire contract pass.

## Invariants
₹0; free official sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps, look-ahead or unsupported PASS. No workflow dispatch, merge or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
