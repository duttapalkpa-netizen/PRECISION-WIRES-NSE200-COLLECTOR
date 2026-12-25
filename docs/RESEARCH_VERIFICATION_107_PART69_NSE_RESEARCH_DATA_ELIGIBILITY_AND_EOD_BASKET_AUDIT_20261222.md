# PRECISION-WIRES V11.3 — Research Verification 107, Part-69
Date: 2026-12-22 (Asia/Kolkata)
Priority: 100/100 — adjudicate official free-source eligibility for missing canonical EOD sessions
Status: OFFICIAL DATA BASKET CLASSIFIED; EXACT MISSING FILES NOT RECOVERED

## 1. Continuity preflight / PASS reuse
- Re-read GitHub Master Continuity Ledger through Part-68; pre-task blob SHA a05b4971cca0f6746ac35811a61cbedecec86e25. Ledger also contains the 22-Dec Daily Unified Top-5 Alert entry.
- Library search reused Part-68 portal audit, Part-94 raw recovery and prior official source/identity audits. No repeat of archive inventory or prior 198/200 byte-level checks.
- Existing facts retained: 198/200 canonical raw payloads verified; missing originals are 2026-02-01 and 2026-11-08; PIT membership/ISIN gates remain blocked.

## 2. New official policy evidence
- NSE Data List Under the NSE Data Sharing Policy for Research and Analysis (official NSE PDF, dated 28-Jul-2025) divides research data into freely available / cost baskets and restricted data.
- First Basket / ordinary website historical reports explicitly includes securities available for trading for the day; daily OHLC and turnover; and archives of daily/monthly reports such as Bhavcopy, Market Activity and Mode of Trading. The listed discovery routes include NSE All Reports and historical reports.
- The same PDF separately lists Historical End of Day data (Bhavcopy security/trade details for CM, WDM and F&O) under the First Basket Voluminous Data (>2GB; Chargeable). It also lists historical securities/contracts master under the voluminous basket.
- Interpretation: the normal website daily Bhavcopy archive is expressly listed among website historical reports in the freely available research-data basket; bulk/voluminous historical EOD datasets exceeding 2GB are separately chargeable. These are distinct access paths and must not be conflated.
- NSE's Raw Data For Research portal says EOD raw datasets can be selected by segment/year and prepared as CSV. NSE Market Lens disclaimer says research-oriented data under 2GB may be made available without cost, but access is restricted to individuals from accredited academic institutions, recognised research organisations and think tanks; applicable terms/NDA and periodic research reports may apply.
- The user's current institutional eligibility is not established in this project context. No assumption of eligibility, free entitlement or authorization is made.

## 3. Implication for the two missing files
- The two exact missing canonical files are `sec_bhavdata_full_01022026.csv` and `sec_bhavdata_full_08112026.csv`.
- The official freely available basket listing supports using the public All Reports daily archive route for ordinary daily reports, but does not itself prove that these exact Full Bhavcopy files are available in the research portal or that a portal export matches canonical raw bytes/format.
- The >2GB chargeable basket is a bulk-data classification; it does not establish that two individual daily files or the user's already-existing 200-session archive exceed 2GB.
- No exact missing file was downloaded in this audit. No byte count, SHA-256, DATE1, HTTP receipt or retrieval timestamp was produced. Existing manifest sizes/hashes remain expected references only.
- No need to seek paid historical bulk data for this two-file recovery at this stage. Continue with the public date-specific All Reports daily route; only use the research portal if its eligibility/terms and exact export are verified.

## 4. Source and access guardrails
- NSE policy describes agreement/subscription terms for subscribers; research access can be restricted to qualifying institutions/organisations and may require NDA. The public research-data list's free basket is not a blanket waiver for all datasets, users or purposes.
- NSE website terms prohibit systematic/automated data collection. This audit performed no scraping, automated download, login, application, form submission, email/contact, payment or external request.
- If exact raw files are obtained through ordinary public All Reports manual download, retain the exact source URL, retrieval time, raw bytes, byte count, SHA-256 and one embedded DATE1; do not claim acceptance until all checks pass.
- If access requires institutional approval, agreement, NDA or payment, stop pending explicit user authorization and verified eligibility. ₹0 remains mandatory.

## 5. Gate impact and invariants
- Canonical raw integrity: NOT PASS, 198/200. Missing two exact originals remain UNKNOWN.
- PIT active/eligible membership, official MII field semantics, historical per-session ISIN continuity and 43 unmatched identities remain BLOCKED/UNKNOWN.
- V11.4 NOT_VALIDATED; shadow metrics remain shadow-only; no 2%–20% prospective accuracy claim.
- No synthetic rows, substitutions, relabelling, guessed mappings, fabricated timestamps, workflow dispatch, fresh backtest, 200-session rebuild, production/selector/ranking/threshold change, Engine A–E / CORE-672 rebuild, external contact or spend.

## Decision
PART69_NSE_OFFICIAL_FREE_RESEARCH_BASKET_AND_CHARGEABLE_BULK_EOD_DISTINGUISHED__PUBLIC_DAILY_ARCHIVE_ROUTE_RETAINED__NO_MISSING_PAYLOAD_RECOVERED__198_OF_200_GATE_BLOCKED
