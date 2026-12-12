# Research Verification 106 Part-13 — Membership Evidence Reconciliation (12-Dec-2026)

## 1. Mandatory Continuity Preflight
- Re-read Part-12 Master Continuity Ledger blob `9fef75021b6917634f24324ca4d80327fedcd286`, Duplicate Work Audit blob `8f6cbd43da854df992a67030b7a25079c0130f37`, and Part-12 report blob `968aa78f8bf4239b8afdae70c2a34333d5854fa0`.
- Reused Part-12 exact-source regression result unchanged: 9/9 PASS; no rerun.
- No archive replay, ZIP/GZIP test, NSE PIT Security Master/Bhavcopy retest, broad Library search, workflow dispatch, merge or production modification.

## 2. Exact NSE source URL now exposed by the official page
- Official NSE page opened: https://www.nseindia.com/market-data/securities-available-for-trading
- The page explicitly links `List of Active Securities CM And Debt (.csv)`; the exact href is https://nsearchives.nseindia.com/content/equities/List_of_Active_Securities_CM_DEBT.csv
- Page label shows 373 KB and `Updated on: 08/12/2026`.
- This is a current 08-Dec-2026 listing, not a 20-Nov-2026 vintage. The direct link is no longer guessed; it was obtained from the official page's link target.
- A direct raw download attempt from the exact official URL failed in the available retrieval environment. No raw CSV bytes, response headers, content length, row count, schema, SHA-256 or retrieval receipt were obtained. Therefore raw acquisition remains BLOCKED.
- Do not treat the current report as historical evidence or backdate it.

## 3. Library PDF filename correction — critical
- Library search returned `20-Nov-2026_Authentic_NSE_Active-Eligible_Membership_Snapshot.pdf` (125 pages).
- Inspected its actual pages 1–3. The document heading is `List of Members registered with NSE Clearing Limited as of November 2026`; the sections are Professional Clearing Members and Clearing Members, with member names/codes and market segments.
- This is a Clearing Members register, not a list of securities, symbols, series or ISINs, and not an Active Securities CM and Debt snapshot.
- Its filename is misleading for the intended acceptance test. It is explicitly rejected as evidence for historical securities Active Membership. Preserve the file unchanged; do not rename or delete it without user instruction.
- Library exact-name search for the Active Securities CM and Debt CSV / 20-Nov report did not locate a genuine dated CSV payload or retrieval receipt. Search results also contained old conversation text recording a 09-Nov page snapshot and HTTP 400 / unsupported text/csv acquisition failure; conversation text is not original raw evidence and cannot be promoted to PASS.

## 4. Reconciliation decision
- PIT Security Master identity/schema and same-day Bhavcopy match remain prior accepted evidence; not retested.
- Part-12 PIT-DL regression tests: **REUSE_EXISTING_PASS — 9/9**.
- Official current Active Securities CM and Debt URL: **SOURCE_ROUTE_PASS** (exact link target confirmed on official NSE page).
- Current raw CSV acquisition: **BLOCKED** (direct download failed; no bytes/receipt/hash).
- 20-Nov-2026 historical Active Membership: **UNKNOWN / BLOCKED**.
- The 125-page Clearing Members PDF: **REJECTED_FOR_SECURITY_MEMBERSHIP**.
- Expected Symbols: **NOT BUILT**.
- Full-Universe Decision Ledger: **NOT BUILT**.
- No symbols, decision rows or synthetic membership were generated.

## 5. Next bounded action
1. Only attempt acquisition of the 20-Nov-2026 historical Active Securities CM and Debt report if an exact date-specific NSE archive link, official publication record or authentic original file is supplied/located.
2. Required evidence remains: dated report identity, exact request URL, final URL, publication/retrieval timestamp and receipt, original bytes, byte count, SHA-256, CSV/schema integrity, Symbol/Series/ISIN semantics.
3. If no historical artifact exists, preserve UNKNOWN/BLOCKED; do not use current 08-Dec report, the Clearing Members PDF, MII count, security master or Bhavcopy as substitutes.
4. Build Expected Symbols and one-cutoff PIT ledger only after genuine membership evidence and canonical contract acceptance.

## Invariants
₹0; free official sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps, look-ahead or unsupported PASS. No workflow dispatch, merge, or production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.