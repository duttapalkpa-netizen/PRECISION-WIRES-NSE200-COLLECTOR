# C310 — RBI DBIE interbank USD/INR field-semantics and reporting-methodology audit
Date: 28-Nov-2026 (Asia/Kolkata)
Status: FIELD SEMANTICS NOT_ESTABLISHED; OHLC ADMISSION BLOCKED.

## Preflight and duplicate prevention
Re-read current Master Continuity Ledger (blob c06d22ad86d73de8601629928aebfda8d7c9d205), GCR Priority Queue (blob 4294fae7a13e27ae117a82765cfee1f311b3afab), historical task registry (blob b2945ec4d4a506169a23603ed1f49f7e6d7e3492), and fixed 63-country matrix (blob 6f477fe10abbd9c0bd5ff5ee192d9feab03dade0). Reused C306–C309 findings and existing C289 TXT QA; did not repeat raw TXT scans, XLSX intake, Reference Rate export, IMF/country work or any workflow run. Library search for the exact Mother File title did not resolve that item; therefore Mother File content was not independently read in this continuation and no claim of having inspected it is made.

## Official RBI documentation reviewed
- RBI Master Direction — Risk Management and Inter-Bank Dealings, official page, current page reports update through 01-Oct-2026. Its visible Part C covers inter-bank foreign-exchange dealings and position/gap controls. Official search-indexed text for the consolidated direction and its amendment material identifies daily Foreign Exchange Turnover (Form FTD) and Gaps, Position and Cash Balances (Form GPB), submitted through CIMS by the following working day, using Annex-II formats.
- The official Master Direction does not, in the material located, define the DBIE public daily USD/INR OHLC fields as first/last transaction, bid/offer, weighted average, fixing, high/low trade, sampling window, contributor universe or calculation algorithm.
- The Annex-II reporting references concern FTD/GPB reporting formats and foreign-exchange turnover/position reporting. They are not evidence that the public DBIE OHLC columns are direct transaction extrema or that they follow a specific aggregation convention.
- RBI FERR FAQs and CIMS reporting requirements concern derivative contracts / FERR maintenance; they are a separate reporting object and are not substituted for DBIE interbank spot-rate OHLC semantics.
- RBI official Master Direction page: https://www.rbi.org.in/Scripts/bs_viewmasdirections.aspx?id=10485
- RBI official FERR FAQ: https://www.rbi.org.in/CommonPerson/English/Scripts/FAQs.aspx?Id=3960

## Findings and gate decision
| Question | Result |
|---|---|
| Daily DBIE series lineage / source institutions | Reuse C309: AD Category-I banks and authorised SPDs via CIMS; RBI FMRD validation |
| FTD/GPB reporting exists | DOCUMENTED at regulatory reporting level |
| FTD/GPB fields equal DBIE public OHLC fields | NOT_ESTABLISHED |
| Open definition (first deal / opening quote / other) | NOT_ESTABLISHED |
| High / Low definitions and observation window | NOT_ESTABLISHED |
| Close definition (last deal / closing quote / fixing / other) | NOT_ESTABLISHED |
| Bid/ask vs transaction rate; contributor weighting; aggregation algorithm | NOT_ESTABLISHED |
| C289 High<Low anomaly explained by official methodology | NO |
| C289 raw TXT admissible as OHLC | BLOCKED / REVIEW |
| GCR admission | NOT_ADMITTED |

The regulatory reporting framework confirms that daily FX turnover and position reports exist; it does not establish semantic equivalence with the published DBIE OHLC series. No field mapping or data repair is justified. Keep all C289 raw values unchanged. Do not swap High/Low, synthesize OHLC, or merge with CCIL SPOT or FBIL reference fixing.

## Next admissible action
Seek an explicit official DBIE series-specific metadata/data dictionary or downloadable methodology note that defines each OHLC field and its time window. If none is publicly available, a one-off manual export may be considered under C306's manual-use boundary, but field semantics remain UNKNOWN and the file remains excluded from OHLC/GCR calculations until independently documented. No scraper, scheduled downloader, API assumption, paid service or external contact.

## Invariants
₹0; free official sources only; no fabricated values/timestamps; UNKNOWN neither PASS nor FAIL. No 63-country matrix change. CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0 and production logic unchanged. No workflow run, PR merge or production integration.
