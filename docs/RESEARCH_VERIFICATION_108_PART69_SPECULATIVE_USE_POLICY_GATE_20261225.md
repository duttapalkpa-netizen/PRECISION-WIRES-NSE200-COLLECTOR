# PRECISION-WIRES V11.3 — Research Verification 108, Part-69
Date: 2026-12-25 (Asia/Kolkata)
Priority: 100/100 — adjudicate the exact NSE data-use gate before any MII download or backtest
Branch: `research/part69-speculative-use-policy-gate-20261225`
Base Part-68 head: `ec2155bd27656ffa334b1d3727b8f59b25407ca8`

## 1. Mandatory continuity preflight
- Reused Part-68 report and QA from `research/part68-primary-pdf-mii-pit-g0-gates-20261225`; Part-68 report blob: `8b4be5284d71d743bb0ae79186078f20483b6722`; QA blob: `e06368e5e5c37c61e443da8670b8a13bb4f85feb`.
- Part-68 established: 8 issuer NSE circular PDF content references, but no complete 34-document binary/receipt acceptance; 0 new daily MII files/receipts/hashes; historical session ISIN continuity accepted 0; dated Active/Eligible PIT rows accepted 0; MII full schema semantics BLOCKED/UNKNOWN; G0 BLOCKED; fixed rolling backtest BLOCKED/NOT_RUN.
- Reused the 145-date MII register decision: all 145 rows `BLOCKED_PERMISSION_NOT_ESTABLISHED`; no raw MII payloads or receipts.
- No PASS task was repeated. No NSE endpoint probing, automated acquisition, raw-data processing, workflow dispatch, backtest, production change, merge or spend.

## 2. New official policy adjudication
Official NSE disclaimer (page updated 15-Dec-2026):
- It defines no-cost research-oriented data as data **not including commercial, speculative or investigative purposes**; access is subject to NSE terms.
- It restricts access/use/download of research-oriented data to individuals from accredited academic institutions, recognized research organizations and think tanks. NDA and periodic research-progress reporting may also be required by NSE.
Official NSE Website Terms of Use:
- Clause 8 restricts copying/storing/reproducing website data without prior written permission (subject to the stated downloadable-content condition) and says website data/content shall not be used for gaming, virtual trading or simulation activities.
- Clause 9 prohibits systematic or automated data collection, including scraping, data mining, extraction and harvesting.
Official NSE All Reports page:
- It displays the CM MII Security File option for NSE-listed securities and a separate NSE-listed plus BSE-exclusive variant. Availability of a download control does not itself grant permission for the project's separate storage, aggregation, or simulation/backtesting purpose.

## 3. Project-purpose match and gate result
- Project objective recorded in the continuity history is speculative swing-momentum stock research and historical backtesting.
- That stated purpose does not fit the disclaimer's no-cost "research-oriented" category, which expressly excludes speculative purposes.
- The Website Terms separately prohibit use of website data for simulation. Therefore the public All Reports control cannot be treated as blanket permission to collect/retain 145 daily MII files and use them in this backtest.
- Institutional eligibility is not established, but even proving institutional affiliation alone would not resolve the expressly excluded speculative purpose or the simulation clause. A separate written permission/licence that explicitly covers the intended purpose is required before proceeding.
- This is an operational evidence gate assessment, not legal advice or a claim that NSE has denied an application. No application or contact was made.

## 4. Exact disposition
| Gate | Status |
|---|---|
| NSE no-cost research-data entitlement for this speculative project | `NOT_ESTABLISHED / PURPOSE_EXCLUDED_BY_PUBLISHED_DESCRIPTION` |
| Written permission/licence covering historical collection, local retention and simulation/backtesting | `NOT_PROVIDED` |
| 145-date MII collection | `BLOCKED_PERMISSION_NOT_ESTABLISHED` (145/145) |
| New MII receipts / raw bytes / SHA-256 | `0 / 0 / 0` |
| PIT dated Active/Eligible membership | `BLOCKED; accepted rows 0` |
| Historical session-wise ISIN continuity | `BLOCKED; accepted rows 0` |
| Fixed rolling backtest | `BLOCKED_NOT_RUN` |
| Matured H+1/H+3/H+5 validation | `NOT_RUN / NOT_VALIDATED` |
| 2%–20% stock-capture claims or stock picks | `NOT_VALIDATED; none promoted` |

The previously recovered 200/200 canonical raw-session payload byte-integrity result is not changed by this policy audit; original source/download provenance remains a separate gate. It does not authorize simulation or substitute for MII/PIT evidence.

## 5. Next admissible action
1. Obtain a written NSE/NSE Data permission or licence that explicitly covers this project's speculative research/backtesting use, date-wise MII collection, local retention, hashing/processing and intended outputs.
2. Do not contact NSE, submit an application, or accept paid terms without the user's explicit approval; ₹0 remains mandatory.
3. Only after an appropriate permission instrument is produced, use the user-facing authorized download path and retain per-date variant proof, URL, timestamp, original bytes, byte count, SHA-256 and GZIP integrity.
4. Then build date+symbol+series+ISIN continuity and dated Active/Eligible PIT membership before any rolling backtest or matured outcome validation.

If no such permission is obtained, keep the data-dependent research gates BLOCKED; do not infer authorization from the existence of a public download button.

## 6. Invariants
Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E, CORE-672 (56×12), IPO-PLX V2.0 and GCR remain unchanged. No synthetic data, guessed mapping, fabricated timestamp, forward-fill, look-ahead, permission bypass, endpoint probing, external contact, paid source or spend. UNKNOWN is neither PASS nor FAIL.

## Decision
`PART69_OFFICIAL_NSE_TERMS_AND_RESEARCH_DISCLAIMER_REVIEWED__SPECULATIVE_BACKTEST_PURPOSE_NOT_COVERED_BY_NO_COST_RESEARCH_DATA_DESCRIPTION__WRITTEN_PERMISSION_REQUIRED__MII_PIT_AND_BACKTEST_REMAIN_BLOCKED`

## Official source URLs
- NSE disclaimer: https://www.nseindia.in/static/nse-disclaimer
- NSE Website Terms of Use: https://www.nseindia.in/static/nse-terms-of-use
- NSE All Reports: https://www.nseindia.in/all-reports/
- NSE Data Sharing & Usage Policy: https://www.nseindia.in/static/market-data/nse-data-policy
- NSE/MSD/60315 MII dissemination circular: https://nsearchives.nseindia.com/content/circulars/MSD60315.pdf
