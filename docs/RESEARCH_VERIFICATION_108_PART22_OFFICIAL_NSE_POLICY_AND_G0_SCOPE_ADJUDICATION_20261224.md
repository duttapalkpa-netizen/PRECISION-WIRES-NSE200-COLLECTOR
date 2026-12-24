# Research Verification 108 — Part-22: Official NSE Policy Review & G0 Scope Adjudication
**Date:** 24-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Decision:** PART22_OFFICIAL_POLICY_REVIEW_COMPLETE__PROJECT_SPECIFIC_PERMISSION_NOT_ESTABLISHED__NSE_ACQUISITION_AND_SIMULATION_REMAIN_BLOCKED

## 1. Mandatory continuity preflight
- Re-read current Master Continuity Ledger on `main`; pre-Part-22 blob SHA: `afa5fd1b5f49fa2a46f8bf2643074640dc3b7a4c`.
- Re-read Part-21 report and QA. Reused the six-point live static review, EP-6 fix and offline DENY evidence; did not repeat tests or modify collectors.
- Targeted Library search for an original project-specific NSE permission instrument, approval email, licence, signed undertaking or data-use agreement did not surface such an instrument. This is a bounded search result, not proof that no document exists elsewhere.
- No external email/contact/application was sent. No NSE endpoint probe, download, raw processing, or backtest was run.

## 2. Current official NSE policy evidence (read-only)
1. NSE "Data for Research" page, updated 04-Nov-2026: the initiative supports approved academic and policy research; research data is expressly limited to academic and non-commercial use; applications use the Data Seeking Request Form routed to `nseri@nse.co.in`. Source: https://www.nse.in/static/research/initiatives-data-for-research (reviewed 24-Dec-2026).
2. NSE website Terms of Use: content/data storage, reproduction and distribution generally require prior written permission; downloadable content has a narrow exception to the no-aggregation/copying sentence, but the same paragraph separately prohibits using website data/content for gaming, virtual trading or simulation activities. The Terms also prohibit systematic or automated data collection (including scraping, data mining, extraction and harvesting). Source: https://www.nseindia.in/static/nse-terms-of-use (reviewed 24-Dec-2026).
3. NSE Data Sharing & Usage Policy: market data includes end-of-day and historical data; subscriber use is documented in a Relevant Agreement; research requests route through EPR; non-commercial/research-user limitations and confidentiality declarations are recorded in underlying documentation; the policy allows the Board to consider fee reductions/waivers for non-commercial users but does not itself grant a waiver or permission. Source: https://www.nseindia.in/static/market-data/nse-data-policy (reviewed 24-Dec-2026).

## 3. Scope adjudication for PRECISION-WIRES
- The project is an individual NSE equity swing-momentum research/scanner project with rolling backtests and simulated trade replay. That stated purpose creates a material mismatch with the public "Data for Research" route's academic/non-commercial eligibility wording and with the website Terms' express simulation restriction.
- The public pages do not establish that every freely downloadable daily report is separately licensed in the same way as paid historical Market Data. Nor do they establish that this project has an exemption. Dataset-by-dataset rights and any special terms remain unresolved.
- The ₹0 constraint means no paid licence/subscription can be assumed. A non-commercial fee waiver is only a policy possibility, not an entitlement or approval.
- Therefore no permission can be inferred from public availability, a download link, prior user authorization, code-gate PASS, or offline fixtures.

## 4. Gate decisions
| Gate / item | Status | Reason |
|---|---|---|
| Official policy source review | PASS | Three current NSE official pages reviewed |
| Original project-specific written permission instrument | BLOCKED_NOT_FOUND_IN_SEARCHED_LIBRARY_SCOPE | No signed agreement/approval/email located in targeted search |
| Project eligibility for NSE academic research route | UNKNOWN / MATERIAL_SCOPE_MISMATCH | Individual stock-trading scanner/backtest is not shown to meet academic research criteria |
| Automated collection from NSE website | BLOCKED | Website terms prohibit systematic/automated collection |
| Use of NSE website data for project simulation/backtest | BLOCKED_PENDING_SPECIFIC_WRITTEN_CLARIFICATION | Website terms expressly restrict simulation use |
| Dataset-specific lawful manual use of downloadable reports | UNKNOWN | Specific report terms and permission scope not established |
| NSE acquisition, raw processing, simulation/backtest | BLOCKED / NOT_RUN | G0 not passed |

## 5. Next admissible action
- Keep all NSE collection, endpoint probes, raw ingestion and NSE-derived simulation/backtest disabled.
- The only path to reconsideration is an original written response/agreement from NSE that explicitly covers this user's project and the exact datasets, personal/non-academic status, internal storage, automated/manual retrieval, derived outputs, backtesting/simulation, retention, sharing, and fees/waiver. Any response must be reviewed before changing the permission register.
- User approval is required before any external contact or application. Do not submit the public research form or email NSE without that separate approval.
- If NSE confirms that this use is not eligible or cannot be permitted at ₹0, exclude the affected NSE data uses and redesign the research around independently licensed/permitted sources; do not bypass terms.

## 6. Invariants and acceptance
- G0 written project-specific permission: BLOCKED_NOT_ESTABLISHED.
- No data access, download, endpoint probe, raw processing, simulation or backtest.
- No code, workflow, branch, production selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E or IPO-PLX V2 changes.
- INR 0; no paid APIs/licences; no synthetic data, guessed mappings, fabricated timestamps, forward-fill or look-ahead.
- Part-21 technical PASS evidence is preserved and not re-run.

**Final decision:** Official policy review completed; the current policy evidence strengthens the reason to keep G0 blocked. It does not grant permission or prove a blanket ban on every public downloadable report. Exact project and dataset permission remains unresolved.
