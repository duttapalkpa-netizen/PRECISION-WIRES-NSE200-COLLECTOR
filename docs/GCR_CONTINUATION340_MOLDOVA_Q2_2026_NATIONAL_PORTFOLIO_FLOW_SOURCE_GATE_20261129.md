# GCR Continuation 340 — Moldova Q2-2026 National Portfolio-Flow Source Gate (29-Nov-2026)

## Scope and preflight
- Continued the previously selected MDA Q2-2026 national portfolio-flow source gate within the immutable 63-country cohort.
- Re-read the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, and Library Mother File/recent research records before selecting the task.
- Reused the archived IMF Q2-2026 observations from prior continuity; no new IMF query and no cohort rebuild.
- Skipped completed work. This is a source/acceptance gate only; no production, selector, ranking, workflow, or alert changes.

## Official source discovery — PASS
- National Bank of Moldova (NBM) official Q2-2026 balance-of-payments release, dated 30-Sep-2026: https://www.bnm.md/en/printpdf/content/balance-payments-republic-moldova-quarter-ii-2026-preliminary-data
- The release explicitly provides standard, detailed and analytic BPM6 presentations and links the Q2 workbook, Statistical Bulletin No.3 2026 and annex workbook.
- The official IMF SDDS National Summary Data Page currently reports Q2-2026 portfolio investment, net = USD -29.00 million. This is a net figure and cannot substitute for the separate portfolio asset and liability transaction legs.
- The NBM Q2 release infographic reports portfolio investment net EUR -24.9 million. This is an independently published aggregate net figure; it is not a substitute for gross asset/liability legs and is not reconciled here to the SDDS USD figure.
- NBM Q2 release reports financial-account net inflow EUR 896.2m in its narrative/summary; the detailed graphic presents financial account as net borrowing EUR -896.2m. Preserve the source's presentation/sign convention and do not convert these aggregate figures into portfolio A/L legs.

## Evidence boundary / QA
- Official Q2 workbook URLs are explicitly linked by the NBM release:
  - https://www.bnm.md/files/02_Tables_Charts_2026_q2.xlsx
  - https://www.bnm.md/files/01_Statistical_bulletin_3_2026.xlsx
  - https://www.bnm.md/files/03_Annexes_CI_2026_q2.xlsx
- In this retrieval session, all three direct XLSX fetches returned cache-miss/internal retrieval errors. The interactive NBM BDI detailed/analytic presentation routes were also inaccessible to this retrieval session (robots/error).
- Consequently, raw workbook bytes, SHA-256, sheet names, exact portfolio investment net acquisition of financial assets, exact net incurrence of liabilities, and observation-specific revision/vintage metadata were NOT_CAPTURED.
- The NSDP IIP Q2-2026 portfolio assets USD 152.16m and liabilities USD 23.58m are end-period stocks, not Q2 transactions; explicitly excluded from BOP flow comparison.
- IMF SDDS metadata describes distinct national source lineages for portfolio asset and liability compilation; it supports source-method understanding only, not the missing numeric Q2 legs.
- Do not infer gross A/L from net, IIP stocks, financial-account aggregate, or components.

## Acceptance
| Gate | Result |
|---|---|
| Fixed-cohort membership / prior IMF observation reuse | PASS (reused prior evidence) |
| Official NBM Q2-2026 source and presentation routes | PASS |
| Q2 portfolio net figure located | DISCOVERED (not A/L acceptance) |
| Raw detailed Q2 workbook capture + SHA-256 | NOT_CAPTURED |
| Separate Q2 portfolio asset transaction leg | NOT_CAPTURED |
| Separate Q2 portfolio liability transaction leg | NOT_CAPTURED |
| National-vs-IMF dual-leg numeric comparison | NOT_DONE |
| Observation-specific same-vintage/revision match | PENDING |
| MDA full national acceptance | NO / UNKNOWN |
| Aggregate authorization | NOT_AUTHORIZED |

## Exact next action
Obtain the three official NBM XLSX attachments through an auditable retrieval route; preserve original bytes and SHA-256; inspect the standard, detailed and analytic BPM6 tables for Q2-2026 portfolio assets and liabilities separately; document unit, sign, source presentation and revision vintage; then compare each leg independently with the already archived IMF Q2 observations at the agreed tolerance. Do not rerun IMF or use IIP stocks/net as proxies.

## Invariants
₹0 spend; free official sources only; no fabricated data/timestamps, no proxy substitution; UNKNOWN is neither PASS nor FAIL; fixed 63-country cohort unchanged; Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672, Engines A–E and IPO-PLX V2.0 unchanged; no merge or production integration.


## Continuation 340 Addendum — Official alternate NBM route and financial-account boundary (29-Nov-2026)
- Found the Romanian-language official NBM international-accounts release dated 30-Sep-2026. Its downloadable attachments are: Dashboard `02_Dashboard_q2_2026.xlsx`, Statistical Bulletin `03_Buletin_statistic_3_2026.xlsx`, Tables & Charts `04_Tabele_Diagrame_2026_q2.xlsx`, Annexes `05_Anexe_CI_2026_q2.xlsx`; the release also links full analytical PDF `01_NA_CI_q2_2026_CI.pdf`. These are an alternate official naming set, not the older 02_Tables_Charts / 01_Statistical bulletin filenames. Official source page: https://bnm.md/ro/printpdf/content/conturile-internationale-ale-republicii-moldova-trimestrul-ii-2026-date-provizorii
- The NBM release text states Q2-2026 financial-account net inflows EUR 896.2m, composed of net transactions reducing residents' external financial assets by EUR 769.8m and net transactions increasing residents' liabilities to nonresidents by EUR 126.4m. This is the whole financial account, not portfolio investment; do not allocate these totals to portfolio A/L.
- NBM Interactive Database report generator search-index evidence identifies report DBP22 as Balance of Payments BPM6 analytical presentation, supports Quarterly and EUR/USD, and contains distinct Portfolio investment rows: 3.2 Portfolio investment; 3.a.2 Net acquisition of financial assets; 3.p.2 Net incurrence of liabilities. This confirms the required table schema and route, but the selected-period Q2-2026 numeric output was not retrieved in this session.
- Direct open of the analytical PDF, XLSX and interactive DBP17 route still failed (cache miss/internal error). The indexed DBP22 generator page is visible but selected-period values are not exposed. Therefore no Q2 portfolio A/L number, raw file bytes, SHA-256 or vintage is claimed.
- IMF SDDS NSDP page states last update 27-Nov-2026 and reports Q2/26 portfolio investment net USD -29.00m. This is a net-only national summary statistic; it does not close the separate A/L gate.
- Status remains source discovery PASS; national dual-leg capture NOT_CAPTURED; dual-leg comparison NOT_DONE; same-vintage PENDING; MDA full acceptance NO; aggregate NOT_AUTHORIZED.


## Continuation 340 Part-4 — DBP22 official interactive report schema recheck (29-Nov-2026)
- Re-opened the official NBM Interactive Database report generator DBP22: https://bnm.md/bdi/pages/reports/dbp/DBP22.xhtml?id=0&lang=en . Search-indexed official page confirms the report is “Balance of payments of the Republic of Moldova (BPM6) in analytical presentation”; selectable periodicity includes Quarterly, quarters I–IV, years through 2026, and currencies EUR/USD.
- The report tree explicitly separates Portfolio investment (3.2), net acquisition of financial assets (3.a.2), and net incurrence of liabilities (3.p.2), with equity/fund-share and debt-security subcategories. This is the correct official series family for the two national legs; it does not itself expose the selected Q2-2026 numeric output.
- Direct page open returned cache miss. No query parameters, hidden API, or export endpoint were guessed or probed. No Q2 numeric A/L values, raw response bytes, SHA-256, or observation-specific vintage metadata were captured.
- Official NBM Q2 release continues to show Portfolio Investment net EUR -24.9m; that net is not a substitute for either gross transaction leg. IMF SDDS net USD -29.00m likewise does not close the two-leg comparison. IIP portfolio assets/liabilities are end-period stocks and remain excluded.
- Status: official schema/route confirmation PASS; Q2 portfolio asset transaction capture NOT_CAPTURED; liability transaction capture NOT_CAPTURED; dual-leg comparison NOT_DONE; same-vintage PENDING; MDA FULL_PASS=NO; aggregate NOT_AUTHORIZED.
- Next admissible action: retrieve the Q2-2026 selected-period DBP22 export through the documented interactive UI or obtain the official XLSX/PDF bytes; preserve original bytes, request/selection metadata, SHA-256, units/signs and vintage before comparing each leg separately to the already archived IMF rows. No IMF re-query.
