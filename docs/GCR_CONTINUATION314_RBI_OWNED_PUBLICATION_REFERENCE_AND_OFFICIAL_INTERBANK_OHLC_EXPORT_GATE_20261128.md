# C314 — RBI-owned publication reference and official interbank OHLC export gate adjudication
Date: 28-Nov-2026 (Asia/Kolkata)
Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`
Status: RBI SERIES NAME / EXISTENCE CONFIRMED; CURRENT REPORT IDENTIFIER, SERIES-SPECIFIC METADATA AND OFFICIAL EXPORT NOT CAPTURED.

## 1. Continuity preflight and PASS exclusions
- Re-fetched current GitHub Master Continuity Ledger (pre-task blob `7c3f00c22fc58612a59e25ec5c11c5600cdb1d3c`), GCR Priority Queue (`9c3ddb752103b8fee6142467030342bf69337690`), Historical Task Registry (`4df2a44f08bc93306444f0ce284807a444f92896`) and C313 report (`89e02fce5b6d0843602f3d7fd91da576ebdfeabb`).
- Re-read Library Mother File `PRECISION_WIRES_V11_3_MOTHER_FILE_CONTINUATION_1_53_20261122.md` and exact page-34 series identity reconciliation. Page 34 says RBI brochure confirms series existence; live report key and raw payload remain unknown; mirror key r691 is discovery-only; no official raw payload accepted.
- Reused and skipped C289 raw QA, C307 empty XLSX intake, C308 reference-rate boundary, C309 timeliness/lineage, C310 general regulatory methodology, C311 definitions gap, C312 navigation audit and C313 access/catalogue cross-check. No repeat file scan/hash, no duplicate Library upload, no workflow run, no 63-country matrix rebuild.

## 2. RBI-owned publication reference found
### 2.1 RBI DBIE Brochure 2022 — exact series title
- RBI-owned DBIE brochure lists under Forex Market: “daily interbank forex rates (USD vis-a-vis INR)” and says the series is available for various periods.
- The brochure also lists separate daily exchange rates against USD, Euro, GBP and JPY and daily interbank forward premia. These are separate series descriptions.
- This is official proof of series title/existence, but brochure does not supply the current live portal report/table identifier, field-level metadata, OHLC semantics, observation window, export link or original observations.
- Source: https://dbieold.rbi.org.in/DBIE/doc/Brochure%20on%20DBIE%20-2022%20English.pdf

### 2.2 RBI official DBIE URL transition
- RBI's 21-Jun-2024 press release states DBIE's official domain changed to `https://data.rbi.org.in`; old DBIE URLs redirect to the new official domain. It describes DBIE as an integrated repository for current and historical data.
- This validates the current official portal identity, not the daily interbank series' table key or downloadable payload.
- Source: https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=58348

### 2.3 RBI Report 722 — similar-looking but different benchmark methodology
- RBI's report on the Indian foreign exchange market describes the RBI reference-rate polling methodology: expanded bank panel, random selection of banks, 11:45–12:15 IST reference window, randomly selected five-minute polling interval, and comparison with actual dealt rates.
- This is methodology for the RBI USD/EUR reference benchmark, not the daily interbank OHLC series. It must not be used to define the OHLC Open/High/Low/Close fields or their observation window.
- Source: https://www.rbi.org.in/Scripts/PublicationReportDetails.aspx?ID=722&UrlPage=

### 2.4 RBI official Foreign Exchange Turnover releases — explicitly not the rate series
- RBI releases dated 08-Oct-2026 and 05-Nov-2026 publish daily merchant/interbank spot, swap and forward turnover in USD millions, marked provisional. These are transaction-volume/turnover reports, not exchange-rate OHLC observations.
- Sources: https://rbi.org.in/SCRIPTs/BS_ForeignExchangeDisplay.aspx?prid=63759 ; https://rbi.org.in/Scripts/FS_PressRelease.aspx?fn=5&prid=63927

## 3. Other official metadata checked and boundary
- MoSPI Compendium 2024 entry 4.1.59 documents RBI “Turnover in Forex Market”: daily, one-month dissemination lag, USD-million merchant/interbank transaction categories, Excel/PDF, DBIE Forex Market route, digitized series beginning 31-Aug-1998. It is not the daily USD/INR rate OHLC series.
- MoSPI Compendium 2025 metadata for the FTD/GPB reporting object says CIMS data are uploaded by AD Category-I banks / eligible standalone primary dealers, compiled daily, validated in CIMS and by RBI FMRD, and references Annex-II of the Master Direction. This is reporting/turnover methodology, not OHLC field methodology.
- Sources: https://mospi.gov.in/sites/default/files/publication_reports/Compendium_of_Datasets_and_Registries_in_India_2024_1.pdf ; https://mospi.gov.in/uploads/announcements/announcements_1784105510784_81827f6f-a2a9-4bbf-8b37-a061a55e1f45_Compendium_of_Datasets_and_Registries_in_India_2025.pdf
- No official RBI-owned page or publication found in this bounded search that exposes the current exact daily interbank USD/INR report identifier, OHLC field definitions, observation window, bid/ask-vs-transaction basis, aggregation rules or original export bytes.
- No interactive browser session available to submit the official DBIE search/export form. No guessed endpoint, reverse engineering, scraping, access-control bypass or mirror payload use.

## 4. C314 evidence adjudication
| Question | C314 finding | Status |
|---|---|---|
| RBI-owned source names exact series “daily interbank forex rates (USD vis-a-vis INR)” | Yes, DBIE Brochure 2022 | PASS — series existence only |
| Current official DBIE portal domain | data.rbi.org.in, confirmed by RBI URL-change release | PASS — portal identity only |
| Exact live report/table identifier | Not in brochure/official publications located | NOT_CAPTURED |
| Official report-specific metadata and export control | Not captured from live DBIE | NOT_CAPTURED |
| Original official XLSX/PDF/CSV bytes and SHA-256 | Not acquired | NOT_ACQUIRED |
| RBI reference-rate polling window defines interbank OHLC? | No; distinct benchmark methodology | NOT_EQUIVALENT |
| FTD/GPB CIMS Annex-II defines interbank OHLC? | No; distinct turnover/reporting methodology | NOT_EQUIVALENT |
| OHLC field definitions / observation window / aggregation | No series-specific official evidence located | NOT_ESTABLISHED |
| C289 High<Low anomaly explained | No | BLOCKED / REVIEW |
| GCR admission | No verified OHLC source contract or official payload | NOT_ADMITTED |

## 5. Decision
C314 closes the RBI-owned publication-reference search at its available public-document boundary. The exact series name and existence are officially confirmed; the live report identifier, series-specific metadata, OHLC methodology and raw official export remain unverified. Do not claim C314 has acquired or validated the dataset. Do not infer OHLC semantics from RBI's reference-rate polling methodology, turnover reporting, MoSPI FTD/GPB metadata, secondary Dataful snapshots or mirror r691.

Preserve C289 raw values unchanged. No High/Low swap, correction, imputation, synthetic bars, secondary-source substitution, FBIL/RBI reference-rate substitution or CCIL substitution. No country matrix edit.

## 6. Next admissible task
C315 should only proceed if a public interactive browser session or user-provided official RBI DBIE report capture becomes available. Locate the exact “Daily interbank forex rates (USD vis-a-vis INR)” page, record its visible title, report/table ID, source owner, frequency, coverage, units, metadata/footnotes, export format and actual original file bytes. Compute SHA-256 and run schema/date/duplicate/null/OHLC consistency QA only on that official raw export. If the live report cannot be reached, retain NOT_CAPTURED and do not repeat this public-document search.

₹0; free official sources only; no external contact; no automation permission inferred; UNKNOWN never PASS. CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. No workflow run, raw-data modification, PR merge or production integration.
