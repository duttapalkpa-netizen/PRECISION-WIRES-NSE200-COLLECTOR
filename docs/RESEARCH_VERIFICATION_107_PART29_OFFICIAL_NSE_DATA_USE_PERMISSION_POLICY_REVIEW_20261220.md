# PRECISION-WIRES V11.3 — Research Verification 107, Part-29
**Date:** 20-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Rule:** Fixed Rolling Backtest and Continuous Improvement Rule — January 2026 Week-2  
**Scope:** Official-source, read-only policy adjudication for the unresolved NSE data-use permission gate. No contact, data acquisition, code/test/workflow action or backtest.

## Decision
`PART29_OFFICIAL_POLICY_REVIEW_IDENTIFIES_MATERIAL_SIMULATION_AND_AUTOMATED_COLLECTION_RESTRICTIONS__NO_PROJECT_PERMISSION_ESTABLISHED__JAN2026_BACKTEST_BLOCKED`

## 1. Mandatory continuity preflight and PASS reuse
- Re-fetched current Master Continuity Acceptance Ledger, Part-28 report and Part-28 QA from GitHub. Reused Part-28's frozen-window gap register; did not repeat its broad Library search because no new exact January artifact identity, filename or receipt was surfaced.
- Part-28 preflight and date specification PASS were reused. January raw remains 0/30 evidenced; PIT MII/ISIN UNKNOWN; H+1/H+3/H+5 maturity NOT VERIFIED.
- No Engine A–E, CORE-672, canonical Feb–Nov panel, Part-19 workbook, raw archive, Part-28 tests or workflow assets were rebuilt or rerun.

## 2. Official-source policy evidence reviewed
### P01 — NSE Website / Mobile Application Terms of Use
Official page: https://www.nseindia.in/static/nse-terms-of-use
- Clause 8 (page lines 158–162 in the web capture) states NSE website/app content is protected; copying/storing/reproducing/distributing requires prior written permission, except content available for download is treated separately for aggregation/copying. The same clause expressly states website/app data or content must not be used for gaming, virtual trading or simulation activities under any circumstances.
- Clause 9 prohibits systematic or automated data collection on or in relation to the website/app, including scraping, data mining, extraction and harvesting.
- These clauses are material to this project because the proposed activity is an automated historical market-data collection/research pipeline and a simulation/backtest. This report does not determine legal enforceability or whether another specific license or source-specific term overrides the website terms.

### P02 — NSE Disclaimer / research-oriented data statement
Official page: https://www.nseindia.in/static/nse-disclaimer
- The current disclaimer states research-oriented data may be provided without cost within an aggregate 2GB threshold under SEBI Circular dated 20-Dec-2024, but access/use/download is restricted to individuals from accredited academic institutions, recognized research organizations and think tanks; applicable NSE terms apply, and an NDA and periodic usage reports may be required.
- This is not a general personal free-data permission. No project-specific approval, eligibility evidence, NDA or data-sharing agreement has been established in the current record.

### P03 — NSE Data for Research
Official page: https://www.nse.in/static/research/initiatives-data-for-research
- NSE EPR describes this route as access for approved academic and policy research projects; data is strictly limited to academic and non-commercial use. The page provides a Data Seeking Request Form route.
- The current project record does not establish that the project is an approved academic/non-commercial project or has been admitted through this route. No application or external contact was made.

### P04 — SEBI Circular SEBI/HO/DEPA-II/DEPA-II_SRG/P/CIR/2024/178, 20-Dec-2024
Official circular: https://www.sebi.gov.in/legal/circulars/dec-2024/policy-for-sharing-data-for-the-purpose-of-research-analysis_90088.html
- The circular establishes a research/research-publication data-sharing policy for accredited academic institutions; it distinguishes public aggregate/analysed and mandated reporting/disclosure data from restricted data. It provides up to 2GB per researcher per year free for eligible research requests not requiring extra computation; higher-volume or processing/value-addition requests may attract cost-basis fees.
- The circular does not, by itself, grant an arbitrary user permission to automate collection from the NSE website or to use website content in simulation despite NSE's website terms. It is not evidence of this project's eligibility or approval.

### P05 — NSE Data Sharing & Usage Policy
Official page: https://www.nseindia.in/static/market-data/nse-data-policy
- The policy describes market-data access through relevant agreements and sets restrictions on handling, use and redistribution. The published policy is a market-data licensing framework, not a blanket no-cost authorization for this project.
- No relevant agreement or project-specific authorization is present in the reviewed record.

### P06 — NSE Data for Analytics / Data Room
Official page: https://www.nse.in/static/research/initiatives-data-for-analytics
- NSE describes a Data Room route, with research proposals submitted to EPR and access subject to independent referee approval and applicable operational guidelines. No such approval/access is evidenced here.

## 3. Reconciliation and policy interpretation boundary
1. A regulator-mandated report being publicly downloadable is not the same thing as a blanket right to automate extraction from the NSE website or to use every NSE website dataset for a backtest.
2. The 20-February? No: the relevant SEBI research-sharing circular is dated **20-Dec-2024**. It is limited to the stated research-policy scope and accredited academic institutions; the 2GB threshold is not a universal free-use allowance.
3. NSE's current website terms contain a direct simulation restriction and automated-collection prohibition. A downloadable file exception in the aggregation/copy sentence does not erase the separate simulation and automated-collection clauses.
4. Different data products, mandated public disclosures, third-party data sources, and source-specific licenses may have different governing terms. This desk review does not adjudicate all source-specific rights.
5. Consequently, the present evidence is sufficient to maintain a fail-closed hold for the planned NSE website collector/simulation path, but not to declare every publicly disseminated NSE disclosure file categorically unusable under every legal basis.

## 4. Gate adjudication
| Gate | Part-29 finding | State |
|---|---|---|
| NSE website automated collection | Explicit restriction located in current NSE Terms of Use | RESTRICTED — do not run |
| NSE website data used for simulation | Explicit restriction located in current NSE Terms of Use | RESTRICTED — do not run |
| Free research data eligibility | Restricted to stated eligible institutional research categories and conditions | NOT ESTABLISHED |
| Project-specific approval / agreement | No approval, agreement, NDA or eligibility record in project evidence | UNKNOWN / NOT ESTABLISHED |
| Public mandatory downloadable disclosures | SEBI 2022/2024 policy context exists, but dataset-specific classification and exact permitted use require source-by-source proof | PARTIAL / NOT ADJUDICATED |
| January raw evidence | 0/30 evidenced | BLOCKED |
| January PIT MII / ISIN | UNKNOWN | BLOCKED |
| Matured exact-session H+1/H+3/H+5 | NOT VERIFIED | BLOCKED |
| Fixed Rolling Backtest | Not permitted to proceed on current evidence | BLOCKED / NOT RUN |

**Decision:** retain the existing project-level permission gate as `UNRESOLVED / BLOCKED`. Do not reinterpret ₹0/free/publicly downloadable as a permission grant. Do not collect, scrape, probe or process NSE website data for this simulation. No external contact was made.

## 5. High-impact next steps
1. Continue only permission-independent work or inspect a newly surfaced exact-identity retained artifact; do not repeat broad Library searches.
2. If the user later provides an existing applicable written permission/license or an already-held approved research agreement, verify its scope, covered datasets, permitted automation, simulation/backtesting, storage, retention, sharing, dates and user/entity eligibility before changing the gate.
3. For any public mandated disclosure file, require source-by-source proof of its regulatory disclosure classification, actual downloadable route, applicable terms and intended use; do not infer that all NSE raw market files share the same status.
4. Only after a sufficient permission basis and all 30 original raw/PIT inputs are admissible may exact-session labels and the frozen backtest be considered.

## 6. Invariants and no-action log
- ₹0 spend; no paid APIs, license purchase or external contact.
- No NSE request, download, scraping, endpoint probe or raw processing.
- No tests, code edits, workflow dispatch, merge, deployment or backtest.
- Engine A–E, CORE-672, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
- No synthetic rows, fabricated timestamps, guessed mappings, date relabelling, forward-fill, proxy labels or cross-window substitution.
- UNKNOWN is neither PASS nor FAIL.

## 7. Final status
- Part-29 official-policy desk review: COMPLETE.
- Project permission gate: UNRESOLVED / BLOCKED (fail-closed).
- January raw: 0/30 evidenced.
- PIT MII/ISIN: UNKNOWN.
- Exact-session matured H+1/H+3/H+5: NOT VERIFIED.
- Fixed Rolling Backtest: BLOCKED / NOT RUN.
- Prospective 2%–20% performance: UNKNOWN / NOT ACCEPTED.
