# Research Verification 106 Part-11 — NSE Membership Source Provenance Gate (12-Dec-2026)

## 1. Mandatory continuity preflight
- Reused the current Master Continuity Ledger, the 11-Dec Duplicate Work Audit & Continuity Reconciliation, RV104 Part-4 PIT recovery and active-universe gate reports, RV121 corrected 20-Nov PIT Security Master report, and RV106 Parts 1–5.
- No ZIP/GZIP replay, prior parser/schema/Bhavcopy retest, duplicate broad membership search, adapter regression rerun, NSE acquisition, workflow dispatch, or production change.
- Preserved prior PIT Security Master and same-date Bhavcopy identity PASS values exactly.

## 2. Reused Part-10 evidence (not retested)
- Archive: `/PRECISION-WIRES/Reports-Archives/Reports-Archives-Multiple-20112026.zip`; 13,617,588 bytes; SHA-256 `941f5c46fc6d6c9c505a152a747bb025134f789265893cfa86e52ef332f32d59`.
- Embedded `NSE_CM_security_20112026.csv.gz`: 1,564,844 bytes; GZIP integrity PASS; 48,153 rows × 120 columns.
- Required identity fields present; Symbol, Series and ISIN nonblank; zero duplicate Symbol+Series keys.
- MII classification reported in Part-10: 12,752 Normal-Market eligible records, including 3,915 EQ records. These are MII field-based eligibility counts, not an independently proven historical Active Membership universe.
- Same-date 20-Nov Bhavcopy identity match: 3,742/3,742 on FinInstrmId, ISIN, TckrSymb and SctySrs.
- Standalone 38,495-row GZIP copies remain rejected as mismatches; do not substitute them.
- Part-10 outcome remains PARTIAL_NOT_ACCEPTED because original NSE direct download URL, final payload URL and auditable retrieval receipt are not established. Existing report/QA/ledger commits from Part-10 are preserved; no claim of new verification.

## 3. Official NSE source-route discovery
- Canonical NSE page: https://www.nseindia.com/market-data/securities-available-for-trading
- Search-indexed official NSE page endpoint observed: https://betanseapi.nseindia.com/static/market-data/securities-available-for-trading
- The official page currently lists a distinct `List of Active Securities CM And Debt (.csv)` report and separately lists Equity, SME, ETF, IDR, Preference Shares, Warrants, Close Ended MF, Illiquid Equity, REIT/InvIT and name/symbol change files.
- The indexed page states `Updated on: 08/12/2026`. This is a current page snapshot, not a 20-Nov-2026 vintage.
- The available retrieval surface could not open the page to expose the actual CSV download target. No direct/final CSV URL, original bytes, retrieval receipt, publication timestamp for a 20-Nov version, or SHA-256 was captured. No URL was guessed and no download was claimed.
- Official NSE research-data list also identifies the Securities Available for Trading page as the source route for securities available for trading: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf

## 4. Library source classification
- The Library contains supporting NSE reference files under `/PRECISION-WIRES/Reference-Data/NSE/`: illiquid-equity list, ETF list, REIT list, InvIT list, corporate name-change history, symbol-change history, close-ended MF list and the 2024 MII dissemination circular.
- The 20-Nov archive and same-date Bhavcopy are retained separately under `/PRECISION-WIRES/Reports-Archives/` and `/PRECISION-WIRES/Market-Data/NSE-Bhavcopy/`.
- The 125-page `List of Members registered with NSE Clearing Limited as of November 2026` is a Clearing Members reference, not a securities universe; rejected for Active Membership acceptance.
- No dated 20-Nov `List of Active Securities CM And Debt` payload/receipt was found in the inspected Library evidence. Current 08-Dec report and separate listing/category files cannot be backdated to the 20-Nov cutoff.

## 5. Eligibility vs membership decision
- MII Security Master presence/identity: PASS at the documented file/schema scope.
- MII Normal-Market eligibility count (12,752; EQ 3,915): prior Part-10 reported classification; not independently accepted as a complete active-membership universe.
- Historical 20-Nov Active Membership: UNKNOWN / BLOCKED — dated Active Securities CM and Debt snapshot plus provenance/receipt/hash not captured.
- Current NSE Active Securities CM and Debt route: DISCOVERED; current page says updated 08-Dec-2026; not cutoff-valid for 20-Nov.
- Expected Symbols by cutoff: NOT BUILT.
- Full-Universe Decision Ledger: NOT BUILT. No symbol rows generated from Bhavcopy, clearing-member lists, or current lists.
- Contract consistency / versioned adapter remains OPEN as recorded in RV104/RV106; do not build the full ledger until membership and canonical contract gates are both satisfied.

## 6. Next bounded action
1. Locate or capture the original dated 20-Nov-2026 `List of Active Securities CM And Debt` report, if NSE publishes a date-specific archive for it, including the page/report label, exact request URL, final URL, retrieval timestamp/receipt, original bytes, size and SHA-256.
2. If no historical archive exists, preserve UNKNOWN and document that the current 08-Dec list cannot prove the 20-Nov universe. Do not substitute current lists, Bhavcopy, Clearing Members, or MII row counts.
3. Only after genuine dated membership evidence and a canonical decision-ledger contract are accepted, run the bounded one-cutoff ledger build against the retained panel. Otherwise emit no per-symbol ledger rows.
4. Keep 200-session semantic acceptance BLOCKED (188 distinct DATE1 / 12 holiday duplicates), 10-Dec EOD provenance BLOCKED, and GCR/63-country cohort PAUSED.

## Invariants
₹0; free official sources only; no synthetic rows, forward-fill, guessed mapping, fabricated timestamps, look-ahead or unsupported PASS. No NSE acquisition from guessed URLs, no workflow dispatch, no merge, no production integration. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged.