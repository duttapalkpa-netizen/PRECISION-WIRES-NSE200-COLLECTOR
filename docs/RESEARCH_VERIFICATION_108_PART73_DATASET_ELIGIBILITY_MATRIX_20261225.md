# Research Verification 108 — Part-73 Official Dataset Eligibility Matrix (25-Dec-2026)

## Decision
PART73_OFFICIAL_SOURCE_MATRIX_CREATED__PUBLIC_REPORTS_IDENTIFIED__AUTOMATED_COLLECTION_EXCLUDED__OFFLINE_BACKTEST_USE_REMAINS_UNRESOLVED__NO_MARKET_DATA_ACQUIRED

## Preflight
- Re-read Part-72 report and continuity addendum. Parent commit: `138ebd0d7ee0b66b6b15033b3dd3f60d2aef54ac`.
- New isolated branch: `research/part73-dataset-eligibility-matrix-20261225`.
- No PASS task repeated; no production change, merge, download, endpoint probe, external contact, spend or backtest.

## Controlling regulatory distinction
SEBI Circular SEBI/HO/DEPA-III/DEPA-III_SSU/P/CIR/2022/25 (25-Feb-2022) directs that data provided pursuant to regulatory reporting/disclosure mandates in the public domain be free to view and download in the prescribed format, and usable for value-addition purposes.
Source: https://www.sebi.gov.in/legal/circulars/feb-2022/approach-to-securities-market-data-access-and-terms-of-usage-of-data-provided-by-data-sources-in-indian-securities-market_56420.html

SEBI Circular SEBI/HO/DEPA-II/DEPA-II_SRG/P/CIR/2024/178 (20-Dec-2024) distinguishes (a) public First Basket data, including data already publicly available on MII websites and regulatory reporting/disclosure data, from (b) non-public Second Basket data. For additional voluminous data under the First Basket that cannot be placed on websites, it provides a reasonable free amount up to 2GB/researcher/year where no extra computation is needed; further processing/value addition may be charged on a cost basis. This is not a blanket promise that any bespoke extract or every historical file is free.
Source: https://www.sebi.gov.in/legal/circulars/dec-2024/policy-for-sharing-data-for-the-purpose-of-research-analysis_90088.html

NSE All Reports currently visibly lists Full Bhavcopy and Security Deliverable data, CM-UDiFF Common Bhavcopy Final (ZIP), and two CM-MII Security File variants (NSE-listed; NSE-listed and BSE-exclusive). This is evidence of public website publication and downloadable UI controls, not a blanket legal opinion on every downstream use.
Source: https://www.nseindia.com/all-reports

NSE Circular NSE/MSD/60315 (19-Jan-2024) states CM MII security files are disseminated daily on NSE website at All Reports, with filename pattern `NSE_CM_security_ddmmyyyy.csv.gz`.
Source: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf

NSE Circular NSE/CMTR/53595 (08-Sep-2022) says daily security-wise Open, High, Low, Close, traded quantity and value information is published on the website, including PR Bhavcopy ZIP and Market Activity CSV, through All Reports.
Source: https://nsearchives.nseindia.com/content/circulars/CMTR53595.pdf

NSE's Data Sharing & Usage Policy governs market-data products supplied to subscribers under relevant agreements and contains subscriber restrictions including redistribution limitations. Do not conflate paid/subscribed products with the public regulatory-disclosure downloads above.
Source: https://www.nseindia.com/static/market-data/nse-data-policy

## Dataset-by-dataset matrix
| Project data requirement | Official evidence | Public-download classification | PIT/backtest readiness | Part-73 decision |
|---|---|---|---|---|
| Daily OHLC / price-volume | SEBI 2022 public disclosure principle; NSE CMTR/53595; All Reports | PUBLIC_DISCLOSURE_DOWNLOAD_BASIS for the listed report/file; manual UI download only pending page-specific terms | OHLC supports price-path tests but does not establish historical universe membership or ISIN continuity | CONDITIONAL_PUBLIC_SOURCE |
| NSE CM-UDiFF Common Bhavcopy Final ZIP | NSE All Reports lists daily final ZIP; public page offers download | PUBLIC_WEBSITE_DOWNLOAD_BASIS; use exact dated report and retain source receipt | Candidate OHLC/volume input; schema/version and completeness validation still required | CONDITIONAL_PUBLIC_SOURCE |
| Full Bhavcopy and Security Deliverable CSV | NSE All Reports lists file by date | PUBLIC_WEBSITE_DOWNLOAD_BASIS; page/file-specific conditions apply | Deliverable fields may support diagnostics; not a substitute for OHLC PIT universe | CONDITIONAL_PUBLIC_SOURCE |
| CM-MII Security File — NSE listed | NSE All Reports + NSE/MSD/60315 daily website dissemination | PUBLIC_WEBSITE_DOWNLOAD_BASIS; manual UI route only | Daily MII candidate for identity/status fields; field semantics, historical coverage, delisting flags and date-specific eligibility need independent validation | CONDITIONAL_PUBLIC_SOURCE; PIT_NOT_ESTABLISHED |
| CM-MII Security File — NSE listed and BSE-exclusive | NSE All Reports explicitly lists second variant; same circular nomenclature | PUBLIC_WEBSITE_DOWNLOAD_BASIS; variants must be separately distinguished by report label and exact retrieved bytes | Must not merge with NSE-only file; schema and identity overlap/difference require QA | CONDITIONAL_PUBLIC_SOURCE; PIT_NOT_ESTABLISHED |
| Security master / dated symbol and ISIN history | Daily MII publication is evidenced; a current file is not a historical change register | Public daily file route is evidenced where listed; historical continuity is not thereby proven | Current MII cannot alone establish past membership, prior symbol or uninterrupted ISIN mapping | PARTIAL_SOURCE; HISTORICAL_CONTINUITY_UNKNOWN |
| Historical daily Active/Eligible universe | No reviewed public source in this pass establishes the full dated membership series and rule semantics | NOT_ESTABLISHED | Mandatory before PIT backtest | BLOCKED_NOT_FOUND |
| Original listing/name-change circulars | NSE archive circulars and issuer-specific circular PDFs are publicly discoverable | Per-document public availability must be captured individually | Evidence needed for effective dates and symbol/ISIN bridges | PARTIAL; 34-mapping evidence register remains open |
| Research-only/non-public bespoke extracts | NSE Data for Research page limits its programme to academic/non-commercial; SEBI 2024 policy separately describes data-seeking route | Not equivalent to public All Reports; eligibility and any fees/terms must be confirmed | Not accepted as ₹0 source without written confirmation | NOT_APPROVED |

## Four legal/operational gates remain distinct
A. **Publication gate:** PASS only for the exact report visibly listed as publicly downloadable or specifically mandated by cited circular.
B. **Acquisition gate:** only manual user-facing download from the official page is considered in this route; automated scraping, harvesting, endpoint probing or bypass remain AVOID/BLOCKED under NSE Terms clause 9.
C. **Retention/processing gate:** private local retention, parsing, hashing and internal processing remain subject to applicable page-specific terms; no public repository upload or redistribution.
D. **Backtesting-use gate:** unresolved. SEBI's public-disclosure/value-addition direction supports a legitimate research basis, but NSE Terms clause 8 separately uses "simulation activities" without defining whether private offline historical research backtesting is included. This report does not claim either categorical prohibition or clearance.

NSE Terms: https://www.nseindia.com/static/nse-terms-of-use
NSE All Reports: https://www.nseindia.com/all-reports

## Exact safe operating rule
- Do not treat every public file as a blanket licence for all uses.
- Do not treat the special academic research-data programme as the only route to every public disclosure file.
- Do not scrape, automate, probe endpoints or bypass controls.
- Preserve exact official page URL, displayed report label, trading date, manual retrieval timestamp, original filename, byte count and SHA-256 for any file acquired after its exact page terms are checked.
- Keep raw files private; no public redistribution.
- Do not execute market-data rolling backtests until Gate D is resolved by a qualified legal interpretation or explicit written clarification from NSE. The purpose is to make the rolling backtest lawful, not abandon it.

## Backtest methodology preserved
Entry = next_open; target test = intraday_high; stop = 3%; no-target exit = horizon_close. Targets +2/+5/+10/+15/+20; horizons H+1..H+5 under the established matrix. PIT dated membership and session-wise symbol/ISIN continuity must be independently established. H+3 State requires >=50 fully matured observations per State or UNKNOWN. No synthetic market data, forward-fill, guessed mapping, fabricated timestamps or look-ahead.

## Status
- Official source matrix: DOCUMENTATION_PASS (Part-73 scope only).
- Public source publication evidence: FOUND for listed All Reports datasets.
- Dataset-specific terms/retention: CONDITIONAL / NOT FULLY REVIEWED.
- Automated acquisition: AVOID/BLOCKED.
- PIT historical Active/Eligible: 0 accepted rows; BLOCKED_NOT_ESTABLISHED.
- Historical session-wise ISIN continuity: 0 accepted rows.
- Raw files/receipts/SHA-256 acquired in Part-73: 0/0/0.
- Market-data rolling backtest: BLOCKED_PENDING_GATE_D; NOT_RUN.
- Matured H+1/H+3/H+5 and 2%–20% capture: NOT_VALIDATED.
- External request sent: NO.
- Spend: ₹0.

## Next highest-impact action
Create the narrowly scoped legal-interpretation request and a source-specific manual-download receipt protocol, then prepare code-only regression tests for schema/date alignment/next_open/intraday_high/3% stop/horizon_close/leakage. Do not acquire data or execute market backtesting until the user's strict legal-safety condition is met.

## Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E, IPO-PLX V2.0 and GCR unchanged. No merge, production integration, payment or external contact. UNKNOWN is neither PASS nor FAIL.
