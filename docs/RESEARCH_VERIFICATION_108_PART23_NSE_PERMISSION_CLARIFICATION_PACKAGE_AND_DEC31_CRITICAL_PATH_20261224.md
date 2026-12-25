# Research Verification 108 — Part-23: NSE Permission Clarification Package & 31-Dec Critical Path
**Date:** 24-Dec-2026 (Asia/Kolkata)  
**Priority:** 100/100  
**Decision:** PART23_NON_SUBMITTED_PERMISSION_CLARIFICATION_PACKAGE_PREPARED__NO_EXTERNAL_CONTACT__G0_REMAINS_BLOCKED

## 1. Mandatory continuity preflight
- Re-read Master Continuity / Acceptance Ledger on `main`; pre-Part-23 blob SHA: `73608766c4148ae682ad33f9d8c6a54d1a316a2f`.
- Re-read Part-22 G0 policy adjudication and Parts 107-69, 108-Part-3, 125, 127, 128 and 131 relevant records.
- Reused prior dataset-basket classification, current eligibility finding, UDiFF 34-column sample schema, validator and 18-test CI evidence. No repeated tests, archive inventory, data acquisition or code mutation.
- No existing NSE permission-clarification draft was found in the targeted repository search.
- Official NSE sources rechecked on 24-Dec-2026: Data for Research page; Data Seeking Request Form; NSE Data Sharing & Usage Policy; NSE Disclaimer; NSE Terms of Use; NSE research-data basket PDF; NSE UDiFF Formats & Formats page.

## 2. Reconciled source-by-source access map
| Dataset / route | Public-source classification | Project decision |
|---|---|---|
| Ordinary daily reports / All Reports (including daily OHLC, Bhavcopy, Market Activity and mode-of-trading reports listed in research basket) | Listed in the first basket of research data; individual report availability is not a blanket grant for speculative simulation or automated collection | Dataset-specific use remains UNKNOWN; no collection for this project until clarified |
| Historical EOD bulk data over 2GB | Separately listed as voluminous / chargeable | EXCLUDED under ₹0 constraint unless written zero-fee approval is granted |
| Raw Data For Research portal | Search-indexed as CSV EOD datasets for academic and market research; portal terms/eligibility and exact output not directly verified | UNKNOWN; no login/selection/download |
| CM-UDiFF Bhavcopy ZIP / DAT | Current public All Reports formats; legacy CSV discontinued | Existing sample/schema validator PASS; this is technical readiness only, not data-use permission |
| MII Security File / MII daily status fields | Official source route and some schema evidence exist; exact MII-specific `PrtdToTrad` 0/1 and `DelFlg` semantics and source receipt provenance remain unresolved | PIT membership BLOCKED |
| Corporate disclosures / financial results / corporate actions | Public disclosure routes exist; downstream storage/reuse and dataset-specific terms need separate source-level adjudication | Do not treat them as licensed for bulk collection or simulation by default |

Official NSE's research data list distinguishes the freely available first basket from a separate >2GB chargeable basket. The first basket includes historical reports, daily OHLC/turnover and daily/monthly Bhavcopy archives; the separate chargeable basket lists voluminous historical EOD datasets. This distinction does not remove the NSE eligibility, intended-use, website Terms, or source-specific agreement conditions.
The Data for Research route states academic and non-commercial use only. NSE's disclaimer further describes eligibility restrictions for accredited academic institutions, recognised research organisations and think tanks. The project record does not establish such affiliation or approval, and the project's trading-oriented/speculative objective is materially different from ordinary academic/policy research.

## 3. Prepared clarification package — NOT SUBMITTED
### A. Exact questions NSE must answer
1. Can an individual (not currently evidenced as affiliated with an accredited academic institution, recognised research organisation or think tank) obtain any lawful ₹0 access to the specific first-basket daily reports listed in the 28-Jul-2025 data list?
2. Is a personal, trading-oriented stock-momentum research project intended to support prospective stock-selection decisions and historical strategy evaluation eligible for any research-data route? The purpose is disclosed honestly; it must not be represented as academic/policy research.
3. Does the website Terms' simulation restriction apply to each of the listed first-basket downloadable daily reports, and is there any separate written exception/permission route for internal historical backtesting?
4. Is manual single-report download permitted for this use? Is systematic/automated retrieval permitted only with separate express written consent? If so, what precise application/contract covers it?
5. May raw files be stored privately for reproducibility? May hashes, schema summaries and derived non-reconstructive metrics be retained?
6. May any raw NSE data be stored in the project's currently public GitHub repository? Default answer in this project is NO unless NSE explicitly permits public redistribution in writing; otherwise keep raw bytes out of public GitHub.
7. What exact datasets, fields, segments, date ranges, size thresholds, fees/waivers, NDA, retention period, audit, progress reporting and deletion requirements apply?
8. If this project is ineligible, please confirm that outcome and identify any permitted alternative route (if one exists), without assuming that the 2GB threshold creates an individual entitlement.

### B. Draft email / form narrative (review copy only)
**To:** nseri@nse.co.in  
**Subject:** Eligibility and permitted-use clarification for individual NSE market-data research project — no data request pending eligibility confirmation

Dear Economic Policy & Research Team,

I am seeking written clarification before accessing, downloading, storing or processing any NSE market data for the project described below.

**Project:** PRECISION-WIRES V11.3 — an individual NSE equity-market research and software project studying possible 1–5 trading-session stock-price movements and evaluating historical strategy rules. The project is trading-oriented and may inform personal stock-selection decisions. It is not being represented as commissioned academic or policy research, and I am not claiming affiliation with an accredited academic institution, recognised research organisation or think tank.

Before submitting any formal data request, could NSE please clarify:

1. Whether an individual in this position is eligible for any of the first-basket research datasets at zero cost;
2. Whether this trading-oriented/speculative research purpose is permitted at all under the research-data initiative or any other NSE route;
3. Whether the Terms of Use restriction on simulation/backtesting applies to the specific downloadable daily reports (including daily Bhavcopy/OHLC/turnover and MII security files), and whether a separate written permission can authorise internal backtesting;
4. Whether manual one-file access and systematic/automated retrieval have different permission requirements;
5. Whether private retention of raw files and retention of hashes/derived metrics are permitted, and whether any public GitHub storage or redistribution is prohibited;
6. The applicable datasets, size limits, fees or waiver conditions, agreement/NDA, reporting and retention/deletion obligations.

I will not access restricted data, automate downloads, conduct simulation/backtesting, or redistribute NSE data unless the applicable permission and scope are confirmed in writing. If this project or its intended use is not eligible, please confirm that clearly; I will keep the affected data use excluded.

Thank you for your guidance.

Regards,  
[Full legal name]  
[Country]  
[Email address]  
[Institution — enter actual affiliation only; if none, write “Independent individual; no institutional affiliation”]  
[Project contact details — optional unless required]

**Submission state:** NOT SUBMITTED. Recipient, sender identity, institution field and user approval must be confirmed before any external contact. This draft does not assert institutional eligibility or permission.

### C. Form-field completion guard
- First/Last name, email, country: user must supply/confirm exact legal/contact details.
- Institution: never invent. If no affiliation, disclose “Independent individual; no institutional affiliation” and ask whether form submission is appropriate before proceeding.
- Project title: use exact project title above.
- Objective / market relevance: use the honest paragraph above; do not remove trading-oriented or speculative purpose.
- Type of data sought: select only the exact reports confirmed as eligible; do not select tick-by-tick unless specifically justified and approved.
- Data justification and period: list exact missing sessions / exact date range only after the route and permitted use are confirmed.
- Email verification / submit: do not click or submit without separate user approval.

## 4. Hard blockers and what can be done by 31-Dec-2026
| Workstream | Verified current state | Critical-path action |
|---|---|---|
| G0 NSE permission / intended-use / retention | BLOCKED_NOT_ESTABLISHED | User must confirm identity/affiliation and separately authorise external contact; NSE must provide written scope |
| Canonical NSE raw sessions | 198/200; two exact originals missing (2026-02-01, 2026-11-08) | Only acquire if written permission covers route, purpose and storage; preserve bytes/receipt/hash/DATE1 |
| PIT MII / ISIN | Accepted PIT rows 0; MII field semantics and exact receipt provenance unresolved | Obtain official member-side Annexure-10/MSD55276/MSD56654 or official MII codebook; no guessed mapping |
| UDiFF technical validator | Sample/schema PASS; 18/18 isolated tests PASS; no 2026 raw payload acceptance | Reuse; do not rebuild or repeat |
| Fixed rolling backtest | BLOCKED / NOT_RUN | Only after all data, PIT, permission and exact-session acceptance gates pass |
| V11.4 matured behavioural selector | NOT_VALIDATED | Only score fully matured, independently reconciled outcomes; H+3 state calibration requires ≥50 matured observations/state |
| GCR | Separate track; no evidence in this task changes its country gates | Continue only from its own latest ledger and source/vintage acceptance queue |

### 31-Dec execution sequence
- **24-Dec:** Part-23 clarification package and source matrix prepared; no external contact.
- **25-Dec:** User confirms actual institutional status/contact details and explicitly approves or declines external contact. If no affiliation, do not claim eligibility.
- **26-Dec:** If approved by user, submit only the truthful clarification request; await written response. No assumption that NSE will respond by deadline.
- **27-Dec:** If written permission arrives, independently check issuer, recipient, scope, dataset names, purpose, access mode, retention, simulation, dates, expiry, fee and NDA; otherwise keep G0 BLOCKED.
- **28–29-Dec:** Only if G0 and each relevant dataset gate PASS, process permitted original files with exact receipt, bytes, SHA-256, DATE1, duplicates and PIT identity/status QA; otherwise mark BLOCKED.
- **30-Dec:** Only if raw/PIT acceptance passes, run bounded fixed rolling backtest with frozen policy and independently reconcile matured H+1/H+3/H+5 outcomes; no backfill of missing labels.
- **31-Dec:** Freeze evidence, QA, limitations and final engine/workstream status. Any gate not passed remains BLOCKED/UNKNOWN; do not force a 100% completion claim.

## 5. No-go rules and invariants
- No external email, application, form submission or acceptance of terms was performed.
- No NSE download, automated collection, endpoint probe, raw processing, simulation or backtest was performed.
- No public GitHub raw-data storage unless expressly permitted in writing.
- No paid licence/API, no spend (₹0), no synthetic data, guessed mappings, fabricated timestamps, forward-fill, look-ahead or third-party mirror substitution.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR are unchanged.
- UNKNOWN is neither PASS nor FAIL. A prepared request is not permission; an email sent is not permission; a response must be evaluated before G0 can change.

**Final decision:** A review-ready, truthful, non-submitted NSE clarification package and deadline critical path are prepared. This is a completed documentation task only. It does not resolve G0, recover the two missing raw sessions, establish PIT membership, or validate the backtest.
