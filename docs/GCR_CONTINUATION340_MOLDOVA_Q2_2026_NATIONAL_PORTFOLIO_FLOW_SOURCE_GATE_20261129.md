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
