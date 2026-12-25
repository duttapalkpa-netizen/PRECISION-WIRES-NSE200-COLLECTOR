# Research Verification 108 — Part-70 NSE Permission Scope & Application Readiness (25-Dec-2026)

## Decision
**PART70_PERMISSION_REQUEST_PACKAGE_PREPARED__NOT_SENT__NSE_WRITTEN_AUTHORIZATION_NOT_OBTAINED__DATA_ACQUISITION_AND_SIMULATION_REMAIN_BLOCKED**

This is a documentation-only, research-branch deliverable. It does not grant permission, establish eligibility, or authorize downloads, retention, processing, automated collection, or simulation.

## Mandatory preflight and continuity
- Re-read the Part-69 continuity ledger from branch `research/part69-speculative-use-policy-gate-20261225`; ledger blob SHA-1: `cbe2c952b7c98518a1c564ffecf2a19da7fe7245`.
- Reused Parts 67–69 identity, MII/PIT and NSE policy findings. PASS work was not repeated.
- Parent commit: `1828c2f6769c63c79f4d3770cdb2f432cafe471b`.
- New isolated branch: `research/part70-nse-permission-scope-package-20261225`. No main-branch change or merge.

## Fresh official policy check
1. NSE Terms of Use, clause 8: copying/storing website content generally requires prior written permission (subject to the stated downloadable-content qualification); use of website data for gaming, virtual trading or simulation is prohibited. Clause 9 prohibits systematic/automated collection, including scraping, mining, extraction and harvesting. Source: https://www.nseindia.in/static/nse-terms-of-use
2. NSE Disclaimer: no-cost research-oriented data excludes commercial, speculative or investigative purposes; access/use/download is restricted to individuals from accredited academic institutions, recognized research organizations and think tanks, with possible NDA and periodic reporting. Source: https://www.nseindia.in/static/nse-disclaimer
3. NSE Data for Research page: its research-data programme is strictly academic and non-commercial; it directs applicants to complete the Data Seeking Request Form and email `nseri@nse.co.in`. Source: https://nseindia.in/static/research/initiatives-data-for-research
4. NSE Data for Analytics page: describes the NSE Data Room (NDR), proposal review by an independent external committee, and a time-bound research grant; it directs enquiries to `dl-epr-all@nse.co.in`. This is an enquiry route, not evidence that this project's speculative trading/backtest purpose qualifies. Source: https://www.nseindia.in/static/research/initiatives-data-for-analytics

## Highest-impact next action packaged
Prepare a transparent written request asking NSE to determine the applicable authorization/licensing route **before any further NSE data acquisition or simulation**. Because the project's stated goal is speculative swing-momentum research/backtesting, do not represent it as academic/non-commercial research or claim eligibility for the research-data programme. Ask NSE to state whether this purpose can be authorized at all, and if so under what agreement, permitted source/data types, fees, retention, processing, offline storage, derived outputs and audit/reporting conditions. If no permitted ₹0 route exists, preserve BLOCKED and do not acquire/use the data.

## Request draft (NOT SENT)
**To:** nseri@nse.co.in; dl-epr-all@nse.co.in  
**Subject:** Request for written determination of permitted NSE market-data access and usage scope — PRECISION-WIRES V11.3

Dear NSE Economic Policy & Research / Data Analytics Team,

I request written guidance on the correct NSE authorization route, if any, for the project described below. I am not treating the public All Reports download interface or the general research-data description as permission for this use.

**Project:** PRECISION-WIRES V11.3, a research archive examining NSE-listed equity price behaviour and candidate 2%–20% price movements over 1–5 trading sessions.

**Purpose disclosed accurately:** The project includes speculative swing-momentum screening and historical backtesting/simulation. It is not being represented as an academic or policy study, and I do not claim affiliation with an accredited academic institution, recognized research organization or think tank. Please advise whether this purpose is eligible for any permission or licence. If it is not eligible, please confirm that in writing.

**Data/scope for which a determination is requested:**
- Daily Capital Market MII security files, including the NSE-listed and NSE-listed/BSE-exclusive variants, for specified historical trading dates;
- relevant official security-master/schema documentation and historical symbol/ISIN/security-status fields needed to validate point-in-time identity and eligibility;
- official daily equity market files required to reconcile session dates and evaluate historical outcomes;
- original NSE circular documents needed to substantiate symbol/ISIN changes.

**Specific uses requiring express written authorization, if permitted:**
1. Downloading/receiving the specified historical files by an NSE-approved method, including any permitted manual or automated delivery method;
2. storing original bytes locally for controlled research retention and recording source URL/receipt, retrieval timestamp, byte count and SHA-256;
3. parsing, schema validation, date/session validation, symbol/series/ISIN continuity and point-in-time membership/eligibility reconciliation;
4. historical backtesting/simulation using explicitly documented assumptions (next-session open entry, intraday high target test, 3% stop and horizon-close exit where no target is reached);
5. creating and retaining derived non-raw research metrics, validation reports and aggregate results;
6. whether any derived outputs, candidate lists or reports may be disclosed publicly, privately or to collaborators, and what attribution, suppression, retention, deletion, NDA, audit or periodic reporting rules apply.

Please identify the applicable agreement/licence, exact permitted data products and date range, approved delivery mechanism, allowed offline storage and processing, any restrictions on automation, simulation and derived outputs, and all fees or other conditions. Please also confirm whether a no-cost route exists for this explicitly disclosed speculative/backtesting purpose. No data will be downloaded, retained, processed or used for simulation unless and until the required written authorization is received and reviewed.

If this request is outside your team's remit, please forward it to the appropriate NSE/NSE Data licensing contact or advise the correct contact channel.

Regards,  
[Full legal name]  
[Contact email and phone]  
[Institution/organization, if applicable — do not claim one if not applicable]  
[Project/repository URL]

## Authorization acceptance checklist — all required before unblocking
- [ ] Written response from an authorized NSE/NSE Data representative explicitly covers speculative swing-momentum research and historical backtesting/simulation.
- [ ] Exact permitted datasets, variants, date range and file formats are identified.
- [ ] Acquisition method is explicitly authorized; any automated collection method is expressly covered.
- [ ] Local/offline retention, backup, hashing and internal processing are expressly covered.
- [ ] PIT/security-master/ISIN reconciliation and symbol-change processing are expressly covered.
- [ ] Backtest/simulation assumptions and derived metrics/candidate outputs are expressly covered.
- [ ] Publication, redistribution, collaborator access, attribution, confidentiality, NDA, audit and reporting terms are documented.
- [ ] Fee is confirmed. If any fee applies, the project's ₹0 constraint means stop and keep the gate BLOCKED unless the user separately changes that constraint.
- [ ] Permission document is archived with issuer, authorized signatory, date, validity, scope, conditions and SHA-256; legal/contract review completed as appropriate.
- [ ] A separate gate review records PASS only for clauses explicitly authorized. Silence, generic website downloads, a research form submission, or an academic-program link is not permission.

## Current gates (unchanged; no false PASS)
| Gate | Status |
|---|---|
| NSE written authorization for declared speculative/backtest purpose | BLOCKED_NOT_ESTABLISHED |
| 145-date MII register | 145/145 BLOCKED_PERMISSION_NOT_ESTABLISHED |
| New MII raw files / receipts / SHA-256 | 0 / 0 / 0 |
| Date-specific PIT Active/Eligible rows | 0 |
| Historical session-wise ISIN continuity rows | 0 |
| Fixed Rolling Backtest | BLOCKED_NOT_RUN |
| Matured H+1 / H+3 / H+5 | NOT_RUN / NOT_VALIDATED |
| 2%–20% stock capture and Best-3 lists | NOT_VALIDATED / UNKNOWN |

## Prohibited until written authorization is reviewed
No NSE downloads, endpoint probing, scraping, automated collection, MII parsing for new acquisition, simulation/backtest, workflow dispatch, permission bypass, payment, external contact or application submission is performed by this Part. The request above is only a draft for the user to review and send.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2.0 and GCR remain unchanged. ₹0 spend. No synthetic data, guessed mappings, forward-fill, fabricated timestamps or look-ahead. UNKNOWN is neither PASS nor FAIL. No merge or production integration.
