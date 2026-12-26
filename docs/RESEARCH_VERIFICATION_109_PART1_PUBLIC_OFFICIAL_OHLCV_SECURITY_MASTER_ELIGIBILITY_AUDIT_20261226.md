# Research Verification 109 — Part-1: Public Official OHLCV & Security Master Eligibility Audit
Date: 26-Dec-2026 (Asia/Kolkata)
Priority: 100/100
Decision: PART109_1_PUBLIC_ROUTES_IDENTIFIED_BUT_INDIVIDUAL_TRADING_RESEARCH_USE_NOT_ESTABLISHED__NO_ACQUISITION

## 1. Continuity preflight and scope
- Read the default-branch Master Continuity / Acceptance Ledger through Research Verification 108 Part-89 (ledger blob SHA-1 `2676e3da527b4c8d088d22f8a2ab5125b7ffd5d4`).
- Reused Parts 23, 85, 86, 88 and 89; did not repeat the 145-date MII register arithmetic, prior MII archive extraction, 200-session file-byte checks, schema tests, or processed-panel label diagnostics.
- Current repository default branch at preflight: `main`, HEAD `c48b3ab81c067ce033d8f1fc3ea93dae88d3de1e`. Repository is public. This part is isolated on a new research branch.
- Scope: identify whether an official, zero-cost, public route can lawfully supply NSE historical OHLCV and dated security-master evidence for this individual's trading-oriented research. This is an eligibility/source-boundary audit, not a data download or a permission application.

## 2. Official source findings (checked 26-Dec-2026)
### A. Daily OHLCV / Bhavcopy
- NSE's official 28-Jul-2025 data-list PDF places Historical Reports and daily security-wise OHLC / turnover plus daily/monthly Bhavcopy archives in the first research basket, described as freely available research data: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf
- The official All Reports page exposes CM-UDiFF Common Bhavcopy Final (ZIP), other daily reports, and a dated CM-MII Security File (.gz) for NSE-listed securities: https://www.nseindia.com/all-reports
- NSE's Data-for-Research page says research data is strictly limited to academic and non-commercial use and routes applications through its research process: https://www.nseindia.com/static/research/initiatives-data-for-research
- NSE's current disclaimer says access/use/download of research-oriented data is restricted to individuals from accredited academic institutions, recognised research organisations and think tanks: https://www.nseindia.com/static/nse-disclaimer
- NSE Terms of Use prohibits systematic or automated data collection on its website: https://www.nseindia.com/static/nse-terms-of-use
- The separate paid EOD/Historical Data page lists subscription products and tariffs; it is not a zero-cost fallback for this project: https://www.nseindia.com/static/market-data/eod-historical-data-subscription

### B. Security Master / PIT membership
- The dated CM-MII Security File is visibly published as an All Reports item, but that route alone does not establish a right to bulk-collect/store it for this project, nor does it establish historical PIT eligibility semantics.
- NSE's official MII format circular identifies the historical member-side security master route and prior legacy file transition; it does not, by itself, provide project-specific authorization for this user's use: https://archives.nseindia.com/content/circulars/MSD56202.pdf
- NSE's vendor-facing data documentation describes a securities master as updated security information and a separate EOD bhavcopy; vendor-feed documentation is not evidence of an unrestricted individual research licence: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Snapshot_15_CM_v1.29.pdf
- Existing unresolved items remain unresolved: MII `DelFlg` semantics UNKNOWN; no accepted full-universe PIT active/eligible membership; per-session ISIN continuity accepted = 0; 145 MII dates remain blocked in the existing register. No status was inferred from mere file presence.

## 3. Eligibility decision
| Gate | Evidence | Result |
|---|---|---|
| Official NSE OHLCV route exists | First-basket historical report list and All Reports | SOURCE_ROUTE_FOUND |
| Official dated CM-MII security-file route exists | All Reports item | SOURCE_ROUTE_FOUND |
| Zero-price availability for all requested historical scope | First-basket list is indicative; paid EOD products are separate; exact intended-use scope unresolved | UNKNOWN |
| Individual eligibility for this user/project | Published disclaimer's institutional eligibility restriction; project is trading-oriented, not academic/non-commercial | BLOCKED_NOT_ESTABLISHED |
| Simulation/backtesting permission | No project-specific written grant; published purpose/use limits do not establish it | BLOCKED_NOT_ESTABLISHED |
| Automated collection permission | Terms of Use prohibits systematic/automated collection | NOT_PERMITTED_ON_PUBLIC_WEBSITE_ROUTE |
| Private retention / raw-file storage scope | No project-specific agreement or explicit permission | UNKNOWN |
| Public GitHub raw-data redistribution | No redistribution permission established | NOT_PERMITTED / DO_NOT_UPLOAD |
| PIT status and ISIN semantics | Prior audits leave status semantics and row-level historical coverage unresolved | UNKNOWN / BLOCKED |

**Conclusion:** Official publication routes exist, but there is no verified, legally usable zero-cost source route for this individual's trading-oriented historical simulation/backtesting and automated collection. A public download control is not a licence. Do not access, download, automate, process or backtest NSE data under the unresolved route. Do not pursue institutional application or outbound-contact steps; the user's standing constraint is to proceed only with legitimately accessible public/free official data and to preserve BLOCKED/UNKNOWN where the evidence does not support use.

## 4. Research impact / decision
- No replacement data source was promoted. BSE data, vendor documentation, current snapshots, sample files, and processed-panel diagnostics cannot be substituted for date-aligned NSE original OHLCV / PIT evidence.
- Existing technical UDiFF validator and processed-panel diagnostics remain technical/diagnostic evidence only; they do not satisfy G0, original raw-source receipt, SHA-256, PIT or per-session ISIN gates.
- Fixed Rolling Backtest remains BLOCKED / NOT_RUN on admissible original source data. Matured H+1/H+3/H+5 results and 2%–20% capture remain NOT_VALIDATED for the research acceptance objective.
- The Part-89 inventory scope discrepancy remains open: broader canonical raw-session inventory and MII-only inventory are distinct artifact families until a row-level artifact-family × date crosswalk is supplied. Do not combine their denominators.
- No code, selector, engine, factor, thresholds, data files, production logic, workflow, or source mapping changed.

## 5. Acceptance / controls
- Ledger preflight and prior-record reuse: PASS.
- Official OHLCV publication route identification: PASS (route identification only).
- Official MII publication route identification: PASS (route identification only).
- Individual intended-use eligibility: BLOCKED_NOT_ESTABLISHED.
- Lawful zero-cost historical OHLCV + PIT package for this project: NOT_ESTABLISHED.
- Automated NSE acquisition: NOT_PERMITTED_ON_PUBLIC_WEBSITE_ROUTE.
- Raw-byte receipts / new SHA-256: NOT_RUN; no raw data acquired.
- PIT active/eligible membership and sessionwise ISIN: BLOCKED.
- Fixed Rolling Backtest and matured outcome acceptance: NOT_VALIDATED.
- External contact, application, NSE login/download, endpoint probing, raw processing, backtest, workflow dispatch, production change, merge and spend: NONE. Spend INR 0.

## 6. Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56 × 12 = 672), IPO-PLX V2 and separate GCR track unchanged. No synthetic data, guessed mappings, forward-fill, fabricated timestamps, look-ahead or proxy substitution. UNKNOWN is neither PASS nor FAIL. No external contact or institutional-permission route.

## 7. Next admissible action
Stop repeated NSE permission/source retries. The next work may proceed only on already-held, legitimately accessible public/free official data with explicit source/usage scope, raw receipts, publication-vintage metadata and SHA-256. If no such admissible NSE dataset exists, retain the NSE-dependent acceptance gates as BLOCKED/UNKNOWN; do not manufacture a substitute or claim completion.
