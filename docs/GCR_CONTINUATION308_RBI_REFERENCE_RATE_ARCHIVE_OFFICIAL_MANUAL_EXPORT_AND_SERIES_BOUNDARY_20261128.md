# GCR Continuation 308 — RBI Reference Rate Archive official manual export / series boundary
Date: 28-Nov-2026 (Asia/Kolkata)

## Preflight / duplicate prevention
- Re-read current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry, immutable 63-country matrix, Library Mother File 1–53 and C305–C307 reports.
- Reused C289's interbank daily TXT QA and C306's DBIE research-use/automation boundary; no TXT re-scan, re-hash, data repair, CCIL retry, or new data download.
- Selected a distinct RBI-published Reference Rate Archive route to determine whether a permitted manual historical reference-rate series can supplement—but not replace—the interbank OHLC series.

## Official route and ownership evidence
- RBI Reference Rate Archive page: https://rbi.org.in/scripts/ReferenceRateArchive.aspx
- The page presents currency selection (including USD), From Date / To Date fields, a calendar-style result area and Download to Excel. It is a user-facing manual export route. The page content captured in this audit did not expose actual selected-date observations, export bytes, schema, date coverage or hash.
- RBI Press Release 2018-2019/35 dated 04-Jul-2018 states that FBIL took over computation and dissemination of USD/INR and other major-currency reference rates effective 10-Jul-2018; RBI's daily reference-rate press releases were discontinued after 09-Jul-2018.
- RBI homepage current rates on 27-Nov-2026 display INR/1 USD and explicitly attribute the rates to FBIL; this corroborates current benchmark source ownership, not the detailed historical archive payload.

## Series identity boundary
| Series | Meaning | Treatment in GCR |
|---|---|---|
| RBI DBIE Daily Interbank Forex Rates (USD vis-a-vis INR) | Interbank daily Open/High/Low/Close plus RBI Reference Rate field in user's TXT | Primary interbank OHLC candidate; existing C289 quality anomalies unresolved |
| RBI Reference Rate Archive | Daily USD reference-rate archive; post-10-Jul-2018 computation/dissemination transferred to FBIL | Separate benchmark series; manual export route candidate; not OHLC and not interbank trade tape |
| CCIL FX-Clear SPOT Individual Trade Details | Trade-level SPOT transaction records | Automated website collection inadmissible under CCIL Terms absent written authorization; C303/C304 schema gates unresolved |
| FBIL Reference Rate homepage | Benchmark fixing, current public page and limited visible rows | Separate reference benchmark; historical archive/terms remain per C268, no inferred full history |


## Acceptance result
- Official archive locator: PASS.
- Manual date-filter / Excel-export affordance: PASS at UI-locator level only.
- Actual historical export bytes, date coverage, schema, timestamp, and SHA-256: NOT_CAPTURED.
- Post-10-Jul-2018 rate publisher: FBIL, not RBI; attribution must preserve this handoff.
- Equivalence to DBIE interbank OHLC or CCIL SPOT transactions: FAIL / NOT_EQUIVALENT; never merge as if same series.
- Current GCR ingestion: NOT_ADMITTED pending actual manual export and schema/vintage review.

## Next admissible action
- A user/authorized operator may manually select USD and the required date range in the RBI Reference Rate Archive and download the Excel file through the visible official UI. This audit did not trigger the download.
- On receipt, verify date range, values, holiday coverage, publisher/vintage metadata and raw SHA-256; store as a separate FBIL/RBI Reference Rate series.
- Do not use the reference rate to repair missing interbank OHLC, infer transaction prices, or fill CCIL gaps.
- Continue to prefer the RBI DBIE manual download for interbank OHLC if a valid populated export can be obtained; the 5,302-byte XLSX inspected in C307 is empty and cannot be used.

## Invariants
₹0 spend; free official sources only; no paid feed; no external contact; no unapproved automation; no CCIL scraping; no series conflation, interpolation, synthetic values or silent repair. UNKNOWN is neither PASS nor FAIL. CORE-672, Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0 and production logic unchanged.

## Sources
- RBI Reference Rate Archive: https://rbi.org.in/scripts/ReferenceRateArchive.aspx
- RBI Press Release 2018-2019/35, 04-Jul-2018: https://www.rbi.org.in/commonman/Upload/English/PressRelease/PDFs/PR3504072018.PDF
- RBI current homepage rates (27-Nov-2026): https://www.rbi.org.in/?category=24927708
- C289 DBIE interbank TXT audit and C306 DBIE research-use audit remain controlling for the separate interbank series.