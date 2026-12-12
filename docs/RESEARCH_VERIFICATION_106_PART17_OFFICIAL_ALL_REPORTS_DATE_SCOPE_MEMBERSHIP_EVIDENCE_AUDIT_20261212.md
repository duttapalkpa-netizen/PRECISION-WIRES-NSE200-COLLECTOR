# Research Verification 106 Part-17 — Official NSE All Reports Date-Scope & Membership Evidence Audit (12-Dec-2026)

## 1. Mandatory Continuity Preflight
- Master Continuity Ledger read from Part-16 branch; blob SHA 6b814ffcace5abfd75cc927c9e6f522ca58035c9.
- Part-16 report read; blob SHA 9e991b975b8dea9a5153653cb0ef89b5fbc64e43.
- Duplicate Work Audit D-01–D-06 read from commit 260e0f85bbc956202c4d29bcbe40aabecc3e4f9e; blob SHA 8f6cbd43da854df992a67030b7a25079c0130f37.
- Reused Part-12 PIT-DL regression 9/9 PASS, PIT Security Master/Bhavcopy identity PASS and prior cutoff/source-route evidence. No rerun, archive replay, workflow dispatch, production edit or broad repeated Library search.
- D-01 guard enforced: this is a bounded review of a newly surfaced official All Reports page and its date-scope behavior, not another generic Library filename sweep.

## 2. New official NSE All Reports inspection
- Opened official NSE All Reports page: https://www.nseindia.in/all-reports . The page has separate Current Reports and Historical Reports navigation and a Capital Market daily report catalog. The catalog explicitly lists `CM - MII - Security File (.gz) (NSE Listed securities)` and separately `CM - MII - Security File (.gz) (NSE Listed and BSE Exclusive securities)`; these are daily MII security-file products, not the `List of Active Securities CM And Debt (.csv)` product.
- The same page exposes an `Archives of Daily Reports` date selector and a separate `Archives of Daily / Monthly Reports (Indices)` section. The page text does not expose a selectable 20-Nov-2026 Active Securities CM and Debt item, its report-specific direct URL, or a retrieval receipt. The indexed historical snapshot for 20-Nov-2026 that was returned in search is a Weekly Reports section with SLB report controls; it does not identify the requested CM Active Securities CM and Debt CSV.
- The official Securities Available for Trading page continues to list `List of Active Securities CM And Debt (.csv)` as 373 KB and explicitly says `Updated on: 08/12/2026`. This is current-vintage evidence only, not a 20-Nov-2026 snapshot.
- Official NSE Circular NSE/MSD/60315 describes daily website dissemination of the CM MII Security File using filename pattern `NSE_CM_security_ddmmyyyy.csv.gz` under All Reports. That circular establishes MII file distribution, not that MII equals the separate Active Securities CM and Debt report. Existing MII evidence remains scoped to identity/schema and cannot be promoted to Active Membership.
- Web sources reviewed: official All Reports page https://www.nseindia.in/all-reports ; official current Securities Available for Trading page https://betanseapi.nseindia.com/static/market-data/securities-available-for-trading ; NSE Circular NSE/MSD/60315 PDF https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf .

## 3. Targeted Library evidence check
- Exact Library search for `NSE_CM_security_20112026.csv.gz` and 20-Nov Active Securities CM and Debt original CSV/receipt did not return the requested Active Securities CM and Debt raw payload or receipt in the inspected search scope.
- Search results did surface the official MII dissemination circular, prior MII crosswalk artifacts and older MII payload evidence; none is the required Active Securities CM and Debt historical source. No file was materialized, re-hashed or re-tested.
- No new authentic original 20-Nov Active Securities CM and Debt file, report-specific URL, request/final URL receipt, publication/retrieval timestamp, byte count or SHA-256 was found.

## 4. Part-17 decision
- Mandatory Continuity Preflight: PASS (Ledger, Part-16 report, and Duplicate Work Audit read back).
- Official All Reports route review: PASS (page and product labels inspected).
- Date-specific 20-Nov Active Securities CM and Debt report resolution: BLOCKED / NOT EXPOSED by the retrieved page evidence.
- Current 08-Dec-2026 Active Securities CM and Debt listing: SOURCE_CONFIRMED_CURRENT_VINTAGE_ONLY; NOT VALID for 20-Nov cutoff.
- 20-Nov-2026 historical Active Membership: UNKNOWN / BLOCKED — NEW_EVIDENCE_REQUIRED.
- Original dated bytes, exact request/final URL receipt, publication/retrieval timestamp, byte count and SHA-256: NOT CAPTURED.
- Expected Symbols: NOT BUILT. Full-Universe Decision Ledger: NOT BUILT. No symbol or decision rows generated.

## 5. Next action
- Do not repeat the same general All Reports or Library search. Continue only if a new exact source is provided: (a) an NSE date-filter result for 20-Nov-2026 whose report label is explicitly `List of Active Securities CM And Debt`, including a verifiable direct link and receipt, or (b) the original NSE CSV and its source/retrieval receipt.
- Upon receipt, verify original bytes and size, SHA-256, exact report label, request/final URL, publication/retrieval timestamps, CSV parse/integrity, Symbol/Series/ISIN coverage, and active-membership semantics. MII, Bhavcopy, clearing-member register, debt approved securities, and current-vintage list remain non-substitutes.
- Build Expected Symbols and the one-cutoff Full-Universe Decision Ledger only after historical membership evidence and the canonical decision-ledger wire contract both pass.

## Invariants
₹0; free official sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps, look-ahead or unsupported PASS. No workflow dispatch, merge or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.
