# GCR Continuation 306 — RBI DBIE USD/INR research reuse and automation terms audit
Date: 28-Nov-2026 (Asia/Kolkata)
Repository: duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR
Scope: official source-use terms and fit for the existing RBI DBIE daily interbank USD/INR file; no new data download or data transformation.

## Preflight / duplicate prevention
- Re-read current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, immutable 63-country Q2-2026 matrix, Library Mother File Continuations 1–53, and C289/C285/C286/C287/C305 reports.
- Reused C289's existing Library TXT QA and source identity: 6,330 date rows from 08-Aug-2000 to 31-Jul-2026; raw size 348,819 bytes; SHA-256 ac8cbec57bc8c87b2c4cacd5a02f68620e44672f488bd711fd0f81565ca6bf1c; High/Low inversion and outlier anomalies remain unresolved. No re-materialization, re-hash, row scan, column repair or new download.
- Selected the next distinct source-permission question after C305 closed automated CCIL acquisition.

## Official RBI / DBIE evidence
### RBI website Copyright Policy
Official page: https://rbi.org.in/scripts/Disclaimer.aspx
- RBI states website material may be reproduced accurately and without modification, with appropriate acknowledgement of RBI as source.
- This reproduction permission does not extend to third-party-copyright material; permission must be obtained from the relevant rights holder.
- This page is RBI-wide copyright/reproduction guidance. It does not specifically certify every DBIE series or a blanket automated acquisition right.

### DBIE Frequently Asked Questions
Official DBIE PDF: https://dbieold.rbi.org.in/DBIE/doc/Frequently%20Asked%20Questions%20-%20DBIE.pdf
- Q3 says an account is not required; DBIE data can be viewed/downloaded without login.
- Q6 points users to the official download instructions for Excel/CSV/PDF.
- Q7 says users may use DBIE data for research work with courtesy to DBIE/RBI.
- This is an older DBIE FAQ (the accessible PDF is several years old); it is explicit research-use guidance but not a full licence or automation specification.

### DBIE Brochure (May 2022)
Official PDF: https://dbieold.rbi.org.in/DBIE/doc/Brochure%20on%20DBIE%20-2022%20English.pdf
- Describes DBIE as RBI's public data dissemination platform, designed to provide time-series data in flexible/reusable formats and downloadable Excel for further processing and research/analysis.
- Specifically lists daily interbank forex rates (USD vis-à-vis INR) under Forex Market.
- This supports DBIE as a relevant official research source and confirms the series family, but does not certify current data freshness, complete coverage, or automated scraping permission.

### RBI-wide disclaimer / security context
- RBI's current copyright page states accurate reproduction with acknowledgement, subject to third-party rights.
- The same page says RBI may impose conditions on linking/framing and prohibits unauthorized uploading, alteration, tampering or unauthorized system access. It does not expressly grant an unrestricted scraper/API right.
- No specific DBIE automated-download/API permission or rate-limit contract was located in this bounded audit.

## CCIL comparison and source-use decision
- Unlike CCIL's published Website Terms, which explicitly prohibit systematic/automated collection, scraping, data mining, extraction and harvesting, the RBI materials inspected here provide explicit research-use and accurate-reproduction guidance but no explicit automated collection specification.
- Therefore RBI DBIE is the stronger official-source candidate for manual, citation-attributed research downloads, but automated/scheduled acquisition is NOT_ESTABLISHED and must not be inferred from the general research-use wording.
- The existing RBI DBIE TXT remains a user-uploaded raw evidence file, not an approved clean OHLC dataset. Its C289 High/Low inversion and outlier findings remain unchanged; no silent column swap or price correction.

## Acceptance matrix
| Dimension | Result |
|---|---|
| Official source identity | PASS — RBI DBIE / RBI official materials |
| Public access / login | PASS — older official FAQ says no account required |
| Research use | PASS — DBIE FAQ explicitly permits research with courtesy/acknowledgement |
| Accurate reproduction | PASS — RBI copyright policy permits accurate, unmodified reproduction with acknowledgement, subject to third-party rights |
| Downloadable reusable format | PASS — DBIE brochure describes Excel downloads and reusable time series |
| Exact USD/INR daily interbank series family | PASS — DBIE brochure lists it |
| Complete/current history | NOT_ESTABLISHED by this terms-only audit; C289's existing captured file ends 31-Jul-2026 |
| Automated/scheduled scraping or API permission | NOT_ESTABLISHED — no explicit grant found |
| Redistribution / commercial use | NOT_ESTABLISHED for this specific DBIE series from the inspected materials; do not infer blanket rights |
| Data quality / OHLC admissibility | BLOCKED — C289's High<Low anomaly and outliers unresolved |

## Next admissible action
- Prefer the official DBIE user-facing download mechanism for any future one-off/manual research acquisition, subject to the current portal disclaimer and acknowledgement.
- Do not build a DBIE scraper or scheduled collector until a current official API/automation policy or explicit written permission is established.
- For current coverage, use the existing Library TXT only as-is and separately seek a supported manual official export for dates after 31-Jul-2026; no new download was performed in C306.
- Keep the RBI DBIE file separate from CCIL transaction-level SPOT and FBIL reference-fixing datasets. They are different series/products and must not be merged as equivalent rates.
- Do not modify the TXT's High/Low columns, infer a swap, or generate OHLC until the source semantics are established.

## Invariants
₹0 spend; free official sources only; no external contact without explicit approval; no CCIL automated extraction; no unapproved RBI automation; no paid feeds, redistribution or synthetic values. UNKNOWN is neither PASS nor FAIL. CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0 and all production logic unchanged.

## Sources
- RBI Copyright Policy / Disclaimer: https://rbi.org.in/scripts/Disclaimer.aspx
- DBIE FAQ: https://dbieold.rbi.org.in/DBIE/doc/Frequently%20Asked%20Questions%20-%20DBIE.pdf
- DBIE Brochure, May 2022: https://dbieold.rbi.org.in/DBIE/doc/Brochure%20on%20DBIE%20-2022%20English.pdf
- CCIL Website Terms (comparison): https://dr.ccilindia.com/documents/d/ccil/terms-of-use
