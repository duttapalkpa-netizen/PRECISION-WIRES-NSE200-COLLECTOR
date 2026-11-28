# C312 — RBI DBIE Forex Market navigation and report-specific metadata access audit
Date: 28-Nov-2026 (Asia/Kolkata)
Repository: `duttapalkpa-netizen/PRECISION-WIRES-NSE200-COLLECTOR`
Status: OFFICIAL DBIE NAVIGATION CONTEXT VERIFIED; DAILY USD/INR INTERBANK SERIES PAGE / REPORT METADATA NOT EXPOSED; OHLC SEMANTICS NOT_ESTABLISHED.

## 1. Mandatory continuity preflight and exclusions
- Re-fetched current GitHub Master Continuity Ledger (pre-task blob `d19a98dc52d95e26305fbf3f5d80d8cf36412af4`), GCR Master Priority Queue (`ae501771a51fc04cf859eec99a3b1bd28908d293`), Historical Task Registry (`7e4c32636ce697b3c84f51654f09040044a3a82f`) and C311 report (`5d2ec952d8a14cec172c020527797a2cc4143108`).
- Searched and reviewed Library Mother File `PRECISION_WIRES_V11_3_MOTHER_FILE_CONTINUATION_1_53_20261122.md` / duplicate indexed copy `2026-11-26_09.dat`, and historical FX evidence registers for pages 32–37. Prior evidence explicitly says exact official daily interbank table ID and raw export remain unknown; mirror r691 metadata is discovery-only. No re-upload or duplicate file creation.
- Excluded C289 TXT scan/hash/row QA, C307 empty XLSX classification, C308 RBI Reference Rate archive locator, C309 timeliness/lineage, C310 generic FTD/GPB methodology review, C311 generic RBI Data Definitions search. No repeated raw data processing, no mirror API use, no country matrix change.

## 2. Current official RBI DBIE access check
- Opened RBI DBIE official root `https://data.rbi.org.in/`; web retrieval returned HTTP 418 and no content.
- Opened `https://data.rbi.org.in/DBIE/`; it resolved to a JS-rendered shell with zero readable lines / no table catalogue.
- Followed the DBIE link from RBI's April-2026 Comprehensive Guide (DBIE mapping link target is the official data.rbi.org.in root); the same 418 access boundary recurred.
- These are retrieval-surface limitations in this audit only. They do not prove RBI's service is down or that the report does not exist. No browser session or authenticated access was available to submit a user-facing report search/export form.

## 3. New official documentation findings
### 3.1 RBI Comprehensive Guide for Current Statistics (April 2026; published 08-Oct-2026)
- The guide explicitly identifies DBIE as the platform for reusable long time-series and says table descriptions explain coverage, reference period, units, source department, primary data source, revision policy and DBIE mapping.
- Its foreign-exchange-related mapping identifies `DBIE > Statistics > Financial Market > Forex Market` for Table 4, “Sale / Purchase of U.S. Dollar by the RBI”. That is RBI intervention transaction data (monthly), not the daily interbank USD/INR OHLC series.
- The guide's Table 4 notes OTC spot/forward and currency futures segments, but does not define daily interbank OHLC Open/High/Low/Close fields or their intraday observation window.
- A search within the guide for “interbank forex” returned no match. The “Forex Market” occurrences describe RBI FX operations and related statistics, not the requested daily interbank series.
- Source: https://www.rbi.org.in/SCRIPTs/PublicationsView.aspx?id=24094

### 3.2 RBI DBIE Brochure 2022 (historical series-existence evidence)
- The brochure explicitly lists “daily interbank forex rates (USD vis-a-vis INR)” under Forex Market and says the series is available for various periods.
- It does not expose the modern portal's exact live report/table ID, series-specific metadata, OHLC field definitions, observation window, aggregation method, or a raw export.
- This corroborates series existence only; it does not close the metadata or payload gates.
- Source: https://dbieold.rbi.org.in/DBIE/doc/Brochure%20on%20DBIE%20-2022%20English.pdf

### 3.3 RBI older external-sector guide (reconfirmed only as historical generic definitions)
- Section 5.8 defines interbank transactions as those where both parties are banks and describes daily collection of merchant/interbank turnover reports from authorised dealers.
- Section 5.9.3 describes the old RBI USD/EUR reference rate as an indicative average of middle rates from 12:00 noon quotes from select Mumbai banks.
- These definitions concern turnover categories and the separate reference rate; they do not define the daily DBIE OHLC columns. This evidence is not used to infer OHLC semantics.
- Source: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=9479

## 4. C312 adjudication
| Question | Evidence / result | Status |
|---|---|---|
| Official DBIE platform and general long-series access | RBI April-2026 Guide confirms data.rbi.org.in and reusable historical series | PASS — platform identity / general capability |
| Official Forex Market navigation route | Guide maps RBI monthly USD intervention Table 4 to Statistics > Financial Market > Forex Market | PASS — navigation context only |
| Does Table 4 equal daily interbank USD/INR OHLC? | No; it covers RBI monthly FX operations and positions | NOT_EQUIVALENT |
| Does the guide list a report-specific daily interbank series metadata page? | No matching “interbank forex” text or OHLC-specific metadata found | NOT_LOCATED |
| Can the official portal's live table catalogue be inspected here? | Root returned 418; DBIE route returned JS shell with no readable lines | ACCESS_LIMITATION / NOT_CAPTURED |
| Does the 2022 brochure confirm series existence? | Yes; it explicitly names daily interbank USD-vis-a-vis-INR | SERIES_EXISTENCE PASS |
| OHLC definitions / time window / bid-ask vs trade / weighting / aggregation | No series-specific official evidence found | NOT_ESTABLISHED |
| C289 High<Low anomaly | Not explained by current evidence | BLOCKED / REVIEW |
| Raw C289 OHLC admission into GCR | No change | NOT_ADMITTED |

## 5. Decision and boundary
C312 completes the bounded public-document and official navigation audit. It narrows the official navigation route but does not expose the report-specific metadata page or export. Do not claim the report is absent, the RBI server is down, or that access is permanently blocked. The evidence only establishes that the official portal content was not readable through this retrieval surface during this audit.

No field meaning may be inferred from the prototype mirror's r691 schema. No use of the mirror's rows/API, FBIL reference fixing, RBI monthly intervention Table 4, CCIL SPOT or generic turnover reporting as substitutes for daily interbank OHLC. Keep C289 raw values unchanged; no High/Low swap, cleaning, imputation or synthetic bars. C289 remains BLOCKED/REVIEW; GCR NOT_ADMITTED. No 63-country matrix edit.

## 6. Next admissible task
C313 should be a narrowly scoped manual-interaction/accessibility check of the official RBI DBIE Statistics > Financial Market > Forex Market route, using a normal public browser/session if available, to locate the exact “Daily interbank forex rates (USD vis-a-vis INR)” report and inspect its own report metadata, download options and footnotes. Capture only visible official information and actual exported bytes; do not guess endpoints, scrape, bypass access controls or schedule automated collection. If interactive access is not available, record the precise blocker and stop; do not repeat generic guide searches.

₹0; free official sources only; no external contact; no automation permission inferred; UNKNOWN never PASS. CORE-672 (56×12), Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. No workflow run, raw-data modification, PR merge or production integration.
