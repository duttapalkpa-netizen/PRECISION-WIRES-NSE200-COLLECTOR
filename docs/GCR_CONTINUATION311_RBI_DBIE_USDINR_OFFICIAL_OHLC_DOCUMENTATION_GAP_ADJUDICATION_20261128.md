# C311 — RBI DBIE USD/INR OHLC official documentation gap adjudication
Date: 28-Nov-2026 (Asia/Kolkata)
Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`
Status: OFFICIAL OHLC FIELD DEFINITIONS NOT LOCATED; C289 OHLC / GCR ADMISSION REMAINS BLOCKED.

## 1. Continuity preflight and exclusions
- Re-fetched current `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md` (pre-task blob `d71486c1eb9cac85092b25a0240cb350c0bc162e`), `docs/GCR_MASTER_PRIORITY_QUEUE_AND_ZAF_Q2_2026_SOURCE_MAPPING_20261120.md` (pre-task blob `318435a7b26d4ca1e857e34f353b001751ac427a`), `docs/GCR_Q2_2026_HISTORICAL_TASK_REGISTRY_AND_DUPLICATE_PREVENTION_GATE_20261121.md` (pre-task blob `21af0784c6504fe4c323571bbb8f9a0c7a65d0f6`) and fixed 63-country matrix (pre-task blob `6f477fe10abbd9c0bd5ff5ee192d9feab03dade0`).
- Read the Library Mother File `2026-11-26_09.dat` / `PRECISION_WIRES_V11_3_MOTHER_FILE_CONTINUATION_1_53_20261122.md`; carried forward ₹0, free official sources only, no external contact, no synthetic values, UNKNOWN neither PASS nor FAIL, no unauthorized workflow or production changes.
- Reused C289 raw TXT QA, C306–C310 provenance/terms/lineage/semantics findings, C307 empty XLSX classification and C308 reference-rate boundary. No re-download, re-hash, re-scan, row-level processing, mirror/API use, workflow run, country matrix rebuild or duplicate upload.

## 2. Official-source checks performed
### 2.1 RBI Data Definitions page
- RBI's official Data Definitions page states it was updated 17-Jun-2026 and exposes External Sector and Financial Markets definition categories.
- Search within the page for `interbank` returns only a definition of the benchmark rate for ECB/Trade Credit; search for `exchange rate` returns no matching text. No DBIE daily USD/INR Open/High/Low/Close field definition or OHLC observation window was located.
- Source: https://www.rbi.org.in/scripts/DataDefinition.aspx

### 2.2 MoSPI Compendium of Datasets and Registries 2025
- The 2025 Compendium's RBI entry 4.1.58 is explicitly **Turnover in Forex Market** (not a daily OHLC rate-series dictionary). It describes client/interbank spot, swap and forward turnover; says daily collection and DBIE access; and points to Annex-II of the Master Direction as its methodology.
- This Annex-II pointer is for FTD/GPB turnover reporting. It does not define the public DBIE OHLC fields as first/last trade, bid/offer, high/low trade extrema, sampled quotes, or any specified aggregation window.
- The 2025 Compendium's entry 4.1.58 also leaves quality documentation, quality assurance and sampling-error fields blank/dash. This is a documentation gap, not proof that RBI has no internal methodology.
- Source: https://mospi.gov.in/uploads/announcements/announcements_1784105510784_81827f6f-a2a9-4bbf-8b37-a061a55e1f45_Compendium_of_Datasets_and_Registries_in_India_2025.pdf (pages 144–146; especially page 145).

### 2.3 RBI's older official external-sector statistical guide
- The RBI guide defines `Interbank` broadly as a transaction where both counterparties are banks (including transactions with RBI); defines a spot transaction as a single outright exchange at a rate agreed on contract date for delivery within two business days; and describes a spot rate as a rate quoted for immediate settlement.
- Separately, it describes the then-RBI reference rate as an indicative average of middle rates from 12:00 noon quotes obtained from a few select Mumbai banks. This is reference-rate context, not DBIE interbank OHLC methodology.
- The guide does not define the DBIE daily series' Open, High, Low, Close, time window, bid/ask-versus-deal basis, contributor weighting or aggregation algorithm. Do not use its generic spot/reference definitions to fill those gaps.
- Source: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=9479 (sections 5.8 and 5.9.3).

### 2.4 RBI April 2026 Comprehensive Guide
- Confirms DBIE as RBI's reusable long-time-series platform and points users to DSIM/DBIE for data-definition and table-content queries. Its listed scope does not supply an OHLC-specific definition for the daily interbank USD/INR series.
- Source: https://www.rbi.org.in/SCRIPTs/PublicationsView.aspx?id=24094

## 3. Evidence adjudication
| Question | C311 finding | Status |
|---|---|---|
| Does an RBI official general Data Definitions page exist? | Yes; current page updated 17-Jun-2026 | SOURCE LOCATOR PASS |
| Does that page define DBIE daily USD/INR OHLC fields? | No matching field definition located | NOT_ESTABLISHED |
| Does MoSPI 2025 Annex-II pointer establish OHLC semantics? | No; it refers to FTD/GPB turnover reporting | NOT_EQUIVALENT |
| Does RBI's older generic spot-rate explanation define OHLC? | No; it is market vocabulary / reference-rate context | NOT_EQUIVALENT |
| Open = first trade/opening quote? | No official series-specific definition located | NOT_ESTABLISHED |
| High / Low = transaction extrema or quote extrema? | No official definition or observation window located | NOT_ESTABLISHED |
| Close = last trade/closing quote/fixing? | No official series-specific definition located | NOT_ESTABLISHED |
| Bid/ask basis, contributors, weighting, aggregation? | No official series-specific definition located | NOT_ESTABLISHED |
| C289 High < Low anomaly explained? | No | BLOCKED / REVIEW |
| C289 TXT accepted as OHLC / GCR input? | No | NOT_ADMITTED |

## 4. Decision
C311 closes the repeatable search of generic public RBI definitions and the generic FTD/GPB Annex-II documentation. It does **not** close the series-specific OHLC semantics gate. FTD/GPB reports are turnover/position reporting objects; generic spot-rate and reference-rate definitions are not substitutes for the public DBIE OHLC schema.

Keep all C289 raw values unchanged. Do not swap High/Low, repair anomalies, synthesize bars, use mirror-derived definitions as official, substitute FBIL reference fixing or CCIL SPOT, or admit the series into GCR. No country matrix change.

## 5. Next admissible action
Only a newly located official DBIE report-specific metadata record, official export header/footnote, or RBI-published data dictionary that explicitly maps each OHLC field and its observation window can advance this gate. Inspect the official DBIE report page/export metadata itself; if it exposes only column labels and no definitions, retain field semantics as UNKNOWN. No scraping, scheduled downloader, guessed API, paid service or external contact.

₹0. CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. No workflow run, raw-data modification, PR merge or production integration.