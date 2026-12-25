# GCR Continuation 317 — Federal Reserve H.10 USD/INR daily benchmark alternative-source eligibility audit
Date: 29-Nov-2026
Status: OFFICIAL SOURCE / DAILY FREQUENCY / PUBLIC-DOMAIN REUSE EVIDENCE PASS AT LIMITED SCOPE; ORIGINAL MACHINE-READABLE PAYLOAD NOT CAPTURED; NOT RBI INTERBANK OHLC; NOT ADMITTED TO GCR YET.

## 1. Mandatory continuity preflight and duplicate exclusions
- Re-fetched current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and C305 CCIL data-sharing/terms gate; reused Library Mother File and existing FX evidence.
- C305 explicitly closes CCIL automated collection and directs the project to prioritize a distinct official USD/INR source with explicit reusable terms and machine-readable historical coverage. This C317 task follows that handoff; it does not repeat C303/C304/C305 or touch the five CCIL raw CSVs.
- Library search found existing `FRB_H10 (3)(1).csv` with monthly H.10/G.5 history, including INR. Reused its metadata preview only; did not re-download, re-upload, overwrite or re-scan it. Its monthly frequency does not establish the daily payload.
- Skipped C289–C316 RBI interbank audits; no RBI TXT/XLSX scan, generic RBI search, or duplicate Library upload.

## 2. Official source identity, series and frequency
- Federal Reserve Board official H.10 release identifies bilateral exchange rates as daily and says they are updated each Monday at 4:15 p.m. ET through Friday of the previous business week.
- Official country-data page identifies the Indian Rupee and explicitly states rates are Indian rupees per U.S. dollar. It describes the series as noon buying rates in New York for cable transfers payable in foreign currencies, based on a sample of market participants collected by the Federal Reserve Bank of New York.
- Current official Indian Rupee history page displays daily rows from 03-Jan-2000 through 20-Nov-2026 in the current 23-Nov-2026 release, including explicit `ND` observations. Example endpoint row 20-Nov-2026 = 92.6700 INR/USD. This is a page-level observation, not a raw-file row-count/hash validation.
- DDP package review lists the daily series identifier `H10/H10/RXI_N.B.IN`, available from 1973-01-02 through 2026-11-20, 14,059 observations. However, the browsable India history page exposed here starts 03-Jan-2000. The 1973 metadata versus page-visible 2000 start is a coverage-scope discrepancy to resolve against the actual XML/CSV payload; do not claim verified 1973 row-level coverage yet.

## 3. Reuse / rights gate
- Federal Reserve Board Disclaimer, Copyright/trademark section, says unless otherwise indicated information on the Board's website is public domain and may be copied and distributed without permission, with source citation required.
- The same disclaimer excludes non-Board linked materials and requires permission from their original source. This audit uses the Board's own H.10 data page and not third-party content.
- Reuse evidence status: PUBLIC_DOMAIN_REUSE_SUPPORTED for Board-originated information, subject to checking any specific dataset-level contrary notice and citing the Board. This is materially clearer than the CCIL automated-collection restrictions. It does not authorize use of Board seals/logos or imply endorsement.

## 4. Machine-readable access and current operational risk
- Official H.10 page exposes XML download; the Board's DDP currently exposes CSV packages and says the DDP preformatted package feature is scheduled for removal 31-Mar-2027 and the DDP page for 01-Jul-2027. Board release-page XML remains available; FRED offers expanded retrieval and complete-history API for account holders, but an API key/account is required for API use.
- A direct one-time attempt to retrieve the Board's official ZIP/XML file `https://www.federalreserve.gov/releases/h10/data/FRB_h10_xml.zip` failed in this environment (unsupported ZIP content type at web retrieval; container download also failed). No raw XML/CSV bytes, SHA-256, parser QA or date-level payload was captured.
- Therefore machine-readable official route is IDENTIFIED, but raw payload acquisition is NOT_CAPTURED. No automated downloader or API key was used or configured.

## 5. Semantic boundary — not an RBI/CCIL substitute
- H.10 is a New York noon buying-rate series based on sampled market participants; it is not RBI DBIE daily interbank Open/High/Low/Close, not CCIL FX-Clear transaction tape, and not FBIL reference fixing.
- It may be evaluated only as a separately named `FED_H10_USDINR_NOON_BUYING_RATE` daily benchmark factor after raw payload acquisition, timestamp/holiday/ND handling, row QA, vintage/revision review and point-in-time alignment.
- Do not splice it into RBI OHLC, infer a daily close, or use it to repair C289's 6,330/6,331 discrepancy, High/Low anomaly or 21-Mar-2016 outlier.
- It is a potential independent FX-direction / broad USD-INR pressure input, not a direct market microstructure/transaction proxy. GCR admission remains pending actual raw bytes and factor-level validation.

## 6. Decision and exact next action
| Gate | Result |
|---|---|
| Official Federal Reserve source identity | PASS |
| Daily frequency / publication cadence | PASS |
| INR/USD quote direction | PASS (INR per USD) |
| Economic meaning / timestamp | PASS at stated H.10 methodology scope |
| Public-domain reuse basis | PASS at Board-site general disclaimer scope |
| Daily history page visible | PASS; 03-Jan-2000–20-Nov-2026 |
| DDP metadata series span | 1973-01-02–2026-11-20, 14,059 observations; reconcile against raw export |
| Machine-readable route | IDENTIFIED |
| Original raw XML/CSV bytes + SHA-256 | NOT_CAPTURED |
| Row-level QA / ND / duplicates / completeness | NOT_DONE |
| Point-in-time and benchmark comparability audit | NOT_DONE |
| GCR factor admission | NOT_ADMITTED |

Next: obtain the official Board XML/CSV through a supported normal download route or user-provided original file; preserve exact bytes/hash, confirm 1973 vs 2000 coverage, schema, row count, ND/missingness, revisions and latest date. Then run a separate factor suitability audit against existing RBI reference-rate/INR series without substitution. Do not use FRED API unless an API key is already available; no paid services or new account assumed.

## 7. Invariants
₹0 spend; official/free source only; no external contact; no automated CCIL extraction; no CCIL data redistribution; no source substitution; UNKNOWN never PASS. No country-matrix changes, production/workflow changes, or changes to CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE or IPO-PLX V2.0.
