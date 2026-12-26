# PRECISION-WIRES V11.3 — Research Verification 109, Part-42

Date: 26-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Mode: HIGH-IMPACT EVIDENCE-FIRST
Scope: Reconcile the official NSE website Terms of Use with the NSE Data Sharing & Usage Policy; freeze permitted-use boundary before any further NSE market-data processing.
Decision: PART42_OFFICIAL_NSE_DATA_POLICY_REVIEWED__RESEARCH_SUBSCRIPTION_DOCUMENTATION_ROUTE_IDENTIFIED__WEBSITE_SIMULATION_AND_AUTOMATED_COLLECTION_RESTRICTIONS_RETAINED__NO_PERMISSION_BASIS_ESTABLISHED__PIT_G0_BLOCKED__NO_BACKTEST

## 1. Mandatory continuity preflight
- Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR; branch main.
- Latest commit before Part-42: 953a99aa6e75c953ccc65e9874a12a1afb89ce4a (Part-41 Ledger append).
- Master Continuity Ledger blob fetched from main: 67eb1f846e9041e4922a3204ad1d46aeeb7bfcc8; Part-41 entry and decision read back.
- Part-41 report blob: 7c9926a5b310a23311d93c213becea8659b20215; fetched/read back.
- Part-41 QA blob: 5edce202c82e05c76732250d2c039aaab53c5303; fetched/read back.
- Prior PASS tasks were reused; no duplicate raw-file checks or circular re-retrieval performed.

## 2. NEW OFFICIAL POLICY EVIDENCE — NSE Data Sharing & Usage Policy
Official NSE policy page:
https://betanseapi.nseindia.com/static/market-data/nse-data-policy
- The official page identifies the NSE Data Sharing & Usage Policy as governing market-data use, sharing, distribution, redistribution, dissemination, display and monitoring across NSE market segments.
- The page describes subscriber access as requiring communication of requirements and execution of a Relevant Agreement defining intended use and handling/distribution conditions.
- The policy describes research/non-commercial users and researchers separately: limitations on use are to be set out in underlying documentation; non-commercial users, research entities and analysts are to sign a confidentiality declaration as part of that documentation.
- The policy defines Market Data broadly to include identifiers, prices, volumes, end-of-day and historical data.
- These provisions do not establish that this individual project has a data agreement, an undertaking, a research-user classification or a confidentiality declaration. No such status is inferred.
- The page's downloadable consolidated policy PDF could not be opened through the available browser retrieval surface in this run; findings above are limited to the official page text returned in search results. No PDF clause/page citation is claimed.

## 3. Official Website Terms of Use — existing operational restriction reaffirmed
Official current Terms:
https://betanseapi.nseindia.com/static/nse-terms-of-use
- Section 8 contains a restriction on copying/storing/reproducing/disseminating website content without prior written permission, with a separate carve-out for information available for download; the same section also states that website content/data shall not be used for gaming, virtual trading or simulation activities.
- Section 9 prohibits systematic or automated data collection activities, including scraping, data mining, extraction and harvesting.
- The download carve-out is not treated as overriding the separate simulation restriction or section 9. No legal interpretation is offered; this is a conservative operational control for this research workflow.
- Since the V11.3 historical replay/backtest is a simulation-like activity, its NSE-data use gate remains BLOCKED_NOT_ESTABLISHED. This report does not determine legal rights or provide legal advice.

## 4. Decision and allowed next boundary
- No NSE data download, automated collection, scraping, endpoint probing, raw MII/Bhavcopy content inspection, reprocessing, rehash, archive reconstruction or simulation/backtest was performed.
- User's standing instruction excludes institutional permission/contact applications; none was initiated.
- Until a clearly applicable permitted-use basis is already evidenced, further NSE market-data content use for this research's simulation/backtest remains paused. Public circular text may be used only for limited source verification where accessible; no data-content workflow is authorized by this report.
- This is a blocker, not a PASS. The existence of a public All Reports route or downloadable file does not by itself establish the project's permitted use.

## 5. Minimum cohort / PIT state — carried forward, not reprocessed
- INE551C01044 / SHUKRAMED: 19-Nov-2026 PIT BLOCKED; 20-Nov symbol+series concordance PASS_REUSED only, not PIT admission; CM file lacks ISIN.
- INE467D01017 / BRAHMVIRAT: MII EQ vs CM BE NOT_EQUIVALENT; no coercion.
- MII PrtdToTrad=3: official MSD/67344 definition PASS_REUSED (BSE listed; alternative trading venue invocation condition).
- MII PrtdToTrad 0/1/2 and DelFlg Y/N: UNKNOWN/NOT_ESTABLISHED.
- Four retained file-to-population receipts: UNKNOWN 4/4; per-file snapshot cutoff/availability UNKNOWN.
- Four retained MII file byte metadata match: PASS_REUSED Part-40. SHA-256/gzip/schema/internal-ISIN checks: PASS_REUSED Part-33. No rehash.
- Accepted PIT rows: 0. Minimum cohort PIT/G0: BLOCKED. Backtest: NOT_RUN.

## 6. Acceptance / safeguards
- NEW PASS: official NSE Data Sharing & Usage Policy page located and its research/subscriber documentation framework captured at page-text level.
- PASS_REUSED: official Terms of Use Sections 8–9; MSD/67344 field-17 value 3; MSD/60315 daily route; MSD/57416 circular chain; prior retained-file integrity checks.
- BLOCKED: project-specific permitted-use basis for NSE data simulation/backtest not established; minimum PIT/G0 remains blocked.
- UNKNOWN: whether this project has any qualifying agreement/undertaking or documented non-commercial research-use conditions; no agreement or declaration is evidenced in the repository material inspected.
- No legal conclusion; no permission request or institutional route pursued.
- INR 0. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and separate GCR unchanged. UNKNOWN is neither PASS nor FAIL.

