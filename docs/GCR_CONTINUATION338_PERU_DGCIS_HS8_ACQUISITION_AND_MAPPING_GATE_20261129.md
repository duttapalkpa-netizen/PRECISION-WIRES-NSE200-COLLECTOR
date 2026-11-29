# GCR Continuation 338 — Peru DGCIS FY2025-26 HS8 acquisition and mapping gate
Date: 29-Nov-2026 (Asia/Kolkata)
Country: Peru (PER)
Status: SOURCE ROUTE VERIFIED; RAW HS8 PAYLOAD NOT_CAPTURED; MAPPING FILE LOCATED BUT BYTES NOT_CAPTURED.
Scope: Research-only continuation of C337; official free sources only; no production or BOP changes.

## 1. Mandatory continuity / duplicate-prevention preflight
- Re-fetched current main-branch Master Continuity Ledger (pre-task blob ec67261ea8bfeca7966b1f1dcb9635652236fbd5), GCR Master Priority Queue (pre-task blob 0d7bd8043d24fc055d20264a0e3a2c567867010a), Historical Task Registry (pre-task blob 196c3d4bb9f479c0c5ede431577c7251dd399e35), and fixed 63-country national validation matrix (blob 6f477fe10abbd9c0bd5ff5ee192d9feab03dade0).
- Re-read C337 Peru trade-to-equity report and its exact next-action instruction.
- Reused C337 bilateral totals, FY2024-25 commodity shares, Peru cohort membership and BOP gate state; no duplicate calculation, no IMF query, no national asset-side BOP retry, no cohort rebuild.
- PER remains in fixed cohort; BOP: DATA_CAPTURED; liability numeric PASS; asset NOT_STARTED / NOT PASS; vintage PENDING; FULL_PASS=NO; aggregate NOT_AUTHORIZED.
- New task is strictly the separate FY2025-26 DGCIS HS8 monthly trade payload and mapping/vintage gate.

## 2. Official source-route verification
### MEIDB monthly trade database
- Official Department of Commerce MEIDB route: https://tradestat.commerce.gov.in/meidb/country_wise_principal_commoditywiseall_hscode_export
- Portal states data available Jan-2018 to Sep-2026; Revised Final through Mar-2026 and Final through Sep-2026; last updated 18-Nov-2026.
- Country-wise Principal Commodity-wise all HSCode report exposes Month, Year, Country, Principal Commodity, Values and Year Type selectors.
- Official TIA HS8 interface also exposes Financial Year, Month(s), Country, Import/Export, HS Type (HS2/HS4/HS6/HS8), HS Codes, Value and Volume selectors; PERU is present in its country list.
- MEIDB warns ITC HS codes may be dropped/reallocated and units may change from Apr-2026. Do not join across this boundary without a validated concordance.

### DGCIS mapping
- Official TIA Data Notes & Mappings lists DGCIS mapping files for 2021-22 through 2025-26 and states current data is classified under latest DGCIS mapping 2026-27.
- Exact 2025-26 mapping locator found: https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx
- The web retrieval surface returned only a JavaScript loading page for this XLSX; direct raw-byte download attempt failed. Therefore mapping is SOURCE_FOUND, not DATA_CAPTURED; no hash or code rows claimed.
- The portal's statement that current data uses 2026-27 mapping creates a mapping-vintage applicability question for FY2025-26. Do not assume the FY2025-26 historical mapping is what the interactive extract actually applies until verified from raw metadata or the mapping workbook.

## 3. Exact extraction specification (not yet executed)
- Financial year: FY2025-26 (Apr-2025 through Mar-2026).
- Country: PERU.
- Trade direction: EXPORT and IMPORT as separate extracts.
- HS level: HS8.
- Measures: Value and Volume as separate fields; preserve original unit for every HS8 item.
- Time grain: monthly; retain all 12 months and the portal's Year Type / vintage label for each result.
- Preserve untouched original export bytes, exact filters, page/export metadata, retrieval timestamp (Asia/Kolkata and UTC), source URL, file size and SHA-256.
- QA: 12-month coverage per direction; duplicate HS8-month keys; null/zero/negative values; currency and quantity-unit consistency; HS8 code length; mapping join completeness; totals reconciled to same-vintage official country totals without forced reconciliation to the Embassy FY26 USD10.02bn aggregate.
- If the portal imposes result-size limits, split only by month and/or documented principal-commodity partitions; record each filter and prove no missing/overlapping HS8 keys.

## 4. Acquisition outcome and blocker
- SOURCE_DISCOVERY: PASS.
- PERU filter availability: PASS (visible in official TIA filter inventory).
- HS8 selector and Value/Volume fields: PASS (visible in official TIA interface).
- FY2025-26 mapping locator: SOURCE_FOUND.
- Raw FY2025-26 Peru monthly HS8 export/import payload: NOT_CAPTURED.
- Mapping workbook raw bytes / SHA-256 / detailed code-unit rows: NOT_CAPTURED.
- FY2025-26 mapping applicability versus portal-wide 2026-27 classification: UNKNOWN.
- Issuer-level exposure and synchronized NSE confirmation: NOT_STARTED.
- No values were inferred, no synthetic rows created, no HS8 codes guessed, and no stock signal issued.

The public retrieval interface exposed the filters but did not return the post-submit result/export in this session. The XLSX mapping locator was found, but its raw bytes could not be retrieved. Do not label the dataset acquired or launch an issuer join until those artifacts exist.

## 5. Next action
1. Capture the FY2025-26 mapping workbook original bytes and SHA-256; inspect code additions/deletions/reallocations and units.
2. Execute the official TIA/MEIDB export for PERU, FY2025-26, monthly, HS8, Value and Volume, Import and Export separately; retain raw bytes and all filter metadata.
3. Reconcile HS8 coverage and source totals; only then map gold, copper, ores/minerals and other material lines to Indian issuer procurement/revenue disclosures.
4. Require issuer filing evidence and synchronized NSE price-volume/sector-relative-strength/FPI-DII confirmation before any equity transmission conclusion.

## 6. Invariants
₹0; free official sources only; no external contact; no paid API, synthetic data or guessed mapping. Fixed 63-country cohort/denominator unchanged. National BOP matrix unchanged. CORE-672 (56×12), Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E and IPO-PLX V2.0 unchanged. No workflow dispatch, production integration or trading-rule change.

## 7. Official source references
- MEIDB country-wise principal commodity-wise all HSCode: https://tradestat.commerce.gov.in/meidb/country_wise_principal_commoditywiseall_hscode_export
- TIA portal and data notes/mapping list: https://www.trade-analytics.commerce.gov.in/public/de?pg=de
- DGCIS FY2025-26 mapping workbook locator: https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx
- DGCIS home/data dissemination notice: https://www.dgciskol.gov.in/Home.aspx


## C338 Part-2 — official extraction procedure verification and bounded acquisition attempt (29-Nov-2026)
- Re-opened C338 and re-fetched the current Master Ledger, Priority Queue and Historical Task Registry. The current queue already records C339 Sri Lanka as a later bounded overlay; this does not supersede or close C338's explicit Peru raw-data acquisition blocker. This Part-2 remains on C338 only.
- Library preflight: read the full Mother File pages 1–53. Reaffirmed non-negotiables: ₹0, official/free sources only, UNKNOWN never PASS, no synthetic/proxy promotion, no production selector/CORE-672 changes; preserve raw source bytes and provenance.
- Official TIA Data Extraction page visibly lists FY2025-26, month selection, country selector including PERU, Both/Import/Export controls, HS2/HS4/HS6/HS8 controls, Value/Volume fields and currency selection. Official portal notes current data are classified using 2026-27 DGCIS mapping; FY2025-26 mapping file is separately linked. Do not assume that a historical mapping is applied to current extracts.
- Official TIA User Manual and FAQ confirm that the Data Extraction Dashboard supports granular HS8-level data and that visible/customized datasets can be downloaded as CSV or Excel after selecting filters. This verifies the supported extraction procedure, not successful acquisition of any Peru rows.
- Re-opened the official FY2025-26 mapping link from the TIA page. The browser retrieval returned a cache-miss/internal fetch error; direct download attempts against both the linked dgciskol.gov.in hostname and www.dgciskol.gov.in hostname failed in this session. No substitute mirror was used. Mapping workbook bytes, sheet inventory, code/unit rows and SHA-256 remain NOT_CAPTURED.
- The TIA portal's post-filter submit/export interaction could not be completed by the available retrieval surface in this session. No post-submit Peru dataset was returned. Therefore raw monthly HS8 export/import bytes, CSV/XLSX, file size, row count and SHA-256 remain NOT_CAPTURED. Do not claim a data acquisition PASS.
- Exact portal procedure for next acquisition: select Financial Year 2025-26; select all 12 months (Apr-2025 to Mar-2026); Country PERU; run Export and Import separately; HS8; Value and Volume; retain USD Million / INR Crore selection as displayed (record exact currency/unit columns and don't convert silently); submit; export CSV and Excel if available; preserve unmodified files and screenshot/filter metadata. If data-volume limits require partitioning, partition only by month or documented HS selection and reconcile unique HS8-month keys for completeness.
- Official release calendar says 8-digit HS-code monthly data are disseminated within 45 days after completion of a month. This is a publication schedule, not proof that a particular Peru month has been captured.
- Current C338 gate: source-route discovery PASS; extraction method/documentation PASS; PERU selector PASS; HS8/Value/Volume controls PASS; mapping locator SOURCE_FOUND; mapping bytes/hash NOT_CAPTURED; Peru HS8 monthly raw data NOT_CAPTURED; issuer join NOT_STARTED; NSE confirmation NOT_STARTED. No numerical results inferred.
- Evidence references: TIA Data Extraction https://trade-analytics.commerce.gov.in/public/de?pg=de ; official TIA User Manual https://trade-analytics.commerce.gov.in/public/de/quickfiles/User_manual_Public_Dashboard.pdf ; official FAQ https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf ; MEIDB monthly report https://tradestat.commerce.gov.in/meidb/country_wise_principal_commoditywiseall_hscode_export ; DGCIS FY25-26 mapping locator https://dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx ; release calendar https://tradestat.commerce.gov.in/indiatrade/assets/Release_Calendar_of_India%E2%80%99s_Merchandise_Foreign_Trade_Statistics.pdf .
- Next action remains C338: obtain the official mapping workbook and execute the TIA HS8 downloads. If the user can export the official CSV/XLSX from the interactive dashboard and attach it here, inspect original bytes, metadata, row-level QA and SHA-256 before any issuer mapping. Do not move to a new country task until this explicitly blocked acquisition is resolved or formally documented as inaccessible.
- Invariants unchanged: no matrix/cohort/BOP/production/workflow/selector changes; CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E and IPO-PLX V2.0 unchanged; ₹0; free official sources only.


## C338 Part-3 — interactive CAPTCHA boundary and execution handoff (29-Nov-2026)
- User explicitly delegated the official Peru HS8 extraction to the assistant. Re-opened official TIA Data Extraction dashboard and official FAQ/User Manual to determine whether a non-interactive extraction path exists.
- The live indexed TIA form confirms selectors for FY2025-26, months, PERU, Import/Export/Both, HS8 and Value/Volume. Official FAQ explicitly requires a CAPTCHA after Submit and a second CAPTCHA after selecting CSV/Excel download. The User Manual confirms that the final output is downloaded only after this interactive flow.
- Current assistant tool environment can inspect the official page and documentation but has no authenticated/interactive browser control over the user's Chrome session and cannot submit/solve the portal CAPTCHA or click the post-submit CSV/XLSX download. No attempt was made to bypass or automate the CAPTCHA.
- Official DGCIS separate priced dissemination policy also exists; it is not used because project constraint is ₹0 and official/free sources only. Do not register, pay, contact DGCIS or buy data.
- Therefore: source discovery and extraction procedure PASS; actual Peru raw export/import bytes remain NOT_CAPTURED; FY25-26 mapping XLSX remains NOT_CAPTURED; no hash, row count, issuer join or NSE confirmation can be claimed. This is an execution-access blocker, not a data-quality failure.
- Minimal handoff required to resume without asking the user to do research: a one-time CAPTCHA-authorized download action must occur in an interactive browser session. If the portal's CAPTCHA is displayed, the user may complete that CAPTCHA in their own browser; then the resulting original CSV/XLSX files can be attached. Assistant will perform all subsequent file parsing, integrity hashing, 12-month/HS8 QA, unit/vintage checks, mapping reconciliation and issuer/NSE overlay. The user is not asked to perform the analysis.
- Exact extraction filters retained: FY2025-26; months April 2025–March 2026; Country PERU; Export and Import as separate pulls; HS8; Value and Volume; preserve displayed currency/unit; download original CSV and/or Excel; preserve filter metadata and retrieval timestamp. Do not switch to a paid DGCIS data route.
- Official evidence:
  - TIA dashboard: https://trade-analytics.commerce.gov.in/public/de?pg=de
  - FAQ: https://trade-analytics.commerce.gov.in/public/de/quickfiles/FAQs_Final_Public_page.pdf
  - User manual: https://trade-analytics.commerce.gov.in/public/de/quickfiles/User_manual_Public_Dashboard.pdf
  - DGCIS separate priced dissemination policy (excluded): https://www.dgciskol.gov.in/data_dissemination_fee_structure.aspx
- No code/workflow dispatch, no production integration, no BOP/cohort/matrix change. CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E and IPO-PLX V2.0 unchanged. ₹0; no paid API or service; UNKNOWN never PASS.


## C338 Part-4 — Library DGCIS Peru FY2025-26 annual HS8 data captured and integrity-audited (29-Nov-2026)
### 1. Library files inspected
Five raw CSVs found in the Library and materialized byte-for-byte for analysis:
| File | Size bytes | SHA-256 | Direction / content | HS8 rows |
|---|---:|---|---|---:|
| DGCIS_DATA (1).csv | 621,847 | defe2054901fbc01fc6df80a728f1555bbd0939847fa943838ecab32b83c8a3f | India exports to Peru; monthly value, April 2025–February 2026 only | 2,586 |
| DGCIS_DATA (2).csv | 212,144 | c4143db2ca2766985bbd8915ecf525896a3ce39e1f6147eb9c8e4ab2a413b204 | India exports to Peru; FY2025-26 annual value | 2,646 |
| DGCIS_DATA (3).csv | 12,355 | 6c273db8aec7eebc45635be86b94a794245720710e1b8d540ef64b7b223d5150 | India imports from Peru; FY2025-26 annual value | 154 |
| DGCIS_DATA (4).csv | 12,522 | b395b05a5803e5538a57783d9f38e9a2b9e1aaeddc7fa8492036548e2e7a637d | India imports from Peru; FY2025-26 annual quantity by unit | 154 |
| DGCIS_DATA (5).csv | 214,257 | 1fda99fd9e69bee6aea548e7f4ee3a1191c45797c1ed123afad085dc77909c70 | India exports to Peru; FY2025-26 annual quantity by unit | 2,646 |

### 2. Direction and annual totals (source TOTAL rows)
- India exports to Peru: INR 10,159.721 crore; USD 1,149.132 million.
- India imports from Peru: INR 79,062.274 crore; USD 8,870.465 million.
- Peru-to-India value is about 7.72x India-to-Peru value for these FY25-26 files.
- Direction assignment cross-checked against C337's separately recorded FY25-26 bilateral values; annual value and quantity code sets match exactly in both directions.

### 3. HS8 structural QA
- India exports to Peru: 2,646 annual HS8 rows; 2,646 unique codes; all 8 digits; no duplicate HS8; no blank core fields; annual value code set = annual quantity code set; HS descriptions match for all codes.
- India imports from Peru: 154 annual HS8 rows; 154 unique codes; all 8 digits; no duplicate HS8; no blank core fields; annual value code set = annual quantity code set; HS descriptions match for all codes.
- Quantity fields parse numerically with no negative or null quantities. Export quantity: 42 zero-quantity rows; import quantity: 9 zero-quantity rows.
- Quantity units are mixed and must not be summed as a single physical total. India exports to Peru unit counts: KGS 1,707; NOS 751; SQM 113; PRS 28; MTR 17; CTM 13; TON 7; KG 5; LTR 1; CBM 1; CRT 1; blank/whitespace 2 (both zero-quantity special transaction/sample rows). India imports from Peru: KGS 119; NOS 31; LTR 2; blank/whitespace 1 (zero-quantity sample row). Keep each unit separate.
- Annual detail-row sums versus source TOTAL rows have small rounding residuals: exports detail USD 1,149.095m vs total 1,149.132m (difference 0.037m); detail INR 10,159.712cr vs total 10,159.721cr (0.009cr). Imports detail USD 8,870.467m vs total 8,870.465m (0.002m); detail INR 79,062.277cr vs total 79,062.274cr (0.003cr). Preserve source TOTAL rows and record these as small rounding/display residuals, not forced adjustments.

### 4. Monthly coverage failure — India exports to Peru only
- DGCIS_DATA (1).csv has 11 monthly pairs: Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec, Jan, Feb. March-2026 is absent.
- Monthly file has 2,586 unique HS8 codes, while annual export value/quantity have 2,646; 60 annual HS8 codes are absent from the monthly file.
- Monthly TOTAL row sums to USD 1,031.559m across its 11 supplied months; annual export TOTAL is USD 1,149.132m. Do not label this a complete 12-month time series or infer March per HS8 by residual allocation.
- Monthly detail rows sum to USD 1,031.343m, differing from the monthly TOTAL-row sum by USD 0.216m; monthly INR detail sums to INR 9,069.021cr vs monthly TOTAL-row sum INR 9,069.103cr (difference INR 0.082cr). These source display/aggregation residuals are recorded.
- Monthly file code set is a subset of annual export code set; no extra codes or duplicate HS8 rows. Annual HS8 value+quantity dataset remains structurally complete; monthly coverage gate remains FAIL/PENDING until March and the 60 absent HS8 records are resolved.

### 5. Initial commodity concentration screen — Peru exports to India
From annual India-import-from-Peru value file (USD million):
- HS 71081290, unwrought gold, other forms: USD 7,920.946m (89.296% of total).
- HS 26030000, copper ores and concentrates: USD 720.593m (8.124%).
- HS 80011090, tin primary forms: USD 64.784m (0.730%).
- HS 71069229, semi-manufactured silver: USD 37.618m (0.424%).
- HS 71069221, high-purity semi-manufactured silver: USD 34.128m (0.385%).
- Gold plus copper ores = 97.419% of the file's Peru-to-India import value. This is a concentration screen only, not issuer revenue/procurement exposure and not a stock catalyst.
- India exports to Peru top items include passenger cars HS87032291 USD125.396m (10.913%), motorcycles HS87112029 USD69.731m (6.068%), cotton yarn HS52052310 USD66.859m (5.818%), three-wheelers HS87032120 USD59.761m (5.201%), and cotton yarn HS52052210 USD51.657m (4.495%).

### 6. Evidence status and next gates
- Annual FY2025-26 HS8 value+quantity payloads for both trade directions: DATA_CAPTURED / structural QA PASS.
- Monthly India-export-to-Peru file: PARTIAL (11/12 months, 60 HS8 missing vs annual).
- FY2025-26 DGCIS mapping workbook: NOT_FOUND in Library; bytes/hash not captured; mapping vintage applicability remains UNKNOWN.
- Source URL, exact interactive filter screenshot, extraction timestamp, Year Type (Final/Revised Final) and dashboard export metadata are not embedded in the five CSVs. Thus raw content integrity is verifiable, but official-source provenance/vintage remains PARTIAL until portal metadata or matching official mapping/release note is attached.
- Next: (a) retrieve missing March monthly HS8 and reconcile all 12 months to annual totals; (b) obtain FY25-26 mapping workbook and compare with portal's stated 2026-27 current mapping; (c) only then map high-value HS8 items to Indian NSE issuer procurement/revenue disclosures and verify materiality; (d) synchronized NSE/sector/flow confirmation.
- No importer/exporter identity is supplied by these aggregate customs CSVs. Do not infer a listed company from a commodity match alone. No NSE signal.
- C338 status revised: annual value+quantity data capture PASS; monthly series FAIL/PENDING; mapping/vintage PENDING; issuer-level exposure NOT_STARTED; NSE confirmation NOT_STARTED. This supersedes earlier blanket "raw payload NOT_CAPTURED" status for the annual files only; it does not close the monthly/mapping gate.
- Invariants unchanged: ₹0, free sources only; fixed 63-country cohort and BOP state unchanged; CORE-672, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, Engines A–E and IPO-PLX V2.0 unchanged; no workflow dispatch or production change.


## C338 Part-5 — New India-trade priority policy applied; Peru HS8 blocker retained (29-Nov-2026)
### 1. Preflight / selection decision
- Re-fetched the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, immutable 2026-Q2 63-country cohort CSV and C338/C337/C340 reports; searched Library for Peru annual/monthly DGCIS files and prior work.
- Cohort CSV explicitly includes PER (Peru) and does not include ARE/UAE, USA, RUS or IRQ. Therefore the Tier-0 names outside cohort stay on the separate India Trade & Equity watchlist and are not inserted into the 63-country denominator.
- Reused C337 Peru overlay and C338 Part-4 five-file annual HS8 audit. No duplicate annual arithmetic, no re-hash of unchanged files, no IMF re-query, no BOP asset retry and no cohort rebuild.
- Among the already completed in-cohort country overlays in C325–C337, Peru is the one with an explicit unresolved DGCIS monthly HS8/mapping acquisition task and material precious-metal/mineral trade concentration. Continue C338 rather than selecting a new country or repeating completed overlays.

### 2. 40/25/20/10/5 research-only scorecard (no fabricated total)
| Component | Weight | Peru evidence available | Gate |
|---|---:|---|---|
| Bilateral trade scale | 40% | FY2025-26 Embassy of India, Lima total USD10.02bn (exports USD1.15bn; imports USD8.87bn); keep distinct from FY2024-25 DGCI&S and raw annual HS8 vintages | Material; normalized cohort score NOT_CALCULATED because comparable current snapshot for all cohort members was not refreshed |
| Strategic commodity/input criticality | 25% | C338 annual HS8 imports-from-Peru file: gold + copper ores = 97.419% of USD8,870.465m source total; gold 89.296%, copper ores 8.124% | Strong evidenced commodity relevance; not an issuer signal |
| Indian listed-sector transmission | 20% | Conditional bullion/jewellery, copper/metals/cables, auto, textiles and pharma channels in C337; no issuer-specific materiality or synchronized market evidence | UNKNOWN / NOT_VALIDATED |
| Volatility/geopolitical/tariff/logistics shock | 10% | India–Peru FTA negotiations remain ongoing; no signed/implemented tariff schedule or verified near-term shock catalyst in reviewed sources | No positive catalyst admitted; shock score UNKNOWN |
| Data timeliness/source quality/vintage | 5% | Five Library CSVs byte-hashed; annual HS8 value/quantity sets match. Monthly export has 11/12 months and 60 annual HS8 codes absent; mapping workbook and extraction vintage metadata missing | PARTIAL / PENDING |
- No composite score is published: the trade-scale normalization universe is not freshly captured for all 63 cohort members, and two weighted components remain UNKNOWN. Do not fill missing components with zero or invent a rank. The priority decision is qualitative and task-specific: finish the extant high-criticality Peru raw HS8/mapping blocker.

### 3. New official-source recheck
- Official MEIDB country-wise principal commodity-wise all-HSCode page currently states data availability Jan-2018 to Sep-2026; Revised Final through Mar-2026 and Final through Sep-2026; last updated 18-Nov-2026. This confirms March-2026 is within the published Revised Final availability window, but does not itself expose the selected Peru rows or a downloadable file.
- Official TIA User Manual confirms the Data Extraction dashboard supports FY/month/country, Export or Import, HS8, Value/Volume, and CSV/Excel export after filters. Official FAQ confirms Submit requires CAPTCHA and the CSV/Excel download step requires a second CAPTCHA.
- Thus March is not an official data-period availability gap. The blocker is interactive TIA CAPTCHA/download execution in this assistant session plus absent mapping workbook bytes. No CAPTCHA bypass, hidden endpoint, guessed URL, paid route or proxy mirror used.

### 4. Current acceptance boundary
- Annual FY2025-26 Peru export/import HS8 value+quantity: DATA_CAPTURED / structural QA PASS (C338 Part-4).
- Monthly India exports to Peru: 11/12 months only; March-2026 absent; 60 annual HS8 codes absent from monthly export. Monthly completeness NOT_PASS.
- Monthly India imports from Peru: no monthly HS8 file captured yet.
- FY2025-26 mapping workbook: locator SOURCE_FOUND; bytes/hash and code/unit rows NOT_CAPTURED; mapping vintage applicability UNKNOWN.
- Official portal source/filter metadata, Year Type and extraction timestamps absent from CSVs; provenance PARTIAL.
- Issuer-level exposure, synchronized NSE/sector/FPI-DII confirmation and 1–5 session predictive edge remain NOT_STARTED / UNKNOWN. No stock call.
- PER national BOP remains DATA_CAPTURED / liability numeric PASS / asset NOT_STARTED (not PASS) / vintage PENDING / FULL_PASS=NO / aggregate NOT_AUTHORIZED. This trade task does not alter BOP.

### 5. Exact next execution gate
- On an interactive official TIA session, select FY2025-26, March-2026, PERU, Export, HS8, Value and Volume, and export CSV/XLSX; repeat separately for Import. Preserve currency/units, Year Type, filters and retrieval timestamp. Then compare March rows against annual export code set and 60 missing codes; do not residual-backsolve.
- Obtain official FY2025-26 DGCIS mapping workbook bytes and SHA-256; inspect code additions/deletions/reallocations and unit fields. Determine from official metadata whether FY25-26 output uses FY25-26 or current 2026-27 mapping.
- No interactive CAPTCHA bypass or paid DGCIS route. If export requires user-side CAPTCHA, the exact minimal handoff remains the original official CSV/XLSX attachments; all downstream analysis stays with assistant.
