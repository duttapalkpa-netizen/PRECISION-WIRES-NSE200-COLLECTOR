# PRECISION-WIRES V11.3 — Research Verification 107, Part-12
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Scope:** Reconcile the official NSE historical-report acquisition route with the fixed Jan-2026 Week-2 rolling-backtest data and use restrictions. No new backtest execution, no automated data collection, and no production change.

## Decision
`PART12_OFFICIAL_HISTORICAL_REPORTS_ROUTE_CONFIRMED__NSE_TERMS_CREATE_SIMULATION_USE_AND_AUTOMATED_COLLECTION_GATE__JAN2026_RAW_0_OF_30__FIXED_BACKTEST_BLOCKED_NOT_RUN`

## 1. Mandatory continuity preflight and PASS reuse
- Re-read current Master Continuity Acceptance Ledger (Part-11 tail), Part-11 report and QA from GitHub. Pre-Part-12 ledger blob: `6df16912f98fd491d2030c75138dc722f0dbd87c`; Part-11 report blob: `47ff90380d655a6cdd8477667fc921bcba377d12`; Part-11 QA blob: `e30fdda1f04fb2eec1a3b3453f9a8a4179dda3fb`.
- Re-read Part-4 and Part-5 official NSE route/UI reports from GitHub. Reused the frozen scope and previous UI discovery; no duplicate UI discovery claim, no Engine A–E / CORE-672 rebuild.
- Searched Library for exact Jan-2026 session payloads, date-selected All Reports receipts, Run #416 Part-11 records and Jan-2026 PIT MII/identity. Search surfaced only prior route/crosswalk references and format documentation; no new qualifying Jan-2026 raw payload or date-aligned PIT master.
- Frozen scope unchanged: 20 warm-up sessions (2025-12-05 through 2026-01-02), five signal cutoffs (2026-01-05 through 2026-01-09), five forward maturity sessions (2026-01-12 through 2026-01-16): 30 distinct exchange sessions total.

## 2. New official-source evidence — report route and dataset categories
- Official NSE All Reports page is discoverable and its readable current representation lists “Full Bhavcopy and Security Deliverable data”, “CM-UDiFF Common Bhavcopy Final (zip)”, and two “CM - MII - Security File (.gz)” variants. It exposes a Historical Reports section with date input and report categories. This confirms route/UI availability only; it does not expose the selected January 2026 response, generated download href, response headers/body or original bytes.
- The page explicitly marks legacy “CM - Bhavcopy(csv)” and “CM - Common Bhavcopy(csv)” discontinued from 08-Jul-2024; these cannot be substituted for the current report family.
- Official NSE circular NSE/MSD/60315 (19-Jan-2024) confirms daily CM MII Security File website dissemination and filename family `NSE_CM_security_ddmmyyyy.csv.gz`; this is nomenclature/report-family evidence, not January-2026 bytes or an exact URL.
- Official NSE Data List under the Data Sharing Policy (28-Jul-2025) places Historical Reports, All Reports and daily/monthly Bhavcopy archives in the first-basket research-data list. This is source classification; it is not a captured payload or blanket authorization for automated harvesting or every downstream use.

## 3. Material terms-of-use gate discovered
- The current official NSE Terms of Use states (a) no systematic or automated data collection activities, including scraping/data mining/data extraction/data harvesting, without authorization; (b) content may not be stored or copied without prior written permission except where content is available for download; and (c) NSE website content may not be used for gaming, virtual trading or simulation activities.
- The user's frozen Fixed Rolling Backtest is a historical performance simulation. The current website terms therefore create a material use-permission conflict for using NSE website content in this backtest, even though the policy list classifies ordinary historical reports as first-basket research data.
- This report does not offer a legal interpretation or resolve the scope conflict. To proceed with the backtest using NSE website data, the permitted research/backtest use needs authoritative written clarification/permission from NSE/NSE Data. The project invariant currently forbids external contact and paid data; therefore no permission request, automated collection, endpoint probing, or bulk download was attempted in Part-12.
- A user-performed download does not, by itself, resolve the downstream-use restriction. Do not upload or process NSE website files for this backtest until the permitted use is clarified.

## 4. Acquisition and acceptance status
| Gate | Part-12 status |
|---|---|
| GitHub ledger + Part-11 report/QA read-back | PASS |
| Part-4/Part-5 route reports re-read | PASS |
| Library targeted search | COMPLETED; no qualifying new Jan raw/PIT evidence |
| Official All Reports route and report categories | PASS (discovery only) |
| Exact date-selected Jan-2026 response / href / receipt | NOT CAPTURED |
| Jan-2026 original raw files | 0/30 |
| Raw SHA-256 / embedded DATE1 / schema QA | NOT RUN |
| Jan-2026 date-aligned PIT MII membership | NOT ESTABLISHED |
| Historical SYMBOL + SERIES + ISIN continuity | NOT ESTABLISHED |
| Exchange-wide session spine and exact matured H+1/H+3/H+5 labels | NOT ACCEPTED / NOT RUN |
| NSE website-data downstream-use permission for backtest | UNRESOLVED; MATERIAL TERMS GATE |
| Fixed Rolling Backtest | BLOCKED / NOT RUN |
| Prospective 2%-20% mover accuracy | UNKNOWN / NOT ACCEPTED |

No raw file was marked attempted when no download request was made. No guessed URL, mirror, synthetic row, current-date master, filename substitution, date relabelling or forward-fill was used.

## 5. Continuous Improvement rule — carried forward
- Keep the chronological fixed weekly window frozen; require 20 verified warm-up sessions, exact cutoff dates, five fully matured forward sessions and point-in-time universe/ISIN identity.
- Require exact exchange-wide T+1/T+3/T+5 session joins; missing symbol-session evidence is UNKNOWN/CENSORED, never compressed or forward-filled.
- Separate RAW_DATE_ONLY and ELIGIBLE_UNIVERSE populations; enforce integer conservation and exact Decimal/round-trip CSV/JSON parity. Preserve the Part-11 `float_precision="round_trip"` threshold lesson.
- Report +2%, +5%, +10%, +15%, +20% by horizon; separate gross target-touch from any separately authorized cost-aware replay. No evaluation-set tuning or look-ahead.
- Keep 60–100/100 impact items first. Preserve failure and UNKNOWN evidence append-only. Do not repeat Part-11 parser reconciliation.
- Do not run the backtest until both data-integrity gates and the NSE downstream-use permission gate are resolved.

## 6. Part-12 conclusion and next permitted work
**Conclusion:** Part-12 improves the evidence record by identifying a previously unrecorded terms-of-use gate. It does not recover the 30 files and does not produce a trading-performance result. The Fixed Rolling Backtest remains blocked, not run.

**Next permitted high-impact work while the permission issue remains unresolved:** continue static code/QA contract review that does not collect or process NSE website content for simulation; maintain the frozen 30-session checklist as NOT_ACQUIRED; do not dispatch workflows or alter production. If authoritative written permission later covers this research/backtest use, reassess the acquisition plan before any manual or automated retrieval.

## 7. Invariants
₹0 spend; official sources only; no paid APIs, no external contact, no automated scraping/harvesting, no guessed endpoints, no mirror substitution, no synthetic data, no fabricated timestamps, no guessed mappings, no forward-fill, no date relabelling. Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. No workflow dispatch, merge, production integration or cost-aware replay. UNKNOWN is neither PASS nor FAIL.

## Sources
- Official NSE All Reports: https://www.nseindia.in/all-reports
- Official NSE Terms of Use: https://betanseapi.nseindia.com/static/nse-terms-of-use
- Official NSE Data List under NSE Data Sharing Policy (28-Jul-2025): https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf
- Official NSE MII dissemination circular NSE/MSD/60315 (19-Jan-2024): https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
- Prior GitHub route audits: Part-4 and Part-5 (re-read in this part).
