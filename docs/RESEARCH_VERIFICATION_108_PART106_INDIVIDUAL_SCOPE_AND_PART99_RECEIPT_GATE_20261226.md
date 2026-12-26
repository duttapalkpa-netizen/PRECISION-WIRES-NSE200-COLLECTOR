# PRECISION-WIRES V11.3 — Research Verification 108, Part-106
Date: 26-Dec-2026 (Asia/Kolkata)
Scope: Part-99 mandatory follow-up — receipt recovery boundary and individual-research data-use eligibility
Branch: audit/part104-annexure-retrieval-boundary
Base commit: f214b5bba7b2dfcb01307cb5a43bbfe930d9ce5f
Base ledger blob SHA-1: 83f34b4829e4824face28126980a917372bc2af8
Decision: PART99_RECEIPT_EVIDENCE_NOT_FOUND__INDIVIDUAL_RESEARCH_DATA_ACCESS_ROUTE_OUT_OF_SCOPE__NSE_SIMULATION_USE_PROHIBITED_BY_CURRENT_WEBSITE_TERMS__PIT_AND_BACKTEST_BLOCKED

## 1. Objective and preflight
Continue the mandatory Part-99 follow-up without repeating prior PASS tasks: search for original Part-91 per-file All Reports receipts/response metadata, check whether original 55276/56654 annexures are retained, and determine whether the permission/application path is appropriate for the user’s stated individual research context.
- Re-read the current Master Continuity Ledger and Part-105 record.
- Reused Part-97 MII PrtdToTrad=2 correction, Part-98 dual-label/shared-basename finding, Part-99 circular-chain finding, Part-100 consolidated circular audit, and Part-101/Part-105 provenance boundaries.
- No raw payload parsing, hash recomputation, identity join, data download, scraping, or external contact performed.

## 2. Receipt and annexure recovery audit
Library search was performed for exact Part-91 per-file MII All Reports download receipts, response metadata, the 19/20-Nov 2026 report variants, original MSD/55276 and MSD/56654 annexures, and the MII field codebook.
- Search surfaced the 08/09-Nov MII payload comparison, 18-symbol identity extracts, the 145-row Missing MII Collection Register and the 25-Dec permission-gate decision.
- No original Part-91 per-file browser/download receipt, response metadata or exact display-label binding was found.
- No original 55276/56654 annexure bytes or MII Security Master permitted-value codebook was found.
- The retained 145-row register states every row BLOCKED_PERMISSION_NOT_ESTABLISHED, with no raw bytes, receipt, byte count, SHA-256 or gzip test. Register SHA-256 recorded in the retained decision file: b4b302d0d8d5bda48ce0f6f39b5564459f5d329778140ee5c0fe013ea08e92bf.
- The 08/09-Nov user-provided MII payloads remain useful historical artifacts for schema/identity inspection already performed, but they do not provide the missing exact Part-91 per-download report-label receipts. Do not infer variant from basename, size or row counts.

## 3. Current official NSE policy check — material scope finding
Current NSE Website Terms of Use, updated 15-Dec-2026:
https://www.nseindia.in/static/nse-terms-of-use
- Clauses 8–9 state content/data may not be copied/stored without prior written permission except where available for download; they prohibit use of website data/content for gaming, virtual trading or simulation activities and prohibit systematic/automated data collection.
- This project's historical rolling backtest is a simulation/backtesting activity. The website terms therefore do not provide a basis to use website data for this intended purpose merely because a file is visible/downloadable. No attempt is made to reinterpret or bypass the terms.

NSE Data for Research initiative, updated 04-Nov-2026:
https://www.nse.in/static/research/initiatives-data-for-research
- It says research data is strictly for academic and non-commercial use and access is restricted to individuals from accredited academic institutions, recognized research organizations and think tanks.
- User has explicitly clarified they are an individual conducting independent research and are not an institutional body. The research-data application route is therefore outside the user's stated eligibility context and is removed from the project plan; no application will be drafted or sent.
- This project seeks to identify stocks for 2%-20% short-horizon moves and backtest speculative trading outcomes. That objective is not the stated academic/non-commercial research-access pathway.
- NSE Data Sharing & Usage Policy describes research activity as research by non-commercial users/research entities/analysts for purposes other than trading or profit and requires relevant underlying documentation; this does not establish a free, individual, self-service route for this project's objective.

## 4. Part-99 follow-up disposition
| Requirement | Result |
|---|---|
| Original Part-91 exact per-file receipts | NOT_FOUND |
| Part-91 payload-to-population assignment | UNKNOWN |
| Original MSD/55276 and MSD/56654 annexures | NOT_RECOVERED |
| MII DelFlg N/Y | UNKNOWN |
| MII PrtdToTrad 0/1 | UNKNOWN |
| MII PrtdToTrad 2 | PASS_REUSED (BSE-exclusive alternative venue condition) |
| Individual user's NSE research-data application route | OUT_OF_SCOPE per user instruction/context |
| NSE website data use for rolling simulation/backtest | NOT_PERMITTED under current website terms absent a separate applicable authorization |
| Date-aligned MII PIT | BLOCKED |
| Full PIT Decision Ledger | BLOCKED_NOT_BUILT; 0 accepted full-universe rows |
| Historical per-session ISIN continuity | NOT_ESTABLISHED |
| Matured H+1/H+3/H+5 | NOT_VALIDATED |
| Fixed Rolling Backtest | BLOCKED / NOT_READY |
| 2%-20% stock capture and Best-3 | NOT_VALIDATED |
| Final Acceptance | BLOCKED |

## 5. Positive closure / project plan correction
- The institutional NSE application is no longer an open action item; it is explicitly excluded. No applicant details or send authorization will be requested again.
- The 145-row MII register remains preserved as a truthful no-download/no-receipt boundary rather than being falsely completed.
- No further automated/manual NSE MII collection, NSE website data simulation, or use of the 145 rows for backtest will be attempted under the present terms.
- Any future continuation of the original backtest objective requires a separately documented data source and terms that expressly permit individual research, retention and simulation/backtesting. It must be zero-cost and official if the original constraint remains. If no such source exists, the research outcome remains BLOCKED rather than relabelled PASS.

## 6. Invariants
INR 0. No external contact, application, NSE data download, scraping, reverse engineering, synthetic data, guessed report variant, fabricated receipt/timestamp, forward-fill, date relabelling or look-ahead. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56x12), Engines A-E, IPO-PLX V2.0 and GCR unchanged. UNKNOWN is neither PASS nor FAIL.
