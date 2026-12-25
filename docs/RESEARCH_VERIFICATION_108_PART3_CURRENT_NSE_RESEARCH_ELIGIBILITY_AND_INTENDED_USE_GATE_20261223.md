# PRECISION-WIRES V11.3 — Research Verification 108, Part-3
Date: 23-Dec-2026 (Asia/Kolkata)
Priority: 100/100 — current NSE research-access eligibility and intended-use gate delta audit

Decision: PART3_CURRENT_NSE_RESEARCH_ACCESS_IS_INSTITUTIONALLY_RESTRICTED_AND_EXCLUDES_SPECULATIVE_PURPOSES__PROJECT_ELIGIBILITY_AND_WRITTEN_PERMISSION_NOT_ESTABLISHED__NSE_SIMULATION_AND_AUTOMATED_COLLECTION_REMAIN_BLOCKED

## 1. Mandatory continuity preflight
- Re-fetched default-branch Master Continuity Acceptance Ledger; pre-Part-3 blob SHA: e0a05382af1e2dc981558258f1c767c070e877e5.
- Re-read Part-2 report and QA (report blob 95b607fa37cbac611357be36c42f716ead2d775d; QA blob 0bd20d038ffcbc0d1508f85ddb180a5b842c047f).
- Re-read Part-12, Part-29, Part-41, Part-49, Part-90, Part-91 and Part-99 evidence where available. Reused Part-91 4/4 schema/composite-key PASS, Part-97 corrected PrtdToTrad=2 meaning, Part-98 dual-label boundary, Part-99 ISO source-chain finding, and Part-2 dual-label page inspection.
- Reused existing Library source-permission register and Part-29/Part-12 QA. No duplicate broad Library search, no payload reparse/rehash, no Engine A–E or CORE-672 rebuild.

## 2. New current official-source delta
A fresh web check on 23-Dec-2026 found the following official NSE pages:
- NSE Terms of Use (current search-indexed copy; crawled this week): clause 8 states website/app content must not be used for gaming, virtual trading or simulation activities; clause 9 prohibits systematic or automated data collection including scraping, data mining, extraction and harvesting.
- NSE Disclaimer (current search-indexed copy; crawled this week): no-cost research-oriented data is expressly described as not including data for commercial, speculative or investigative purposes; access/use/download is restricted to individuals from accredited academic institutions, recognized research organizations and think tanks; applicable NSE terms remain binding; NDA and periodic usage reporting may be required.
- NSE Data for Research page (updated 04-Nov-2026): access is for approved research projects and is strictly limited to academic and non-commercial use; a formal Data Seeking Request Form is the stated application route.
- NSE Data for Analytics page (updated 04-Nov-2026): Data Room access requires research proposals and independent external committee approval; the described grant provides time-bound access.
- NSE Data Sharing & Usage Policy: research requests are routed through EPR and provided under applicable pricing/underlying documentation; non-commercial users/researchers must have use limitations set out in underlying documentation and sign confidentiality declarations.

## 3. Intended-use compatibility assessment
Project objective: identify NSE stocks with 2%–20% swing-momentum potential over 1–5 sessions, and evaluate historical strategy performance using rolling backtests.
- This is a trading-oriented/speculative research purpose, not established academic/policy research.
- The current no-cost NSE research-data eligibility language explicitly excludes speculative purposes and limits access to accredited institutions / recognized research organizations / think tanks.
- The NSE Data for Research route is expressly academic and non-commercial, with approval/application requirements.
- The NSE website Terms separately prohibit simulation use and systematic/automated collection without authorization.
- No project-specific written permission, executed agreement, NDA, institutional eligibility, approved research proposal, Data Room grant, or other overriding source-specific licence is present in the reviewed project record.
- This is a conservative evidence/permission gate, not a legal opinion. It does not declare every NSE public disclosure unusable under every possible legal basis; a source-specific legal/permission basis would have to be evidenced before changing the decision.

## 4. Decision matrix
| Requirement | Current evidence | State |
|---|---|---|
| Public All Reports catalogue and dual MII labels | Official page + Parts 2/98/100 | PASS — publication only |
| Free NSE research-data access for this user/project | Institutional eligibility not evidenced | UNKNOWN / NOT ESTABLISHED |
| Intended swing-momentum/speculative purpose within free research category | Disclaimer expressly excludes speculative purpose | NOT ESTABLISHED; material incompatibility |
| Approved academic/non-commercial research project | No approval/application evidence | NOT ESTABLISHED |
| Written permission for simulation/backtest | None in project record | BLOCKED |
| Permission for systematic/automated collection | None in project record | BLOCKED |
| NSE MII exact report-label receipt for Part-91 payloads | Still absent | UNKNOWN |
| Original Annexure-10 / MSD55276 / MSD56654 bytes | Still absent | NOT_RECOVERED |
| MII PrtdToTrad=2 | Officially verified by Part-97 / MSD67344 | VERIFIED |
| MII PrtdToTrad=0/1 | No accepted official value definitions | UNKNOWN |
| MII DelFlg N/Y | No accepted MII-specific codebook | UNKNOWN |
| Accepted full-universe PIT rows | 0 | BLOCKED |
| Full PIT Decision Ledger | Not built | BLOCKED_NOT_BUILT |
| V11.4 | Not admissible | BLOCKED_NOT_ADMISSIBLE |
| Fixed Rolling Backtest / 2%-20% accuracy | Not run / not validated | BLOCKED / UNKNOWN |

## 5. High-impact work allowed under current constraints
- Permission-independent documentation and static code/QA contract review only.
- Reuse already-accepted raw file/schema/hash evidence without reprocessing it for simulation.
- Preserve all unresolved gates as UNKNOWN/BLOCKED.
- Do not download, scrape, probe, harvest, or process NSE website data for this backtest while the current use/permission conflict remains unresolved.
- Do not use a user-performed download as a substitute for downstream-use permission.
- Do not contact NSE, apply to a research programme, accept a paid licence, or initiate an external request under the current no-contact/₹0 project constraints.
- Do not substitute third-party data, mirrors, guessed mappings, synthetic records or unlicensed market data.

## 6. Exact unblock conditions
A future permission-gate change requires an existing authoritative written permission/licence or user-authorized permission route whose scope explicitly covers:
1. the specific datasets (including MII/security master, Bhavcopy/price-volume, corporate actions and any derived records);
2. this project's intended trading-oriented/speculative research purpose;
3. historical simulation/backtesting and prospective stock-selection decision support;
4. manual vs systematic/automated retrieval;
5. storage, retention, hashing, transformations and derived outputs;
6. publication, redistribution, external sharing and any model-training use;
7. eligible user/entity identity, institutional status, dates, NDA and reporting conditions.

Until every applicable scope item is evidenced, do not mark permission PASS. A general "free research data up to 2GB" statement is not sufficient.

## 7. Invariants and non-actions
- Spend INR 0; no paid API, subscription or licence.
- No external contact or application.
- No NSE download, automated collection, endpoint probe or raw processing.
- No test execution, code change, workflow dispatch, merge or backtest.
- No production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E or IPO-PLX V2 changes.
- No synthetic data, fabricated receipt/timestamp, guessed mapping, forward-fill or date relabelling.
- UNKNOWN is neither PASS nor FAIL.

## 8. Sources checked
- NSE Terms of Use: https://www.nseindia.in/static/nse-terms-of-use
- NSE Disclaimer: https://www.nseindia.in/static/nse-disclaimer
- NSE Data for Research: https://nseindia.in/static/research/initiatives-data-for-research
- NSE Data for Analytics: https://www.nseindia.in/static/research/initiatives-data-for-analytics
- NSE Data Sharing & Usage Policy: https://nseindia.in/static/market-data/nse-data-policy
- Prior accepted project reports: Part-12, Part-29, Part-41, Part-49, Part-90, Part-91, Part-97, Part-98, Part-99, Part-100 and 108 Part-2.

Final status: PART-3 POLICY/ELIGIBILITY DELTA AUDIT COMPLETE; PROJECT PERMISSION NOT ESTABLISHED; NSE WEBSITE SIMULATION/AUTOMATED COLLECTION AND FIXED BACKTEST REMAIN BLOCKED.
