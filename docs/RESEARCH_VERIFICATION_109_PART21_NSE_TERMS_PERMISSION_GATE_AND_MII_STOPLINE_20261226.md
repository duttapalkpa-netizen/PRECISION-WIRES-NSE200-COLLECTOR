# PRECISION-WIRES V11.3 — Research Verification 109 Part-21
Date: 2026-12-26 (Asia/Kolkata)
Mode: HIGH-IMPACT EVIDENCE-FIRST; ₹0; research-only; no backtest.

## 1. Mandatory preflight
- Re-read main Master Continuity Ledger. Preflight blob SHA-1: 4f51b62ed5bb39e5bb8f5cc43ab3b3fce386805b.
- Latest preflight commit: 42cb3256bb9a31f05949234c4b3037c792359817.
- Part-18/19/20 accepted raw QA and identity evidence reused; no rehash/re-download.

## 2. New primary-source governance evidence
Official NSE Terms of Use page (updated 15-Dec-2026):
https://www.nseindia.in/static/nse-terms-of-use
Relevant clauses:
- Clause 8: NSE content is NSE property; copying/storing/reproducing/distributing without prior written permission is restricted, except content available for download under the stated conditions. It also states website data/content shall not be used for gaming, virtual trading or simulation activities.
- Clause 9: systematic or automated data collection (including scraping, data mining, extraction and harvesting) on or in relation to the website/mobile app is prohibited.
Official NSE Data Sharing & Usage Policy:
https://www.nseindia.in/static/market-data/nse-data-policy
The policy describes market-data access through a subscriber process and relevant agreement; use, handling and dissemination restrictions are set out in that agreement. This is additional context, not proof that any particular free downloadable report has a specific license.
Official NSE All Reports page:
https://betanseapi.nseindia.com/all-reports
Current page lists the NSE Listed MII report label. It is a current page snapshot and does not supply a verified historical 19/20-Nov payload-specific receipt or variant binding.
Official NSE Circular NSE/MSD/60315 (19-Jan-2024):
https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
Establishes daily website dissemination of the CM MII file with date-based basename.
Official NSE Circular NSE/MSD/67344 (28-Mar-2025):
https://nsearchives.nseindia.com/content/circulars/MSD67344.pdf
Page 3 distinguishes the two MII report populations and their website display labels. This does not bind an existing payload to one population.

## 3. Part-21 decision: collection/simulation permission gate
The project’s stated use includes systematic historical research and backtesting/simulation. The currently published NSE Terms expressly prohibit systematic/automated website data collection and state that website data/content must not be used for simulation activities. The terms also restrict copying/storage absent applicable permission, subject to the stated download exception.
- No automated collection, scraping, or direct payload download is initiated.
- No use of web-sourced NSE data in a new simulation/backtest is initiated.
- No written permission or relevant subscriber agreement is established in this evidence set.
- Therefore project-specific lawful/contractual permission for the proposed MII collection and backtest use remains BLOCKED_NOT_ESTABLISHED. This is a governance gate, not an assertion that NSE did not publish the data or that every manually downloadable file is necessarily prohibited.
- User has previously excluded institutional application/outbound contact as a prerequisite. No such contact or application is initiated; the research plan retains BLOCKED where permission is required.

## 4. Identity and cohort evidence
- Official NSE Circular CML75748 (14-Aug-2026), effective 17-Aug-2026, Annexure row 132 records VIRAT / EQ / INE467D01017:
  https://nsearchives.nseindia.com/content/circulars/CML75748.pdf
- Official NSE Circular CML77472 (17-Nov-2026) confirms VIRAT → BRAHMVIRAT effective 19-Nov-2026 and says the issuer is in Permitted to Trade category; it does not state ISIN or new series:
  https://nsearchives.nseindia.com/content/circulars/CML77472.pdf
- Part-18's independently SHA-256-verified dated NSE CM Bhavcopies show BRAHMVIRAT / BE / INE467D01017 on 19 and 20-Nov-2026. Hashes reused, not recomputed: 19-Nov d05c39d1e6510cc2539141e57f3e548617b2892354f5cd765258faccffedaa4d; 20-Nov 627df3757f5c6d1aa5ba8f3ad8db623fb5334f9620d64f1cf1a1533835de2ac3.
- This is a bounded official CM identity chain PASS. It does not prove MII report population or MII series binding.
- Part-20's official MII report-family distinction remains valid. Per-payload 19/20-Nov All Reports receipt/response metadata remains UNKNOWN.
- MII PrtdToTrad 0/1 semantics UNKNOWN; MII DelFlg Y/N semantics UNKNOWN; MII-vs-CM series binding UNKNOWN.

## 5. Library evidence recheck
- MISSING_MII_COLLECTION_REGISTER_145_20261225.csv records 19-Nov row 144 as NOT_DOWNLOADED / NOT_GENERATED / NOT_TESTED / NOT_VERIFIED, with collection status BLOCKED_PERMISSION_NOT_ESTABLISHED and decision NO_DOWNLOAD_NO_RECEIPT_NO_RAW_BYTES. Its note cites the Terms of Use and says no download was attempted. The register's 20-Nov row is also not evidence of a verified payload receipt.
- PART90_ARTIFACT_FAMILY_DATE_CROSSWALK_200.csv confirms for 19-Nov the CM security Bhavcopy is present with reused PASS, while the corresponding MII artifact is MISSING_NOT_COLLECTED and the crosswalk decision is SEPARATE_ARTIFACT_FAMILIES_NO_SUBSTITUTION. For 20-Nov it records prior direct hash evidence but receipt unverified/missing and variant unverified. Bhavcopy cannot substitute for MII.
- Security_File_2026-11-19.csv contains BRAHMVIRAT / BE on 19-Nov; this is the dated Security/Bhavcopy family, not MII.

## 6. Status
PASS:
- Ledger preflight.
- Official NSE terms page retrieved and clauses 8/9 reviewed.
- Official NSE Data Sharing & Usage Policy located.
- Official NSE All Reports current page located; confirms current NSE Listed MII display label only.
- BRAHMVIRAT official CM identity chain PASS_REUSED from Parts 18/20.

BLOCKED / UNKNOWN:
- Project-specific permission for systematic collection and simulation/backtest use: BLOCKED_NOT_ESTABLISHED.
- MII 19/20-Nov population-specific receipts and response binding: UNKNOWN / NOT_FOUND_IN_BOUNDED_LIBRARY_SEARCH.
- MII PrtdToTrad 0/1 semantics: UNKNOWN.
- MII DelFlg Y/N semantics: UNKNOWN.
- MII-vs-CM series binding: UNKNOWN.
- Minimum-cohort MII PIT admission: BLOCKED.
- Full-universe PIT accepted rows: 0.
- Historical per-session ISIN accepted: 0.
- Full PIT Decision Ledger: BLOCKED / NOT_BUILT.
- G0: BLOCKED_NOT_ESTABLISHED.
- Backtest: NOT RUN.

NOT DONE:
- No MII download, scraping, automated collection, raw processing, rehash, simulation, backtest, workflow dispatch, external contact, institutional application, production edit, merge or spend.

## 7. Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2 and GCR unchanged. No synthetic data, guessed mappings, fabricated timestamps, forward-fill or look-ahead leakage. ₹0. UNKNOWN is neither PASS nor FAIL.
