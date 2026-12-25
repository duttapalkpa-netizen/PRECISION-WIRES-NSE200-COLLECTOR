# GCR Continuation 309 — RBI DBIE official metadata timeliness and data-lineage audit
Date: 28-Nov-2026 (Asia/Kolkata)

## Preflight and duplicate prevention
- Re-read current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, immutable 63-country Q2-2026 matrix, Library Mother File Continuations 1–53, and the linked C306/C307/C308 reports.
- Reused C289's existing raw RBI DBIE TXT metadata and QA, C306 source-use boundary, C307 empty-XLSX classification, and C308 reference-rate series separation. No TXT re-materialization, re-hash, row scan, column repair, CCIL retry, reference-rate export or country-matrix rebuild.
- Selected a new official metadata-lineage check: whether the RBI DBIE interbank series has a documented reporting process and timeliness expectation.

## Official Government of India metadata evidence
Source: MoSPI, Government of India, Compendium of Datasets and Registries in India 2025 (official PDF):
https://mospi.gov.in/uploads/announcements/announcements_1784105510784_81827f6f-a2a9-4bbf-8b37-a061a55e1f45_Compendium_of_Datasets_and_Registries_in_India_2025.pdf
- The indexed RBI series record identifies the dataset as daily interbank forex rates (USD vis-à-vis INR), source RBI / DBIE, with daily frequency and period beginning 08-Aug-2000.
- The same record describes dissemination in MS Excel/PDF, access through RBI DBIE, one-month timeliness, daily collection, and compilation from data submitted by Authorised Dealer Category-I banks and authorised Standalone Primary Dealers through CIMS.
- It states that data are validated in CIMS during updation and finally validated by RBI's Financial Markets Regulation Department.
- Metadata posting/update dates in the record are 14-May-2026 and 15-May-2026. This is a published metadata snapshot, not proof that every daily observation is published exactly one month after its trade date.
- MoSPI compendium front matter says its metadata is compiled from information received from source ministries/departments and directs users to check source agencies for updates. It is not a substitute for RBI raw data or current RBI series metadata.

## Reconciliation with the existing Library evidence
- C289's RBI DBIE TXT: 6,330 observations, 08-Aug-2000 through 31-Jul-2026; raw integrity was previously checked and its SHA-256 is retained in C289/C306.
- On 28-Nov-2026, the file's final observation is 120 calendar days before the audit date. This exceeds the compendium's stated one-month timeliness benchmark by approximately three months, assuming the metadata benchmark remains applicable to this series.
- This is a freshness warning, not proof that RBI missed a formal service-level commitment: the compendium is a 2025 publication with May-2026 metadata dates and says the information should be checked with the source agency.
- The latest file still has C289's unresolved data-quality findings: High<Low in 6,017/6,124 complete OHLC rows; 140 Open/Close out-of-range rows; 21-Mar-2016 Open 3,355.7300; 206 rows with dashes/missing rates. No column swap or repair is authorized.
- C307 XLSX was an empty 11×5 shell with no observation rows. It adds no coverage.
- C308 RBI Reference Rate Archive/FBIL series is a separate benchmark series, not interbank OHLC and not CCIL trade-level SPOT. It cannot fill the missing DBIE tail or repair the interbank OHLC anomalies.

## Acceptance matrix
| Dimension | Result |
|---|---|
| Official series lineage | PASS — MoSPI metadata identifies RBI DBIE daily interbank USD/INR series and source collection process |
| Stated frequency | PASS — daily |
| Stated timeliness | PASS — metadata states one month; it is a benchmark, not a guaranteed SLA |
| Collection / validation lineage | PASS — AD Category-I banks and authorised Primary Dealers report through CIMS; RBI FMRD final validation |
| Metadata freshness | LIMITED — compendium record dates 14/15-May-2026; confirm against current RBI metadata |
| Existing TXT freshness as of 28-Nov-2026 | STALE / REVIEW — latest 31-Jul-2026, 120 calendar days old |
| Existing TXT data quality | BLOCKED — C289 OHLC inconsistencies unresolved |
| New observations / raw export | NOT_CAPTURED — no new official payload acquired in C309 |
| Automated collection permission | NOT_ESTABLISHED — this metadata record describes data production, not permission to scrape or automate portal access |
| GCR / OHLC admission | NOT_ADMITTED |

## Decision and next admissible action
- RBI DBIE remains the preferred official source identity for the interbank USD/INR series, but the current Library file is stale relative to the compendium's stated one-month timeliness benchmark and has unresolved OHLC integrity issues.
- Request/obtain a fresh official DBIE manual export through the user-facing portal or authorized operator; verify that it contains observations later than 31-Jul-2026, preserve exact source page, export time, file bytes, headers, and SHA-256, then independently audit the new payload.
- Do not use the empty XLSX, third-party DBIE mirror, RBI/FBIL reference fixing, or CCIL transaction SPOT as a substitute for the missing DBIE interbank observations.
- Do not automate DBIE access absent explicit official permission. No external contact is initiated. No country matrix change.
- Keep the series outside GCR ingestion until both freshness and C289 data-quality blockers are resolved.

## Invariants
₹0 spend; free official sources only; no paid APIs/subscriptions; no external contact without explicit approval; no scraper or unapproved automation; no synthetic rows, imputation, forward-fill, inferred columns or silent corrections. UNKNOWN is neither PASS nor FAIL. CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0 and production logic unchanged.

## Sources
- MoSPI, Compendium of Datasets and Registries in India 2025: https://mospi.gov.in/uploads/announcements/announcements_1784105510784_81827f6f-a2a9-4bbf-8b37-a061a55e1f45_Compendium_of_Datasets_and_Registries_in_India_2025.pdf
- RBI DBIE public portal: https://data.rbi.org.in/
- C289/C306 existing RBI DBIE raw TXT audit; C307 empty XLSX audit; C308 reference-rate archive series-boundary audit (all in this repository).