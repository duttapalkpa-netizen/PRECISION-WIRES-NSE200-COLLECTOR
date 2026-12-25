# GCR Q2-2026 Historical Task Registry & Duplicate-Prevention Gate
Date: 2026-11-21 (Asia/Kolkata)
Scope: immutable 63-country national BOP portfolio dual-leg validation.
Status: CONTROL DOCUMENTATION CREATED; registry is a rolling evidence index, not a claim that all 63 countries have been exhaustively indexed.

## Mandatory preflight before every task
1. Fetch the current Master Continuity Ledger and GCR Master Priority Queue from the default branch; record their blob SHAs.
2. Search the repository for the country code/name, authority, exact URL/endpoint, dataset/table, quarter and earlier continuation/report numbers. Fetch every relevant country report, not only the queue excerpt.
3. Check fixed-cohort membership and reuse existing IMF raw archive rows. Never rebuild the cohort or re-query IMF unless a documented archive defect/new authorization requires it.
4. Build a route fingerprint:
   `country | authority | exact URL/endpoint | dataset/table | method/format | period | required fields`.
   A previously BLOCKED/NOT_CAPTURED fingerprint is closed. Reopen only when a concrete NEW official URL/API/export, supported byte-transfer capability, permission/credential, or source revision is evidenced and recorded before execution.
5. PASS is skipped. PARTIAL is actionable only against a named unmet gate. BLOCKED route is not retried. NOT_DONE is a status, not permission to repeat.
6. Before selecting a country, search its complete report history and queue handoffs. A country already audited is not selected again unless the New-Evidence Gate passes.
7. At completion, re-fetch the changed report, ledger and queue; verify exact commit SHA, final blob SHA, continuation number and statuses. If any re-fetch/verification fails, report NOT_VERIFIED, never SUCCESS/PASS.
8. Record rejected duplicate routes and why they were rejected. No synthetic values, invented timestamps, unsupported scale/sign/FX, stocks-as-flows, annual/H1-to-quarter allocation, net-to-leg back-solving, or relaxing the acceptance gate.

## Route registry — known audited country routes
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| NPL Nepal | NRB; https://www.nrb.org.np/contents/uploads/2026/09/Balance-of-Payments-BPM6.xlsx; official BPM6 workbook; XLSX browser + separate byte-download; Q2-2026; separate portfolio assets/liabilities | Continuations 55, 56, 58, 94, 128 and 130; reports: `docs/GCR_NEPAL_NPL_Q2_2026_NRB_BPM6_RETRIEVAL_ROUTE_AUDIT_CONTINUATION58_20261120.md`, `docs/GCR_NEPAL_NPL_Q2_2026_NRB_BPM6_BYTE_ROUTE_CLOSURE_CONTINUATION94_20261120.md`; queue handoff at Continuation 128 | PARTIAL / BLOCKED; discovery PASS; XLSX bytes/sheets/values NOT_CAPTURED; Q2 legs NOT_EXTRACTED | CLOSED. Do not repeat HTTP 400 unsupported XLSX MIME, same direct byte-download, stale NSDP `NEPAL_BOP_2024_Q1.xml`, or wrong-family Banking & Financial Statistics archive | A genuinely distinct official API/export or supported XLSX-capable byte route, recorded with exact new locator before retrieval |
| RWA Rwanda | BNR; https://www.bnr.rw/esstatistics; JS portal “Balance of Payment” item dated 30-Jun-2026; portal locator/API route; Q2-2026; separate A_NFA_T/L_NIL_T | `docs/GCR_RWANDA_RWA_Q2_2026_BNR_PORTFOLIO_SOURCE_GATE_CONTINUATION97_20261120.md`, including Continuation 130 recheck | PARTIAL / NOT PASS; exact document locator/bytes unresolved; Q2 legs NOT_CAPTURED; H1 net-only +14 USDm and annual FY legs are not Q2 | CLOSED for identical JS-shell/portal locator route and August summary / October H1 net-only substitutes | A new exact downloadable document/API/export URL or supported portal payload route; must expose Q2 separate transaction legs |
| TUR Türkiye | TCMB; exact September-2026 official ZIP route already recorded in Continuation 118; monthly BPM6/EVDS + ZIP route; Q2-2026; separate USD portfolio legs | Continuation 166 report `docs/GCR_TURKIYE_TUR_Q2_2026_TCMB_OFFICIAL_SERIES_AND_ZIP_ROUTE_CLOSURE_CONTINUATION166_20261121.md` | PARTIAL / NOT PASS; Q2 PDF assets 5,749 vs IMF 5,749; liabilities 9,183 vs 9,270 (87m unexplained); ZIP bytes/hash unavailable | CLOSED for identical ZIP timeout; do not re-request same endpoint | A distinct official API/export/byte route or a documented new source revision |
| POL Poland | NBP; Q2 report PDF and reporting-form FX methodology v1.8; Q2-2026; separate PLN portfolio legs | Continuations 163–165; report `docs/GCR_POLAND_POL_Q2_2026_NBP_TRANSACTION_FX_RULE_AND_RECONCILIATION_BOUNDARY_CONTINUATION165_20261121.md` | PARTIAL / NOT PASS; assets 24,144m PLN; liabilities 70,910m PLN; transaction-date FX rule known; no matched USD dual-leg table or transaction currency/date weights; same-vintage unresolved | No aggregate FX conversion; no retry of known failed XLSX/PDF routes | Official matched USD Q2 dual-leg aggregate or transaction-level currency/date data and vintage bridge |
| SLV El Salvador | BCR; quarterly BOP publication/SDDS/NSDP routes; Q2-2026; separate portfolio legs | Continuation 100 and subsequent queue history; queue search confirms prior country report | PARTIAL / NOT PASS in current queue history | Do not reselect as a “new” country; inspect exact Continuation 100 report before any further action | New official Q2 dual-leg export/API or source revision not previously tested |
| ROU Romania | BNR/ECB; ECB BPS catalogue/API CSV route; Q2-2026; separate legs | Continuation 95 report `docs/GCR_ROMANIA_ROU_Q2_2026_BNR_ECB_PORTFOLIO_SOURCE_GATE_CONTINUATION95_20261120.md` | PARTIAL / NOT PASS; API retrieval unavailable; no Q2 values/bytes | Closed for identical inaccessible ECB CSV requests | New supported BNR/ECB download/export with confirmed quarterly flow semantics |
| CHL Chile | BCCh/BDE; monthly BDE series and REST API / Canasta export; Q2-2026; separate legs | Continuations 160–161 | PARTIAL / NOT PASS; values arithmetically align, but raw bytes/hash and vintage missing; API credential-gated; public Excel export not executed | Do not repeat credential-gated API without authorization or claim raw-byte PASS | Authorized API access or completed public Excel export with bytes/hash/vintage |
| COL Colombia | BanRep SUAMECA quarterly series / multiple-download; Q2-2026; separate legs | Continuation 162 and queue 128 | PARTIAL / BLOCKED; 502 and dashboard timeout; no raw values/bytes | Closed for same 502/dashboard route | Distinct supported official download/API route |
| BLR Belarus | NBRB official data page/bulletin; Q2-2026; separate legs | Continuations 159–160 | PARTIAL / NOT PASS; official methodology PASS; Q2 values/raw bytes unavailable | No repeat of same timed-out page/PDF | Distinct supported official Q2 data export |
| BLZ Belize | CBB Q2 review Table A.22 / official BOP XLSX; Q2-2026; separate legs | Continuation 157 | PARTIAL / NOT PASS; table H1 only; XLSX bytes blocked | No H1-to-Q2 inference or same XLSX retry | Distinct supported XLSX byte/export route or actual Q2 table |
| BOL Bolivia | BCB Q2 XLSX routes; Q2-2026; separate legs | Continuation 158 | PARTIAL / NOT PASS; official Q2 locators but XLSX bytes blocked | No same XLSX retry; no H1 substitute | New supported official export/byte route |
| PER Peru | BCRPData API/catalogue; Q2-2026; separate legs | Prior PER source-boundary report and queue | PARTIAL; public-sector portfolio asset series absent from located catalogue; API inaccessible | Do not infer public assets from aggregate | New official public-sector portfolio asset series or supported API |
| SLB Solomon Islands | CBSI Table 1.17; Q2-2026; separate legs | Queue and Continuation 128 | PARTIAL / NOT PASS; sign convention conflict only conceptually reconciled; exact vintage/scale unresolved | No sign flip or unverified conversion | Official sign methodology and same-vintage/scale bridge |


| HND Honduras | BCH; quarterly BOP dynamic page; XLSX locator https://www.bch.hn/estadisticos/EME/Series%20pblicas/Balanza%20de%20Pagos.xlsx?d=wb684924b7bd14bdca0d4bc95686dcbab; WOPI frame and SDMX XML route; Q2-2026; separate portfolio legs | Continuation 167: `docs/GCR_HONDURAS_HND_Q2_2026_BCH_OFFICIAL_BOP_SOURCE_AND_XLSX_ACCESS_GATE_CONTINUATION167_20261121.md` | PARTIAL / NOT PASS; official quarterly BOP + XLSX/SDMX locators PASS; XLSX/WOPI/XML bytes blocked; Q2 portfolio legs NOT_CAPTURED | CLOSED for same XLSX/WOPI and XML retrieval routes | Distinct supported official API/export/byte route capturing Q2 separate portfolio assets/liabilities and metadata |

## Selection and handoff control
- The immediately preceding queue text named NPL after TUR, but NPL has already been investigated in multiple continuations and its exact routes are closed. That handoff was stale and must not be followed.
- RWA was subsequently investigated in Continuations 97 and 130; its exact JS-only portal route was rechecked and remains unresolved. It is not a fresh country task.
- SLV has an earlier Continuation 100 history; it must not be treated as new without inspecting that report and the full queue.
- Therefore this registry creation does NOT authorize a new country selection. Next country must be chosen only after a fresh full-queue/report-inventory preflight; candidate sequence in stale snippets must not override historical evidence.

## Immutable constraints
Free official sources only; ₹0; no IMF re-query/cohort rebuild; no synthetic data or fabricated timestamps; preserve Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2. UNKNOWN is never PASS. Aggregate remains NOT_AUTHORIZED until all required gates pass.


## Continuation 168 — KOS Kosovo route fingerprint update (2026-11-21)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| KOS Kosovo | BQK; https://bqk-kos.org/wp-content/uploads/2024/09/ROW%20Matrix%20%E2%80%93%20Transactions.xls; ROW Matrix (S.2) Transactions; XLS; Q2-2026; verify separate portfolio asset/liability transaction legs | Continuation 168: docs/GCR_KOSOVO_KOS_Q2_2026_BQK_ROW_TRANSACTION_MATRIX_SOURCE_GATE_CONTINUATION168_20261121.md | PARTIAL / NOT PASS; official locator and flow methodology PASS; XLS bytes HTTP 403; portfolio legs NOT_VERIFIED / NOT_CAPTURED | CLOSED for identical XLS URL and same browser retrieval path; separate monthly Financial account XLS route also failed HTTP 400 and container download | A genuinely new supported public XLS byte-transfer capability or distinct official export/API endpoint |
- KOS is in the immutable 63-country Q2-2026 both-leg cohort; no cohort rebuild/IMF re-query. Q2 IIP portfolio is stocks and NOT_ADMITTED as a BOP flow substitute. Aggregate NOT_AUTHORIZED.


## Continuation 169 — GMB The Gambia route fingerprint update (2026-11-21)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| GMB The Gambia | CBG; https://www.cbg.gm/downloads-file/a89fbf16-b8fc-11f1-8725-02e599c15748; Aug-2026 MPC report PDF; Q2-2026; separate portfolio transaction legs. Secondary: https://gambia.datawarehousepro.com/ → app.datawarehousepro.com/go/cbg; interactive macro data warehouse | Continuation 169: docs/GCR_GAMBIA_GMB_Q2_2026_CBG_BOP_QUARTERLY_REPORT_AND_DATAWAREHOUSE_SOURCE_GATE_CONTINUATION169_20261121.md | PARTIAL / NOT PASS; Q2 BOP report confirmed but only financial-account net totals; no portfolio legs; data warehouse app shell, no export payload | Closed for same PDF-as-dual-leg assumption and same app-shell inspection path | Distinct official detailed Q2 BOP table or documented public API/export payload exposing separate portfolio assets/liabilities |
- Do not infer zero from omission; do not use Q2 financial-account net USD95.4m, older 2017/18 portfolio rows, IIP stocks or IMF-only rows as national dual-leg validation. No IMF re-query/cohort rebuild.


## Continuation 170 — GIN Guinea route fingerprint update (2026-11-21)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| GIN Guinea | BCRG; https://www.bcrg-guinee.org/22eme-reunion-ordinaire-du-comite-de-politique-monetaire-de-la-republique-de-guinee/; 22nd MPC Q2-2026 document page (download URL unresolved). Secondary: https://www.bcrg-guinee.org/satistiques/balance-des-paiements/; BOP statistics page | Continuation 170: docs/GCR_GUINEA_GIN_Q2_2026_BCRG_OFFICIAL_BOP_SOURCE_BOUNDARY_AND_REPORTING_ROUTE_CONTINUATION170_20261121.md | PARTIAL / NOT PASS; official index/pages found; rendered Q2 data download/API not exposed; prior BCRG report format contains net portfolio only | CLOSED for same static page-only inspection; historical 2024–Q1 2025 net rows are not Q2-2026 evidence | A distinct official Q2-2026 downloadable report URL, public API/export payload or series endpoint with separate portfolio assets/liabilities |
- Do not use Q2 current-account surplus as portfolio evidence; do not back-solve from historic net-only portfolio values; aggregate NOT_AUTHORIZED.


## Continuation 171 — LAO Lao PDR route fingerprint update (2026-11-21)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| LAO Lao PDR | Bank of the Lao P.D.R.; https://www.bol.gov.la/en/External_Sectors; External Sector Statistics catalogue, BOP row with Download Excel/Metadata columns; current BOP export links not exposed in indexed rendering; historical Table 13: https://www.bol.gov.la/en/fileupload/28-06-2024_1719576615.pdf | Continuation 171: docs/GCR_LAO_PDR_LAO_Q2_2026_BOL_OFFICIAL_BOP_DUAL_LEG_SOURCE_BOUNDARY_CONTINUATION171_20261121.md | PARTIAL / NOT PASS; official catalogue located; historic 2023 Table 13 split portfolio assets/liabilities; Q2-2026 raw export/legs not captured; catalogue page direct open HTTP 502 | Closed for identical External_Sectors page retrieval through same 502 path; historic 2023 table is schema-only | Actual BOL download Excel/metadata URL, distinct official BOL export/API or new supported retrieval path exposing Q2-2026 separate legs |
- Historical BOL Q4/2016 table net-only; do not presume 2026 layout. No annual/H1/stock/IMF-only substitution or net-to-leg inference. Aggregate NOT_AUTHORIZED.


## Continuation 172 — LAO official NSDP export locator fingerprint (2026-11-21)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| LAO Lao PDR | Lao Statistics Bureau NSDP https://www.lsb.gov.la/lsb-en.htm → Balance of Payments → Browse Data: https://www.bol.gov.la/statistics/BOP6_Lao%20PDR.xlsx ; Download in SDMX: https://www.bol.gov.la/statistics2/BOP6_Lao%20PDR.xml ; DSBB Metadata: https://dsbb.imf.org/egdds/dqaf-base/country/LAO/category/BOP00 | Continuation 172: docs/GCR_LAO_PDR_LAO_Q2_2026_BOL_NSDP_SDMX_EXPORT_LOCATOR_DISCOVERY_CONTINUATION172_20261121.md | Exact official XLSX/XML/metadata locators PASS; XLSX/XML retrieval HTTP 400 timeout; no bytes/hash/observations; Q2 dual legs NOT_VERIFIED; PARTIAL / NOT PASS | Closed for same direct XLSX/XML fetch route after timeout | Genuinely new supported byte-transfer capability or distinct official mirror/export endpoint |
- No Q2-2026 or portfolio-leg claims until file inspection. Historical 2023 Table 13 remains schema-only; aggregate NOT_AUTHORIZED.


## Continuation 173 — LAO BOL/NSDP retrieval cross-check (2026-11-21)
| Country | Route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| LAO Lao PDR | NSDP https://www.lsb.gov.la/lsb-en.htm → XLSX https://www.bol.gov.la/statistics/BOP6_Lao%20PDR.xlsx ; SDMX XML https://www.bol.gov.la/statistics2/BOP6_Lao%20PDR.xml ; DSBB https://dsbb.imf.org/egdds/dqaf-base/country/LAO/category/BOP00 ; IMF registry https://sdmxcentral.imf.org/data/registrations.html | Continuation 173 report | XLSX/XML HTTP 502 on live click; DSBB generic dynamic shell; no LAO match in inspected IMF public registrations page; no bytes/hash/observations; PARTIAL | Closed for same direct links and same registry-page lookup | Distinct official BOL mirror/export, public NSDP data service, or new supported byte-transfer capability |
- No conclusion that data are absent; no Q2 portfolio leg claims; aggregate NOT_AUTHORIZED.


## Continuation 174 — LKA Sri Lanka official Q2 BOP dual-leg source fingerprint (2026-11-21)
| Country | Official route / fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| LKA Sri Lanka | Ministry of Finance Sri Lanka, Budget Economic and Fiscal Position Report–2027, issued 12-Nov-2026, official PDF https://treasury.gov.lk/api/file/04b45c52-3ded-4621-86c7-b8c67455c9d8 , Table 7 page 102, BOP 2026, USD mn, explicitly sourced to CBSL; Q2 provisional portfolio assets +26, liabilities -351 | Continuation 174 report | Separate legs present; both independently match archived IMF raw at whole USD-million rounding; same-vintage bridge and primary CBSL raw hash pending; strong reconciliation / provisional | Do not repeat Table 7 extraction; no Macro Lab secondary data; no IIP stock | Underlying CBSL Table 2.10 export/metadata or release revision date becomes accessible |
- Archived IMF raw row values: assets +25,676,196.5415909 USD; liabilities -350,932,889.850796 USD. These round to national +26/-351 USD mn. National table values provisional. Aggregate NOT_AUTHORIZED.


## Continuation 175 — LKA CBSL Table 2.10 source-version / access fingerprint (2026-11-21)
| Country | Route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| LKA Sri Lanka | Official CBSL External Sector page https://www.cbsl.gov.lk/en/statistics/statistical-tables/external-sector ; exact Table 2.10 workbook locator https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/statistics/sheets/table2.10_20260930_e.xlsx | C175 report | Official landing page identifies quarterly BPM6 BOP; page and XLSX direct retrieval HTTP 403; third-party metadata reports filename date 2026-09-30, Last-Modified 30-Sep-2026 15:06:48 GMT, SHA-256 2d6e3ebd5c4305028a3693d9e1c25a0c64c606616f0b24cf334695e1ad3d62f6; hash not independently verified, bytes not captured; vintage bridge NOT_ESTABLISHED | Do not repeat same direct CBSL page/XLSX fetch through same paths; do not treat third-party hash as verified | Genuinely different supported byte-transfer route or official alternate download endpoint |
- CBSL-authored revision-policy article says quarterly BOP releases revise monthly statistics and annual publication revises two consecutive years; no exact Q2-2026 revision vintage identified. LKA provisional; aggregate NOT_AUTHORIZED.


## Continuation 176 — LKA Table 2.10 secondary series and revision-risk fingerprint (2026-11-21)
| Country | Route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| LKA Sri Lanka | Macro Lab series pages attributed to CBSL Table 2.10: assets https://macrolab.lk/data/series/LK.EXT.BOP_Q.ASSETS_FINANCIAL_ACCOUNT_PORTFOLIO_INVESTMENTS.Q/ ; liabilities https://macrolab.lk/data/series/LK.EXT.BOP_Q.LIABILITIES_FINANCIAL_ACCOUNT_PORTFOLIO_INVESTMENTS.Q/ ; equity liabilities https://macrolab.lk/data/series/LK.EXT.BOP_Q.LIABILITIES_FINANCIAL_ACCOUNT_PORTFO_S_EQUITY_AND_INVESTMENT_FUND_SHARES.Q/ ; debt liabilities https://macrolab.lk/data/series/LK.EXT.BOP_Q.LIABILITIES_FINANCIAL_ACCOUNT_PORTFOLIO_INVESTMENTS_DEBT_SECURITIES.Q/ | C176 report | Secondary Q2 values corroborate CBSL Table 2.10 release dated 30-Sep-2026; CSV/JSON raw export not captured; primary CBSL bytes/hash unavailable; 2021 old-mirror discrepancies reported; vintage bridge NOT_ESTABLISHED | Do not repeat HTML series-page extraction or promote secondary data to primary | New official CBSL/SDDS export or explicit official release-vintage metadata |
- LKA provisional; aggregate NOT_AUTHORIZED. Historical discrepancy values and caveats are detailed in C176.


## Continuation 177 — LKA official SDDS BOP.xlsx route fingerprint (2026-11-21)
| Country | Route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| LKA Sri Lanka | CBSL SDDS NSDP https://www.cbsl.gov.lk/en/node/1809 → BOP “More Data” → https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/statistics/sdds/BOP.xlsx | C177 report | Distinct official locator PASS; linked NSDP page last updated 11-Nov-2017 and shows Q2/17; XLSX retrieval HTTP 400 unsupported content-type; container download failed; bytes/hash/Q2-2026 content NOT_CAPTURED | Do not retry same click/download path; do not treat stale 2017 NSDP as current | New supported byte-transfer route or refreshed official SDDS/NSDP link |
- LKA remains provisional; aggregate NOT_AUTHORIZED.


## Continuation 178 — LSO Lesotho route fingerprint update (2026-11-21)
| Country | Authority / exact route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| LSO Lesotho | Central Bank of Lesotho Statistical Research Portal https://statisticalwebportal.azurewebsites.net/ → Balance of Payments 6 category → `BPI_BPM6_XDC` Portfolio investment, Million Maloti; CBL Quarterly Economic Review September-2025 Table 19 | Continuation 178: `docs/GCR_LESOTHO_LSO_Q2_2026_CBL_BPM6_PORTAL_PORTFOLIO_DUAL_LEG_SOURCE_BOUNDARY_CONTINUATION178_20261121.md` | PARTIAL / NOT PASS; official BOP6 catalogue exposes one aggregate portfolio series only; Q2-2026 separate national portfolio assets/liabilities NOT_CAPTURED; report-family table is net-only and ends Q3-2025 | CLOSED for treating BPI_BPM6_XDC or “Portfolio Investments net” as dual-leg evidence; government-finance balance-sheet assets/liabilities are wrong source family | Distinct official Q2-2026 detailed BOP report/export/API exposing separate portfolio asset and liability transaction legs, with supported raw-byte capture |
- LSO is in the immutable 63-country cohort; no IMF re-query/cohort rebuild. Aggregate NOT_AUTHORIZED.


## Continuation 179 — MNG Mongolia route fingerprint update (2026-11-21)
| Country | Authority / exact route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| MNG Mongolia | National Statistical Office of Mongolia PxWeb; https://data.1212.mn/pxweb/en/NSO/NSO__Economy%2C%20environment__Balance%20of%20Payments/DT_NSO_0100_001V10_quarter.px/ ; table `DT_NSO_0100_001V10_quarter`; Bank of Mongolia source; quarterly BOP; million USD; Q2-2026 period code `2026-2`; PxWeb API base documented as https://data.1212.mn/api/v1 | Continuation 179: `docs/GCR_MONGOLIA_MNG_Q2_2026_NSO_PXWEB_BOP_QUARTERLY_SOURCE_AND_API_GATE_CONTINUATION179_20261121.md` | PARTIAL / NOT PASS; official table and metadata PASS; 69 indicator labels/codebook not captured; separate portfolio legs not verified; Q2 observations and raw API response/hash NOT_CAPTURED; metadata update-date discrepancy remains | Do not use net-only or IMF-only rows; no API response claimed; no guessed indicator codes or back-solving | Successful supported PxWeb metadata/codebook and JSON-stat2 query returning explicit portfolio asset/liability observations for `2026-2`, with original response bytes/hash and vintage metadata |
- MNG fixed-cohort member; no IMF re-query/cohort rebuild; aggregate NOT_AUTHORIZED.


## Continuation 180 — MNE Montenegro official route fingerprint (2026-11-21)
| Country | Authority / exact route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| MNE Montenegro | CBCG BPM6 BOP page https://www.cbcg.me/en/statistics/statistical-data/international-economic-relations/balance-of-payments → BPM6 2010–2026 archive ZIP https://www.cbcg.me/slike_i_fajlovi/fajlovi/fajlovi_publikacije/statistika/bop_sep_2026.zip ; MONSTAT NSDP https://monstat.org/cg/page.php?id=1491&pageid=1491 → BOP Download in SDMX → https://dsbb.imf.org/xml/MNE/BOP6_Montenegro.xml ; Browse Data legacy CBCG endpoint https://www.cb-cg.org/eng/index.php?mn1=statistics&mn2=international_economic_relations&mn3=balance_of_payments | Continuation 180 report: `docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_BOP6_NSDP_SDMX_SOURCE_BOUNDARY_CONTINUATION180_20261121.md` | PARTIAL / NOT PASS; official CBCG page and Q2 release calendar PASS; ZIP transfer HTTP 400 application/zip; SDMX XML transfer HTTP 400 text/xml; Browse Data timeout; no Q2 separate portfolio legs or raw hashes; exact fixed-cohort row membership pending recheck | Do not retry same ZIP/XML/legacy Browse endpoints via same transfer method; do not treat locator as parsed data | New supported transfer mechanism or distinct official export endpoint yielding raw Q2-2026 dual-leg bytes, plus exact MNE cohort row verification |
- IIP and external-debt sources are not BOP portfolio transaction legs; no net-to-leg back-solving. Aggregate NOT_AUTHORIZED.


## Continuation 181 — POL Poland official route fingerprint update (2026-11-21)
| Country | Authority / route | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| POL Poland | NBP current BOP English PDF https://static.nbp.pl/dane/bilans-platniczy/bopa_en.pdf (PLN million); NBP public reporting list https://sprawozdawczosc.nbp.pl/pages/information/publication/common-publication-list.jsf; NBP Web API https://api.nbp.pl/en.html (exchange rates only) | C181 report docs/GCR_POLAND_POL_Q2_2026_NBP_USD_DUAL_LEG_PUBLICATION_SEARCH_CLOSURE_CONTINUATION181_20261121.md | PARTIAL / NOT PASS; prior Q2 legs exist in PLN; no current matched USD Q2 dual-leg table or transaction-date/currency weights; no USD conversion or same-vintage bridge | Do not retry same failed NBP XLSX/PDF transfer or convert PLN totals using daily/quarterly FX means without transaction weights | New official USD Q2 dual-leg aggregate or dated transaction-level currency/amount source with vintage metadata |


## Continuation 182 — MNE Montenegro official table-export route fingerprint update (2026-11-21)
| Country | Authority / route | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| MNE Montenegro | CBCG Bulletin archive https://cbcg.me/en/publications/regular-publications/cbcg-bulletin → Bulletin 9/2026 PDF https://cbcg.me/slike_i_fajlovi/fajlovi/fajlovi_publikacije/biltencbcg/2026/bilten_9-2026.pdf → BOP Tables 5.1–5.4 “download tables” affordance | C182 report docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_BULLETIN_9_2026_TABLE_EXPORT_LOCATOR_CONTINUATION182_20261121.md | PARTIAL / NOT PASS; official PDF and methodology verified; export affordance identified, but linked table payload URL/bytes/hash and separate Q2-2026 portfolio legs not captured | Do not repeat C180 ZIP/XML/legacy Browse failures; PDF table link locator is new and may be resolved via supported link-annotation/download route | Raw official Tables 5.1–5.4 workbook/CSV with Q2-2026 asset/liability rows, metadata and SHA-256 |


## Continuation 183 — MNE CBCG Bulletin PDF annotation access boundary (2026-11-21)
| Country | Route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| MNE Montenegro | CBCG Bulletin 9/2026 PDF, BOP section printed p.55/PDF p.54, Tables 5.1–5.4 “download tables” annotation | C183 report: `docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_BULLETIN_PDF_ANNOTATION_ACCESS_AUDIT_CONTINUATION183_20261121.md` | PDF and methodology reverified; available extraction exposes annotation text but not target URL; PDF byte download failed; table bytes/hash and Q2 separate portfolio legs NOT_CAPTURED; PARTIAL / NOT PASS | Closed for repeating same PDF text extraction/search and identical direct download attempt | A genuinely different supported PDF annotation extractor or distinct official workbook/CSV/API export locator |
- C183 does not establish that tables are absent; it records an access/tool boundary only. No guessed URL, timestamp, MIME, or hash. Fixed cohort unchanged; MNE remains PARTIAL; aggregate NOT_AUTHORIZED.


## Continuation 184 — MKD North Macedonia NBRNM quarterly BOP route fingerprint (2026-11-21)
| Country | Authority / route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| MKD North Macedonia | NBRNM PxWeb, table “Balance of Payments, Republic of North Macedonia, financial account, by quarters”, matrix ES-001; SSO Bulletin 10/2026 BOP table | C184 report: `docs/GCR_NORTH_MACEDONIA_MKD_Q2_2026_NBRNM_PXWEB_AND_SSO_PORTFOLIO_SOURCE_BOUNDARY_CONTINUATION184_20261121.md` | Cohort row PASS; NBRNM official table metadata PASS (210 items, 114 quarters, million EUR/USD); SSO Q2-2026 portfolio net +227.7 USDm PASS as net-only; separate portfolio legs and raw query/export bytes/hash NOT_CAPTURED; PARTIAL / NOT PASS | Do not use SSO net as dual legs; do not relabel financial-account-wide net acquisition +144.9 or net incurrence +431.0 as portfolio-specific legs; do not repeat inaccessible methodology/revision PDF retrieval via same path | Successful official NBRNM PxWeb metadata/codebook + selected Q2-2026 portfolio asset/liability observation query, with original bytes/hash and revision metadata |
- MKD exact fixed-cohort row: both IMF legs present; national validation pending; aggregate NOT_AUTHORIZED. No cohort rebuild or IMF re-query.


## Continuation 185 — Indonesia (IDN) BI sign-presentation route fingerprint (2026-11-21)
| Country | Authority / exact source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| IDN Indonesia | BI official BOP metadata `Indonesia_Summary_Balance_of_Payments_.pdf`, Section 4.3 (BPM6 concepts, published financial-account signs remain BPM5 inflow/outflow); BI SEKI Table V.7 `https://www.bi.go.id/SEKI/tabel/TABEL5_7.pdf`; IMF BPM6 Compilation Guide Table 8.10 | C185 report: `docs/GCR_INDONESIA_IDN_Q2_2026_BI_BPM5_TO_IMF_BPM6_SIGN_CROSSWALK_CONTINUATION185_20261121.md` | Asset sign crosswalk PASS; liability sign retained PASS; both Q2 numeric residuals within ±0.5 USDm PASS; BI Q2** very temporary; same-vintage/revision identity NOT_ESTABLISHED; overall PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED | Do not repeat the already completed exact IMF retrieval or sign-crosswalk derivation; do not reverse both legs or infer from net | New official BI SEKI V.7 Q2 revision/vintage record or a documented BI↔IMF same-vintage observation bridge |
- Reused existing cohort and exact-key receipt; no IMF re-query or cohort rebuild.


## Continuation 186 — IDN BI Q2-2026 revision-vintage fingerprint (2026-11-21)
| Country | Authority / source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| IDN Indonesia | Bank Indonesia, *Neraca Pembayaran Indonesia — Realisasi Triwulan III 2026*, published 20-Nov-2026; official PDF Table 7 p.37 and Box 1 p.28; https://www.bi.go.id/id/publikasi/laporan/Documents/NPI_Tw-III_2026.pdf | C186 report: `docs/GCR_INDONESIA_IDN_Q2_2026_BI_NOV2026_REVISION_VINTAGE_RECHECK_CONTINUATION186_20261121.md` | Latest Q2 provisional legs: assets -1,466 USDm; liabilities +11,399 USDm; BI explicitly says Q1–Q2 2026 portfolio data revised due to LLD/ULN updates. BPM5→BPM6 mapping retained. Archived IMF 19-Nov snapshot residuals +21.605237 / +41.221642 USDm, outside ±0.5; same-vintage NOT_ESTABLISHED; PARTIAL / NOT PASS | Do not reuse superseded BI Q2** values (-1,488 / +11,440) as current; do not repeat sign crosswalk; no new IMF GET or cohort rebuild | Later archived IMF snapshot with explicit retrieval/revision metadata, or official IMF observation vintage metadata that can be matched to BI's 20-Nov-2026 release |
- C186 establishes a national revision after the archived IMF transport snapshot; it does not establish the underlying IMF observation's source vintage. Aggregate remains NOT_AUTHORIZED.


## Continuation 187 — India Q1-2026 RBI Table 42 release fingerprint (2026-11-21)
| Country / scope | Official source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| IND India, Q1-2026 | RBI Table 43 dated 22-Jun-2026 (₹ crore), Table 42 dated 22-Jul-2026 and 25-Aug-2026 (USDm); existing RBI October Table42 is Q2-only | C187 report: `docs/GCR_INDIA_IND_Q1_2026_RBI_TABLE42_RELEASE_PERSISTENCE_AUDIT_CONTINUATION187_20261121.md` | Q1 portfolio liabilities net -12,121 USDm and assets/by-India net +74 USDm unchanged in July/August; total -12,047. Existing IMF asset comparison PASS; liability residual -1,512.508347 USDm REVIEW; same-vintage/underlying cause NOT_ESTABLISHED; India Q1 PARTIAL / NOT PASS | Do not repeat the three RBI pages or IMF exact GET; no assumption that general revision policy proves this value changed | Distinct official RBI Q1 revision history / transaction-level liability series, or already archived IMF snapshot with explicit revision metadata |
- Q1 persistence does not explain the RBI/IMF liability residual; preserve REVIEW and aggregate NOT_AUTHORIZED.


## Continuation 188 — LKA CBSL page freshness / export fingerprint (2026-11-21)
| Country | Authority / source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| LKA Sri Lanka | CBSL External Sector official search-indexed page; update marker 01-Oct-2026 11:30; page describes BPM6 quarterly BOP 2012Q1–Latest | C188: `docs/GCR_SRI_LANKA_LKA_Q2_2026_CBSL_EXTERNAL_SECTOR_PAGE_FRESHNESS_AND_EXPORT_GATE_CONTINUATION188_20261121.md` | Page freshness metadata PASS; current Table 2.10 export URL/bytes/hash and revision ID NOT_CAPTURED; C174 Treasury dual legs remain provisional strong reconciliation; same-vintage NOT_ESTABLISHED; PARTIAL / NOT PASS | Do not repeat C175 direct Table 2.10 403, C177 stale 2017 SDDS BOP.xlsx route, or C176 secondary CSV/JSON click | Distinct official current export/API locator or an actual Table 2.10 Q2-2026 revision/vintage identifier |
- Page content update timestamp is not the statistical observation vintage. Aggregate NOT_AUTHORIZED.


## Continuation 189 — Guinea BCRG MPC attachment-link fingerprint (2026-11-21)
| Country | Official route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| GIN Guinea | BCRG 22nd MPC page https://www.bcrg-guinee.org/22eme-reunion-ordinaire-du-comite-de-politique-monetaire-de-la-republique-de-guinee/; visible “Télécharger” affordance | C189: `docs/GCR_GUINEA_GIN_Q2_2026_BCRG_MPC_DOWNLOAD_AFFORDANCE_AND_LINK_TARGET_ACCESS_GATE_CONTINUATION189_20261121.md` | Page PASS; attachment href/document URL NOT_EXPOSED; bytes/hash NOT_CAPTURED; Q2 separate portfolio legs NOT_CAPTURED; PARTIAL / NOT PASS | Do not guess URL or repeat same page extraction/static BOP page route | Distinct official attachment target or machine-readable BCRG export/API locator |
- This is an access-boundary record, not proof that national data are absent. Aggregate NOT_AUTHORIZED.


## Continuation 190 — Mongolia NSO PxWeb metadata API fingerprint (2026-11-21)
| Country | Official route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| MNG Mongolia | NSO PxWeb table `DT_NSO_0100_001V10_quarter`; exact API metadata route `https://data.1212.mn/api/v1/en/NSO/NSO__Economy%2C%20environment__Balance%20of%20Payments/DT_NSO_0100_001V10_quarter` | C190: `docs/GCR_MONGOLIA_MNG_Q2_2026_NSO_PXWEB_API_METADATA_ROUTE_RECHECK_CONTINUATION190_20261121.md` | Table metadata PASS; API URL retrieval not accessible in current bridge; indicator labels/codebook and Q2 portfolio A/L NOT_CAPTURED; PARTIAL / NOT PASS | Do not repeat same API URL/surface or guess indicator codes | Different supported official export or NSO/Bank of Mongolia data attachment |
- Q2-2026 national dual-leg validation remains incomplete; aggregate NOT_AUTHORIZED.


## Continuation 191 — MNG corrected PxWeb metadata endpoint fingerprint (2026-11-21)
| Country | Official route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| MNG Mongolia | Corrected PxWeb metadata endpoint ending `DT_NSO_0100_001V10_quarter.px`; official table currently shows update marker 09-Nov-2026 | C191: `docs/GCR_MONGOLIA_MNG_Q2_2026_NSO_PXWEB_CORRECTED_METADATA_ENDPOINT_AND_ACCESS_GATE_CONTINUATION191_20261121.md` | Endpoint syntax corrected, retrieval bridge still inaccessible; 69 indicator labels/codes and Q2 A/L cells NOT_CAPTURED; PARTIAL / NOT PASS | Do not repeat corrected URL through same retrieval surface; C190 omitted `.px` and is explicitly corrected | Distinct supported official export/attachment route or new raw payload |
- Page update marker is not an observation-level vintage. Aggregate NOT_AUTHORIZED.


## Continuation 192 — Albania legacy time-series route fingerprint (2026-11-21)
| Country | Official route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| ALB Albania | Bank of Albania legacy quarterly time-series detail: `https://www.bankofalbania.org/Statistics/External_sector_statistics/Balance_of_Payments/Time_Series-Balance_of_Payments.html?cregtab_id=705&evb=agregate&evn=agregate_detaje&periudha_id=3` | C192: `docs/GCR_ALBANIA_ALB_Q2_2026_BOA_Q2_RELEASE_CALENDAR_VS_LEGACY_TABLE_CEILING_CONTINUATION192_20261121.md` | Q2 release date PASS; legacy taxonomy EURm PASS; legacy method cites 2017 publication; Q2-2026 cells/export NOT_EXPOSED; PARTIAL / NOT PASS | Close same legacy Main-data route; do not repeat C140/C141 extraction | Distinct Q2-specific attachment, API response, or supported workbook export |
- The calendar date and landing-page update marker do not establish the Q2 observation vintage. Aggregate NOT_AUTHORIZED.


## Continuation 193 — IDN IMF vintage archive route fingerprint (2026-11-21)
| Country | Archive fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| IDN Indonesia | Repository archive docs/evidence/imf_bop_emde_20261119/exact_sample_checks/summary.json; 19-Nov-2026 IMF raw asset/liability receipts | C193: docs/GCR_INDONESIA_IDN_Q2_2026_IMF_ARCHIVED_VINTAGE_INVENTORY_AND_MATCH_GATE_CONTINUATION193_20261121.md | Later archived snapshot NOT_AVAILABLE; point-in-time vintage metadata NOT_AVAILABLE; same-vintage NOT_ESTABLISHED; PARTIAL / NOT PASS | Do not re-query IMF or repeat identical repository inventory | New archived IMF snapshot, official observation revision timestamp, or documented BI↔IMF vintage bridge |
- C186 residuals remain +21.605237 / +41.221642 USDm; aggregate NOT_AUTHORIZED.


## Continuation 194 — CHN SAFE time-series XLSX route fingerprint (2026-11-21)
| Country | Official route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| CHN China | SAFE BOP time-series page `https://www.safe.gov.cn/en/2019/0329/1496.html`; exact linked XLSX `https://www.safe.gov.cn/en/file/file/20260929/20c1e5e45d704a77b302ba234211a75b.xlsx` | C194: `docs/GCR_CHINA_CHN_Q2_2026_SAFE_OFFICIAL_TIMESERIES_WORKBOOK_LOCATOR_AND_RAW_ACCESS_GATE_CONTINUATION194_20261121.md` | Official href PASS; XLSX raw retrieval BLOCKED / NOT_CAPTURED; workbook cells and asset sign bridge NOT_ESTABLISHED; PARTIAL / NOT PASS | Do not retry same unsupported MIME/download route or substitute IIP/net | Exact workbook retrievable through supported file workflow or distinct official machine-readable export |
- Existing CHN magnitude checks remain unchanged; aggregate NOT_AUTHORIZED.


## C194 correction — CHN English/Chinese SAFE XLSX duplicate route (2026-11-21)
| Country | Route fingerprint | Evidence | Corrected status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| CHN China | SAFE English detail page `https://www.safe.gov.cn/en/2019/0329/1496.html` → XLSX `https://www.safe.gov.cn/en/file/file/20260929/20c1e5e45d704a77b302ba234211a75b.xlsx`; Chinese attachment route previously recorded in C136 | C135 and C136 reports; C194 was a repeat of the known English XLSX endpoint | Locator already known; raw XLSX remains BLOCKED / NOT_CAPTURED; C194 DUPLICATE / NO PROGRESS | Do not retry either known English/Chinese XLSX via same unsupported retrieval surfaces | A genuinely different supported file-transfer path or distinct official dataset/export is available |
- C136's COL next action is restored; inspect prior COL route history before any new action. Mandatory full preflight and read-back gate added to Master Ledger.


## Continuation 195 — MKD NBRNM PxWeb API metadata route fingerprint (2026-11-21)
| Country | Official route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| MKD North Macedonia | NBRNM ES-001 table `6_FinansiskaSmetkaTrimesecniEN.px`; tested PxWeb v1 metadata path ending in the same `.px` filename | C184 source report; C195 `docs/GCR_NORTH_MACEDONIA_MKD_Q2_2026_NBRNM_PXWEB_API_METADATA_ROUTE_ACCESS_GATE_CONTINUATION195_20261121.md` | Table metadata PASS; API retrieval inaccessible; codebook, Q2 portfolio A/L values, bytes/hash and vintage NOT_CAPTURED; PARTIAL / NOT PASS | Do not retry exact API URL through same retrieval surface; do not use SSO net-only or financial-account-wide legs | Supported API/export retrieval or distinct official Q2 portfolio dual-leg attachment |
- Aggregate NOT_AUTHORIZED.


## Continuation 196 — PER BCRP current catalogue scope fingerprint (2026-11-21)
| Country | Authority / exact route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| PER Peru | BCRP quarterly catalogue https://estadisticas.bcrp.gob.pe/estadisticas/series/trimestrales; USD-million financial-account series; Q2-2026; full-economy portfolio A/L | C196: docs/GCR_PERU_PER_Q2_2026_BCRP_CATALOGUE_REFRESH_AND_PUBLIC_ASSET_SCOPE_GATE_CONTINUATION196_20261121.md | Catalogue refresh PASS; private portfolio A/L PN39278BQ/PN39285BQ and public portfolio liability PN39404FQ listed; no public portfolio-specific asset series in displayed public-sector 25-series group; full-economy scope NOT_ESTABLISHED; PARTIAL / NOT PASS | Do not combine private portfolio assets with aggregate public-sector assets PN39402FQ; do not retry prior inaccessible BCRP API route through same retrieval surface | Distinct official public-sector portfolio asset transaction series or explicit official scope statement proving private asset series is full-economy |
- No Q2 raw values/bytes/hash captured; aggregate NOT_AUTHORIZED.


## Continuation 197 — ROU BNR Interactive Database route fingerprint (2026-11-21)
| Country | Authority / exact route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| ROU Romania | National Bank of Romania; https://www.bnr.ro/en/2550-interactive-database; Statistics → Interactive Database → Balance of payments; Q2-2026; total-economy portfolio investment transaction assets/liabilities | C197: docs/GCR_ROMANIA_ROU_Q2_2026_BNR_INTERACTIVE_DATABASE_OFFICIAL_ROUTE_DISCOVERY_CONTINUATION197_20261121.md | Distinct official route locator PASS; dynamic controls/table locator/export not exposed; Q2 A/L values and raw bytes/hash NOT_CAPTURED; ROU PARTIAL / NOT PASS | Not a repeat of closed ECB SDW API route; do not claim data retrieval | JS-capable browser executes official BNR query/export and captures exact Q2 dual legs, metadata, revision vintage and SHA-256 |
- Keep BNR external-custodian coverage caveat visible; aggregate NOT_AUTHORIZED.


## Continuation 198 — Cross-country interactive-portal execution gate (2026-11-21)
| Scope | Official route families | Evidence | Status | Duplicate / selection rule |
|---|---|---|---|---|
| ROU Romania | BNR Interactive Database; C197 official locator + IMF DSBB metadata | C198: `docs/GCR_INTERACTIVE_OFFICIAL_PORTAL_EXECUTION_CAPABILITY_GATE_CONTINUATION198_20261121.md` | Locator PASS only; current session lacks JS-capable browser action; Q2 A/L/export NOT_EXECUTED | Do not repeat JS-shell inspection or closed ECB API. Reopen only with actual interactive browser capability or user-supplied official export |
| GEO Georgia | NBG NSDP BOP SDMX label / Statistics Data UI | C154 + C198 | No BOP download href/target or data payload exposed in captured text; stale NSDP Q3/21 remains excluded; PARTIAL / NOT PASS | No repeat same page-shell inspection. Reopen only with exact official export/API target or browser capability |
| BIH Bosnia and Herzegovina | CBBH Panorama Necto | C156 + C198 | Anonymous portal and Excel/PDF controls documented; workboard/export NOT_EXECUTED | UI task requires actual JS-capable browser |
| MDA Moldova | BNM Reports Generator | C86 + C198 | Selectors and Generate/Export controls documented; report/export NOT_DONE | UI task requires actual JS-capable browser or user-supplied official export |
- Permanent rule: route type must be classified before task selection; UI route is not executable without an actual JS-capable browser action. Mark `NOT_EXECUTED — UI CAPABILITY UNAVAILABLE`; advance to a retrievable static official route. Never promote locator/page-shell discovery to data retrieval PASS.
- No country data or national validation promoted in C198; aggregate NOT_AUTHORIZED; immutable cohort and IMF archive unchanged.


## Continuation 199 — ARM current-domain CBA export route fingerprint (2026-11-21)
| Country | Official route fingerprint | Evidence | Status | Duplicate / selection rule |
|---|---|---|---|---|
| ARM Armenia | CBA Financial Account page https://www.cba.am/en/statistics/financial-account/275; exact Export all target https://www.cba.am/en/statistics/financial-account/275/export-all/; formats XLSX/XML/JSON; Q2-2026 BPM6 BOP portfolio A/L | C143 legacy XLS report + C199 docs/GCR_ARMENIA_ARM_Q2_2026_CBA_CURRENT_FINANCIAL_ACCOUNT_EXPORT_ROUTE_GATE_CONTINUATION199_20261121.md | New current-domain locator/control PASS; export target timed out; Q2 portfolio A/L and raw bytes/hash NOT_CAPTURED; ARM PARTIAL / NOT PASS | Do not retry C143 legacy XLS URL or same C199 export-all target via same retrieval surface. Reopen only on a distinct supported machine route or successful official export bytes |
- CBA metadata confirms USD million, quarterly BPM6 BOP and annual revision practice; Armstat Q2 NSDP summary omits separate portfolio flow line (not zero); IIP stocks excluded.
- No country validation promoted; aggregate NOT_AUTHORIZED; no IMF re-query/cohort rebuild. Apply C198 Execution-Mode Gate to future selections.


## Continuation 200 — 63-country master matrix inventory (2026-11-21)
- Immutable cohort source: `docs/evidence/imf_bop_emde_20261119/coverage_qa/2026Q2_both_legs_candidate_cohort.csv`, blob SHA-1 `31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8`.
- Consolidated matrix: `docs/GCR_63_COUNTRY_Q2_2026_NATIONAL_VALIDATION_MASTER_MATRIX_CONTINUATION200_20261121.md` and `docs/evidence/gcr/2026Q2_63_country_national_validation_master_matrix.csv`.
- Snapshot: 63 rows; stage SOURCE_FOUND 20 / DATA_CAPTURED 23 / BLOCKED 19 / NOT_STARTED 1 / FULL_PASS 0. Per-leg asset PASS 15, liability PASS 15; vintage PENDING 23, UNKNOWN 40. 63/63 remain outside FULL_PASS and aggregate admission remains NOT_AUTHORIZED.
- The matrix is a conservative inventory, not an exhaustive line-by-line re-audit. Use the latest country continuation as authority; no status promotion from a source locator, numerical rounding match, IIP stock, net-only figure, or publication date alone.
- No IMF re-query/cohort rebuild; immutable constraints retained.


## Continuation 200 — 63-country Q2-2026 master status matrix (2026-11-21)
- Added `docs/GCR_2026Q2_63_COUNTRY_MASTER_STATUS_MATRIX_CONTINUATION200_20261121.md` and machine-readable companion `docs/evidence/gcr_2026q2_country_master_status_matrix.csv`.
- Immutable cohort input reused unchanged: `docs/evidence/imf_bop_emde_20261119/coverage_qa/2026Q2_both_legs_candidate_cohort.csv`, blob SHA `31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8`; 63 rows, both IMF Q2 legs present for each. No cohort rebuild or IMF re-query.
- Bounded inventory snapshot: SOURCE_FOUND or later 58/63; DATA_CAPTURED 12; ASSET_PASS 6; LIABILITY_PASS 6; VINTAGE_PASS 0; FULL_PASS 0; BLOCKED 24; NOT_STARTED 4. All aggregate_admission remain NOT_AUTHORIZED.
- Important limitation: matrix is a first conservative inventory, not exhaustive 63-country report-history re-audit. NOT_STARTED means no evidence surfaced in bounded inventory, not proof of no prior work. The per-country notes and gates are explicit in the matrix; statuses must be refined only after exact report inspection.
- Next: complete exhaustive 63-country report-history audit, then reconcile leg-specific and vintage statuses. Never promote a country to FULL_PASS without both separate national legs, scope/sign/scale, same-vintage and provenance gates.


## Continuation 201 — 63-country Q2-2026 national validation matrix reconciled (2026-11-21)
- Immutable cohort CSV SHA-1: `31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8`; exactly 63 unique members.
- Matrix CSV: `docs/evidence/gcr/2026Q2_63_country_national_validation_master_matrix.csv`; explicit YES/NO flags added for NOT_STARTED, SOURCE_FOUND, DATA_CAPTURED, ASSET_PASS, LIABILITY_PASS, VINTAGE_PASS, FULL_PASS and BLOCKED.
- Exact cohort-to-matrix reconciliation: 63/63; missing 0; extra 0; duplicate 0.
- Current stages: NOT_STARTED 1; SOURCE_FOUND 20; DATA_CAPTURED 23; BLOCKED 19. Therefore 40 countries remain below DATA_CAPTURED (20+19+1); 23 have captured national values, not necessarily accepted.
- Independent gates: ASSET_PASS 15; LIABILITY_PASS 15; VINTAGE_PASS 0; FULL_PASS 0. These gate counts overlap; do not sum them.
- No country has FULL_PASS; aggregate remains NOT_AUTHORIZED. Matrix is a status inventory, not a complete line-by-line re-audit of every historical report; latest country continuations control promotions.
- Detail: `docs/GCR_63_COUNTRY_Q2_2026_NATIONAL_VALIDATION_MASTER_MATRIX_RECONCILIATION_CONTINUATION201_20261121.md`.
- CSV update commit: `f596dc889642e3a9262f2fd7b7dc9b02a6a57a0a`; CSV blob SHA-1: `45e466c72c034d460dfccf57474b07bfb6d12ea9`.
- Preserve immutable cohort, no IMF re-query/rebuild, no unsupported inference, ₹0, and all V11.3 production invariants.


## Continuation 200 — 63-country national validation master matrix (2026-11-21)
| Artifact | Result |
|---|---|
| Immutable cohort | 63 rows; both IMF entries present; unchanged |
| Master matrix | Existing file upgraded in place with normalized status columns |
| Membership/period/entry alignment | 63/63 exact; 0 mismatches |
| Overall statuses | SOURCE_FOUND 20; DATA_CAPTURED 23; BLOCKED 19; NOT_STARTED 1; FULL_PASS 0 |
| Vintage | No VINTAGE_PASS established in this baseline |
| Aggregate | NOT_AUTHORIZED |
- Report: `docs/GCR_63_COUNTRY_Q2_2026_NATIONAL_VALIDATION_MASTER_MATRIX_AUDIT_CONTINUATION200_20261121.md`.
- DATA_CAPTURED is not FULL_PASS; inspect original gate and country report before promotion. Blocked route fingerprints remain closed absent new evidence.


### C201 read-back correction — final matrix snapshot
- Final read-back matrix CSV blob SHA-1: `64bb4a85cb2f004b5faa906b6353a6f71ecb9ad2`. The CSV currently has 63 data rows and 30 columns, including the eight requested YES/NO status flags plus detailed source/data/asset/liability/vintage/overall status and evidence_ref fields.
- The earlier C201 CSV commit blob SHA `45e466c72c034d460dfccf57474b07bfb6d12ea9` is a prior intermediate snapshot; use the final read-back blob SHA above.
- Recomputed from the final CSV: NOT_STARTED 1; SOURCE_FOUND 20; DATA_CAPTURED 23; BLOCKED 19; ASSET_PASS 15; LIABILITY_PASS 15; VINTAGE_PASS 0; FULL_PASS 0. Cohort membership remains exact 63/63.
- Interpretation unchanged: 40 are below DATA_CAPTURED; 23 have national data recorded but remain short of FULL_PASS; all 63 remain not fully accepted; aggregate NOT_AUTHORIZED.


## Continuation 202 — Nigeria NGA historical evidence reconciliation (2026-11-21)
- Existing report `docs/GCR_IMF_BOP_SCALE_RECONCILIATION_NIGERIA_20261119.md` was inspected; CBN Q2-2026 BOP Highlights national source and both portfolio legs are already captured. Six comparisons (assets/liabilities across Q2-2025, Q1-2026, Q2-2026) PASS within the report's ±USD 5m rounding tolerance. Q2-2026 is provisional; same-vintage bridge remains pending.
- Corrected stale NGA row in `docs/evidence/gcr/2026Q2_63_country_national_validation_master_matrix.csv`: DATA_CAPTURED; ASSET_PASS; LIABILITY_PASS; VINTAGE_PENDING; FULL_PASS=NO; aggregate NOT_AUTHORIZED. evidence_ref now points to the Nigeria report.
- Final matrix blob SHA-1 read-back verified: `f9d68b4a24d92c41e6c72db776d89254a8f6d7de` (63 rows, 30 columns; NGA row verified).
- Detail: `docs/GCR_NIGERIA_NGA_Q2_2026_HISTORICAL_EVIDENCE_MATRIX_RECONCILIATION_CONTINUATION202_20261121.md`.
- Recomputed stages after this single-country correction: SOURCE_FOUND 19; DATA_CAPTURED 24; BLOCKED 19; NOT_STARTED 1; ASSET_PASS 16; LIABILITY_PASS 16; VINTAGE_PASS 0; FULL_PASS 0. Below DATA_CAPTURED: 39. Counts are not additive across independent gates.
- No IMF re-query/cohort rebuild; aggregate remains NOT_AUTHORIZED; ₹0; all production invariants unchanged; UNKNOWN never PASS.


## Continuation 203 — PAK Pakistan matrix status correction (2026-11-21)
| Country | Existing evidence / report | Corrected matrix status | Duplicate prevention / open gate |
|---|---|---|---|
| PAK Pakistan | C51–C52 in `docs/GCR_PAKISTAN_PAK_Q2_2026_SBP_PORTFOLIO_SOURCE_BOUNDARY_AUDIT_20261120.md`; C203 detail: `docs/GCR_PAKISTAN_PAK_Q2_2026_HISTORICAL_EVIDENCE_MATRIX_RECONCILIATION_CONTINUATION203_20261121.md` | DATA_CAPTURED; asset PASS; liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED | Do not repeat SBP source fetch, archived IMF row extraction, BPM6 sign crosswalk or 2/2 numeric comparison. Reopen vintage only on observation-specific SBP revision history or an exact IMF same-vintage receipt/bridge. |
- Matrix CSV read-back SHA-1: `2e9b5a9246cebc249acc2e615cae5e43d4d8f4ac`; 63 rows / 30 columns. Counts: SOURCE_FOUND 18; DATA_CAPTURED 25; BLOCKED 19; NOT_STARTED 1; ASSET_PASS 17; LIABILITY_PASS 17; VINTAGE_PASS 0; FULL_PASS 0.
- PAK remains PARTIAL / NOT PASS; no aggregate admission. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS; production invariants unchanged.


## Continuation 204 — BOL Bolivia historical matrix reconciliation (2026-11-21)
| Country | Authority / route fingerprint | Evidence | Corrected status | Duplicate decision / reopen only if |
|---|---|---|---|---|
| BOL Bolivia | BCB Q2-2026 VI Manual BOP workbook and time-series XLSX; Q2-2026 separate portfolio assets/liabilities | C158 report `docs/GCR_BOLIVIA_BOL_Q2_2026_BCB_OFFICIAL_BOP_SOURCE_BOUNDARY_AUDIT_CONTINUATION158_20261121.md`; C204 matrix reconciliation `docs/GCR_BOLIVIA_BOL_Q2_2026_HISTORICAL_EVIDENCE_MATRIX_RECONCILIATION_CONTINUATION204_20261121.md` | Official Q2 locators FOUND; both same-route XLSX retrievals HTTP 400; no bytes/values; BLOCKED / PARTIAL / NOT PASS | Do not retry identical XLSX routes via same retrieval surfaces. Reopen only with a distinct supported official export/byte-transfer path. No H1/annual substitution. |

- C204 corrected the stale BOL row in `docs/evidence/gcr/2026Q2_63_country_national_validation_master_matrix.csv` from NOT_STARTED/NOT_FOUND to BLOCKED with source_gate=FOUND, data_capture=NO, both national legs NOT_CAPTURED, vintage UNKNOWN, FULL_PASS=NO, aggregate NOT_AUTHORIZED.
- Matrix read-back: 63 rows; NOT_STARTED 0; SOURCE_FOUND 18; DATA_CAPTURED 25; BLOCKED 20; ASSET_PASS 17; LIABILITY_PASS 17; VINTAGE_PASS 0; FULL_PASS 0. Gate counts overlap.
- No IMF re-query/cohort rebuild, no national XLSX retry, no synthetic values, no production changes; UNKNOWN never PASS.


## Continuation 205 — IND India Q2-2026 official RBI dual-leg matrix fingerprint (2026-11-21)
| Country | Official source / period | Evidence | Corrected status | Duplicate prevention / remaining gate |
|---|---|---|---|---|
| IND India | RBI Table 42, Apr-Jun 2026, published 23-Oct-2026; USD million; BPM6 | docs/GCR_IMF_BOP_SCALE_RECONCILIATION_INDIA_CURRENT_VINTAGE_SUPPLEMENT_20261119.md; C205 docs/GCR_INDIA_IND_Q2_2026_HISTORICAL_EVIDENCE_MATRIX_RECONCILIATION_CONTINUATION205_20261121.md; crosswalk CSV blob 8ff2534dc730c822b20351530b9379fb86369cb2 | Q2 asset, liability and combined net each PASS within ±0.5 USDm; matrix DATA_CAPTURED; asset/liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED | Do not repeat RBI Table 42 Q2 capture, IMF comparison, or sign/scale mapping. Q1-2026 liability remains REVIEW under C187. Reopen only for exact RBI/IMF same-vintage bridge or Q1 underlying liability evidence. |
- Q2 raw RBI HTML SHA-256: 075c28122d588e5bce0ff45c8c8d5d8b453c53dc5b9a20f79d5cd3a6e54f5396. Archived crosswalk confirms Q2 residuals: asset -0.489413221 USDm; liability +0.240053743 USDm; combined net -0.270533037 USDm.
- C205 matrix read-back is pending; Q2 vintage remains PENDING and India is not FULL_PASS.


### C205 read-back closure — 2026-11-21
- Matrix row IND re-fetched from default branch and verified as DATA_CAPTURED / asset PASS / liability PASS / vintage PENDING / FULL_PASS NO / aggregate NOT_AUTHORIZED.
- Recomputed matrix: 63 rows; SOURCE_FOUND 17; DATA_CAPTURED 26; BLOCKED 20; NOT_STARTED 0; ASSET_PASS 18; LIABILITY_PASS 18; VINTAGE_PASS 0; FULL_PASS 0. Aggregate remains NOT_AUTHORIZED.
- C205 detail report and updated Master Ledger, Priority Queue, Registry and Matrix all re-fetched after writes. No additional source or data status was promoted.


## Continuation 206 — ARG matrix evidence-reference correction (2026-11-21)
- Existing ARG report `docs/GCR_ARGENTINA_ARG_Q2_2026_INDEC_IMF_PORTFOLIO_BOP_RECONCILIATION_20261120.md` confirms separate Q2-2026 numeric asset/liability comparisons PASS at published USDm rounding; same-vintage NOT_ESTABLISHED. Failed INDEC text/xml and Datos Argentina CSV routes remain closed for identical retries.
- Matrix defect: evidence_ref was stale placeholder despite existing report. Corrected evidence_ref only to the dedicated report basename; DATA_CAPTURED, ASSET_PASS, LIABILITY_PASS, VINTAGE_PENDING, FULL_PASS=NO, aggregate NOT_AUTHORIZED unchanged.
- Matrix commit `c8b346302cea6197b0de577ef26045fd7dc0eb70`; blob SHA-1 `1fa8a1e7c57b064ad58f51e6ae18ebe8c3336daf`; detail report `docs/GCR_ARGENTINA_ARG_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION206_20261121.md`.
- Do not repeat numerical comparison or closed vintage routes. Reopen only with a distinct official versioned Q2 source/revision record. No IMF re-query, cohort rebuild or production changes; UNKNOWN never PASS.


## Continuation 207 — BDI matrix evidence-reference correction (2026-11-21)
- BDI C155 BRB source-boundary report exists and documents historical Q4/Q3-2025 dual-leg tables, but explicitly does not capture Q2-2026 national legs. The matrix evidence_ref was stale placeholder.
- Corrected BDI evidence_ref only to `GCR_BURUNDI_BDI_Q2_2026_BRB_OFFICIAL_BOP_SOURCE_BOUNDARY_AUDIT_CONTINUATION155_20261121`. No Q2 data, unit/sign, comparison or vintage gate promotion.
- Matrix commit `641e119f6a7dd13a2fd4893bf3549592152acb62`; blob SHA-1 `7a27ec249675fb40721340f3ed065ca9a2c5bb5c`; C207 detail report `docs/GCR_BURUNDI_BDI_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION207_20261121.md`.
- BDI remains PARTIAL / NOT PASS; Q2 legs NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED. No repeated BRB/IMF routes; ₹0; UNKNOWN never PASS.


## Continuation 208 — MEX matrix evidence-reference correction (2026-11-21)
- Existing Banxico report already contains separate Q2-2026 asset/liability numeric PASS comparisons; the matrix evidence_ref remained a stale placeholder.
- Corrected MEX evidence_ref only to `GCR_MEXICO_MEX_Q2_2026_BANXICO_IMF_PORTFOLIO_BOP_RECONCILIATION_20261120`. Numeric gates remain PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED. Exact same-vintage bridge remains NOT_ESTABLISHED.
- Matrix commit `f9094b380ff959e13d59a9d68713cb35fe82e42c`; blob SHA-1 `efcc44b085abd2ff250a82c988b9a4fa2dc69c23`; C208 report `docs/GCR_MEXICO_MEX_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION208_20261121.md`.
- Do not repeat completed numeric comparison or infer vintage from close residuals. ₹0; UNKNOWN never PASS.


## Continuation 209 — Thailand THA Q2-2026 matrix evidence-link correction (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Registry, 63-country matrix and dedicated BOT–IMF report before selection. Rejected repeat numeric PASS and same-page source retrieval.
- Existing BOT report records Q2 assets +4,679.07 USDm and liabilities -238.36 USDm; archived IMF residuals +0.00342150334 / +0.001811289819 USDm, both PASS at ±0.005 USDm. BOT source remains preliminary; same-vintage NOT_ESTABLISHED.
- Corrected only THA matrix evidence_ref from NO_DEDICATED_REPORT_REF_IN_BASELINE to GCR_THAILAND_THA_Q2_2026_BOT_IMF_PORTFOLIO_DUAL_LEG_RECONCILIATION_20261120. THA remains DATA_CAPTURED; asset/liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_THAILAND_THA_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION209_20261121.md`. Matrix commit `0c3e3c46b5d56678295e2e02dfe0f4637ccc9b78`; matrix blob SHA `a9162af9a86514eaf78f741ba5e8c5927da50a7d`. Detail report commit `0be627c2d5aed9f94e017e4752602f71ad406209`.
- No BOT/IMF re-fetch, cohort rebuild, synthetic data or production change; ₹0; UNKNOWN never PASS.


## Continuation 210 — Costa Rica CRI Q2-2026 matrix evidence-link correction (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Registry, 63-country matrix and dedicated SECMCA/BCCR report before selection; no repeat numeric work or source retrieval.
- Existing report records Q2 portfolio assets +1,275.5 USDm and liabilities +1,167.5 USDm; residuals +0.04033796522 / -0.00633015469 USDm, both PASS at 0.1 USDm display precision. Direct BCCR raw-file SHA-256 and exact same-vintage bridge remain NOT_ESTABLISHED.
- Corrected only CRI matrix evidence_ref from NO_DEDICATED_REPORT_REF_IN_BASELINE to GCR_COSTA_RICA_CRI_Q2_2026_SECMCA_BCCR_PORTFOLIO_DUAL_LEG_NUMERIC_RECONCILIATION_CONTINUATION148_20261121. CRI remains DATA_CAPTURED; asset/liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_COSTA_RICA_CRI_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION210_20261121.md`. Matrix commit `a442364f24dc3bfae527e2a6d3965613da9d1138`; matrix blob SHA `027d23b1a5ba868dad697d92061425d6c7915c37`; detail report commit `f42b0369004e20c3bc1034c64885683b4d64cc85`.
- No SECMCA/BCCR re-fetch, IMF re-query/cohort rebuild, synthetic data or production change; ₹0; UNKNOWN never PASS.


## Continuation 211 — Ecuador ECU Q2-2026 matrix evidence-link reconciliation (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Task Registry, 63-country matrix and dedicated BCE report before selection. Rejected repeat numeric comparison and source retrieval.
- Existing BCE report records Q2 assets -595.2 USDm and liabilities +1,000.3 USDm; residuals -0.03583203999 / -0.048809 USDm, both PASS at 0.1 USDm publication precision. National raw-file SHA-256 NOT_CAPTURED; same-vintage NOT_ESTABLISHED.
- Corrected only ECU matrix evidence_ref from NO_DEDICATED_REPORT_REF_IN_BASELINE to GCR_ECUADOR_ECU_Q2_2026_BCE_PORTFOLIO_DUAL_LEG_NUMERIC_RECONCILIATION_CONTINUATION147_20261121. ECU remains DATA_CAPTURED; asset/liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Detail: `docs/GCR_ECUADOR_ECU_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION211_20261121.md`; matrix commit `7ab32d8bb18a77b6c4ed8837a71fc4de2d8b444d`; matrix blob SHA-1 `15b89466d49e1f38c2d9c01a9dd3041f7971126b`; detail report commit `b48a52c2b92ad0a61e8df2a4f7920218b27568de`.
- No BCE/IMF re-fetch, cohort rebuild, synthetic data or production change; ₹0; UNKNOWN never PASS.


## Continuation 212 — Philippines PHL Q2-2026 matrix evidence-link reconciliation (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Task Registry, 63-country matrix and controlling BSP–IMF report before selection. Completed parser/capture/numeric work and closed generic vintage-search routes were not repeated.
- Existing report records BSP Q2 assets +1,331 USDm and liabilities +1,798 USDm; IMF differences -0.35704894474 / +0.28261626536 USDm, both within ±0.5 USDm. Successful raw/parsed artifact and release parity are documented; same-vintage remains NOT_ESTABLISHED.
- Corrected only PHL matrix evidence_ref from NO_DEDICATED_REPORT_REF_IN_BASELINE to GCR_PHILIPPINES_PHL_Q2_2026_BSP_IMF_PORTFOLIO_DUAL_LEG_RECONCILIATION_20261120. Preserved DATA_CAPTURED, asset REVIEW, liability REVIEW, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED; no gate promotion.
- Detail: `docs/GCR_PHILIPPINES_PHL_Q2_2026_HISTORICAL_MATRIX_EVIDENCE_LINK_RECONCILIATION_CONTINUATION212_20261121.md`; matrix commit `4de3e0c125678ba9dfbe75b8358ae29478f9cdb8`, blob SHA-1 `a1a49e1d9517f09afcf584286d698aac637307a4`; report commit `270f5714db041305fd8839639804e2a4cb5c6c9e`.
- No BSP/IMF re-fetch, cohort rebuild, synthetic data or production change; ₹0; UNKNOWN never PASS.


## Continuation 213 — Cabo Verde CPV Q2-2026 BPM6 methodology conflict resolution (2026-11-21)
- Re-fetched current Master Ledger, Priority Queue, Historical Task Registry, 63-country matrix and C153 BCV source-gate report. Excluded repeated failed XLS retrieval; selected the distinct open BPM5/BPM6 methodology conflict.
- Official BCV June-2016 external-sector methodology explicitly documents BPM6 adoption, distinguishes BOP flows from IIP stocks, defines portfolio investment, and states BPM6 sign convention/gross reporting. The IMF e-GDDS BPM5 entry is therefore treated as likely legacy metadata, not current proof. The 12-Nov-2026 BCV methodology notice concerns monetary/financial statistics and does not supersede the external-sector note.
- Updated only CPV matrix descriptive note; retained SOURCE_FOUND, NOT_CAPTURED legs, UNKNOWN vintage, FULL_PASS NO and aggregate NOT_AUTHORIZED. No numeric gate promotion.
- Detail: `docs/GCR_CABO_VERDE_CPV_Q2_2026_BCV_BPM5_BPM6_METHODOLOGY_CONFLICT_RESOLUTION_CONTINUATION213_20261121.md`; matrix commit `d5c778f5ad1063a3d39ade392d2224bb6c04b1ce`, blob SHA-1 `1569f1eb77b5ad3eaddea881f72e5ca23ab5522e`; report commit `79d2ff1f143d1e17ce3b1d6013a101846978fd72`.
- No BCV XLS retry, IMF re-query, cohort rebuild, synthetic data or production change; ₹0; UNKNOWN never PASS.


## Continuation 214 — CPV C213 matrix evidence-reference read-back correction (2026-11-21)
- Preflighted the current Master Ledger, Priority Queue, Historical Task Registry and 63-country matrix; reopened C213. Found C213 had updated the CPV descriptive note but left evidence_ref at older C153.
- Corrected only CPV evidence_ref to `GCR_CABO_VERDE_CPV_Q2_2026_BCV_BPM5_BPM6_METHODOLOGY_CONFLICT_RESOLUTION_CONTINUATION213_20261121`. Matrix commit `e794becb96cf8342c3a285f156138b444f29731e`; blob SHA-1 `c14f4f8799e2c25cf054fbac4366c5840cf3c66e`.
- Preserved SOURCE_FOUND; data_capture NO; asset/liability NOT_CAPTURED; vintage UNKNOWN; FULL_PASS NO; aggregate NOT_AUTHORIZED. No numeric or country gate promotion.
- Detail: `docs/GCR_CABO_VERDE_CPV_Q2_2026_MATRIX_EVIDENCE_REFERENCE_READBACK_CORRECTION_CONTINUATION214_20261121.md`; report commit `f0483d5696df1122b98195e273de5b0363d58cdf`.
- No BCV XLS retry, IMF re-query, cohort rebuild, synthetic data or production changes; ₹0; protected invariants unchanged; UNKNOWN never PASS.


## Continuation 215 — ZAF official SARB daily FX API route discovery (2026-11-21)
- Preflighted current Master Ledger, Priority Queue, Historical Task Registry and 63-country matrix; reopened controlling ZAF reconciliation and C127 FX boundary. Existing liability PASS and asset REVIEW were not recalculated.
- Discovered official SARB OpenAPI contract: `GET /WebIndicators/HistoricalExchangeRatesDaily`; live snapshot identifies “Rand per US Dollar”, series `EXCX135D`, latest observation 2026-11-20 = 17.4429. OpenAPI also documents date-bounded `GetTimeseriesObservations/{timeseriesCode}/{startDate}/{endDate}`.
- Attempted Q2 2026 date-bounded endpoint; current retrieval channel returned inaccessible/internal error. No Q2 rows, raw bytes/hash or response metadata captured. This is a retrieval-channel boundary, not proof SARB lacks the data. BOP transaction FX convention remains NOT_ESTABLISHED; ZAF asset REVIEW / NOT PASS; aggregate NOT_AUTHORIZED.
- Updated only ZAF matrix descriptive note; all stage/gate fields preserved. Matrix commit `95540297274a9a6f001e7b0f49dd47050f5acce2`; blob SHA-1 `3758ed7d60f65fffeffbd43d7228ffeb92bbc3f6`.
- Detail: `docs/GCR_ZAF_Q2_2026_SARB_OFFICIAL_DAILY_FX_API_ROUTE_DISCOVERY_CONTINUATION215_20261121.md`; report commit `51b16cb4e839ca32337be1c6e1becfa4739f4a7f`.
- Next: obtain the documented historical payload through a supported HTTP/API-capable route; validate dates/coverage and only use a daily mean if SARB's BOP conversion convention supports it. No IMF re-query/cohort rebuild, synthetic data, tolerance widening or production change; ₹0; UNKNOWN never PASS.


### C215A — ZAF matrix gate-orientation correction (2026-11-21)
- Independent read-back found the ZAF matrix asset/liability gates inverted relative to the controlling reconciliation: matrix had asset PASS / liability REVIEW, while the report has asset REVIEW / liability PASS.
- Corrected matrix to asset_gate REVIEW, liability_gate PASS; status_ASSET_PASS NO, status_LIABILITY_PASS YES; asset_status DATA_CAPTURED, liability_status LIABILITY_PASS. Stage DATA_CAPTURED, vintage PENDING, FULL_PASS NO and aggregate NOT_AUTHORIZED preserved.
- Matrix correction commit `86dfe96ae4b3a71a78a0eebbabd4fd36bd4ac4e3`; blob `a4ed9fcf8732dd81a1d1563aaf5388ed6c2bbd0a`. C215 report addendum commit `96cf932d5345859c01b7fb92ade0986f992b0ec5`.
- New SARB API Q2 historical payload remains NOT_CAPTURED; asset FX REVIEW remains open. No gate promotion, IMF re-query, cohort rebuild, tolerance widening or production change; UNKNOWN never PASS.

## Continuation 217 — ZAF SARB Online Statistical Query export-family boundary (2026-11-21)
- Preflighted and re-fetched the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry and controlling C215/C215A/C216 reports before selection. Existing PASS work was excluded.
- Verified SARB's official Online Statistical Query workflow: KBP code/keyword search, available-version selection, frequency/date-range selection, and Excel/CSV/PDF/DOC exports for Quarterly Bulletin time series. The page documents the 29-Sep-2026 KBP1 Week 5 date-format change.
- Explicit boundary: this KBP-prefixed Quarterly Bulletin export facility is not proven to expose daily FX series EXCX135D. No code mapping, export URL or Q2 FX payload was guessed or claimed. It is not a substitute for the daily SARB API series.
- ZAF asset REVIEW / NOT PASS; liability PASS retained; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED. No matrix gate changes, IMF re-query, cohort rebuild or production change.
- Detail: docs/GCR_ZAF_Q2_2026_SARB_ONLINE_STATISTICAL_QUERY_EXPORT_FAMILY_BOUNDARY_CONTINUATION217_20261121.md.
- Next C218: establish whether any official KBP daily USD/ZAR series is documented and independently inspect the Selected Historical Rates export request via a supported HTTP-capable route. ₹0; UNKNOWN never PASS.
## Continuation 218 — ZAF official SARB KBP5339M monthly USD/ZAR series verification (2026-11-21)
- Preflighted current Master Ledger, GCR Priority Queue, Historical Task Registry and C216/C217. Completed daily API discovery, matrix correction and C217 export-family boundary were excluded from repeat work.
- Official SARB September 2026 Quarterly Bulletin, External economic accounts, p. S-114, identifies the USA Dollar monthly-average middle-rate series as (5339M), in SA cents per USD. Footnote: weighted average of banks' daily rates at approximately 10:30, weighted by banks' FX transactions.
- Q2 values verified: April 1,653.90 cents = R16.5390/USD; May 1,648.06 = R16.4806/USD; June 1,639.70 = R16.3970/USD. No quarterly aggregation.
- This is monthly KBP5339M, not daily API EXCX135D. The 10:30 footnote does not establish BOP portfolio-transaction conversion convention. Daily history and BOP methodology remain NOT_ESTABLISHED; ZAF asset REVIEW / NOT PASS; liability PASS retained; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_ZAF_Q2_2026_SARB_KBP5339M_OFFICIAL_MONTHLY_USD_ZAR_SERIES_VERIFICATION_CONTINUATION218_20261121.md. Next C219: verify any official daily USD/ZAR series separately and locate current SARB BOP portfolio FX conversion methodology. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS.
## Continuation 219 — ZAF SARB B03/B31 reporting-currency and FX-methodology boundary (2026-11-21)
- Re-fetched current Master Ledger, GCR Priority Queue and Historical Task Registry; reopened C127 methodology boundary and C216–C218 reports plus original ZAF numeric reconciliation. Completed work was excluded.
- New official sources inspected: SARB B03 guide (May 2021) and B31 guide (June 2021). Both use ZAR-thousand reporting; B03 requires accrual/transaction-time recording and market-price valuation for traded equity/debt; B31 covers quarterly cross-border transactions of institutional investors, records at transaction value/time and requires ZAR thousands.
- Neither public guide specifies the compiler-side FX rate source or method used to translate foreign-currency transaction records into published BOP USD series. IMF BPM6 3.104–3.106 supplies the international benchmark (transaction-date midpoint; daily average approximation; shortest-period average if daily unavailable; convert underlying flows before derived aggregates), but does not prove SARB's exact implementation.
- Prior ZAF liability arithmetic PASS and asset REVIEW remain historical arithmetic only; conversion-method equivalence remains NOT_ESTABLISHED. Daily EXCX135D payload NOT_CAPTURED; ZAF overall PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_ZAF_Q2_2026_SARB_B03_B31_REPORTING_CURRENCY_FX_METHODOLOGY_BOUNDARY_CONTINUATION219_20261121.md. ZAF public guide route is bounded/closed pending new evidence. Resume cohort rank-1 next country CHN per C127, without IMF re-query or cohort rebuild. ₹0; UNKNOWN never PASS.
## Continuation 220 — MNE CBCG Bulletin 9/2026 alternate-host route fingerprint update (2026-11-21)
- MNE route: CBCG Bulletin archive → official PDF `https://www.cbcg.me/slike_i_fajlovi/fajlovi/fajlovi_publikacije/biltencbcg/2026/bilten_9-2026.pdf` → printed page 54 Tables 5.1–5.4 download affordance.
- New evidence: alternate official `www` hostname successfully renders PDF; direct raw-byte transfer failed; hyperlink destination not exposed by text extraction. No table export URL/bytes/values/hash. Existing C182 ZIP/XML routes remain closed; this is only an alternate PDF rendering path.
- Status: PDF rendering PASS; export destination NOT_RESOLVED; national dual legs NOT_CAPTURED; MNE PARTIAL / NOT PASS. Reopen only on raw PDF annotation access or distinct official table export URL.
- Next candidate MNG NSO PxWeb API; require exact endpoint/request method from official documentation before any query. No guessed indicator codes or payload.
## Continuation 221 — MNG official NSO PxWeb API terms / route fingerprint (2026-11-21)
- Official NSO Terms of Use URL `https://www.nso.mn/en/terms_of_use`: OPEN DATA API exists; JSON/XML outputs; CC BY 4.0; maximum one request per second per IP.
- Official table `DT_NSO_0100_001V10_quarter` page confirms 69 Indicator values, 71 Quarter values, Q2 `2026-2`, million USD, quarterly frequency and Bank of Mongolia as source.
- Exact official API root/path, method, query schema and indicator keys NOT_DOCUMENTED in inspected official sources. No API call or national data extraction performed. MNG PARTIAL / NOT PASS; no aggregate authorization.
- Detail: docs/GCR_MONGOLIA_MNG_Q2_2026_NSO_PXWEB_OFFICIAL_API_CONTRACT_BOUNDARY_CONTINUATION221_20261121.md. Reopen only on official API contract/export evidence.

## Continuation 222 — MNG matrix evidence-reference/read-back correction (2026-11-21)
- Matrix evidence_ref corrected to C221 official API-contract boundary report; descriptive note records quarterly USDm/Q2 2026-2 metadata and the unresolved exact API contract.
- No country gate promotion: MNG BLOCKED; national A/L NOT_CAPTURED; vintage UNKNOWN; FULL_PASS NO; aggregate NOT_AUTHORIZED.
- Final matrix commit `2074feae218e6890088d95412fbf7a1013c71bbf`; C222 report commit `7eea1f9e2341be21351a7e5201e95aa3c49a283b`.
- Duplicate prevention: do not repeat C221 terms/table metadata checks or failed C179/C190/C191 API routes. Reopen only with official endpoint contract or official export bytes.


## Continuation 223 — GEO NBG Statistics Data route fingerprint
- Official NBG Statistics page and Statistics Data search surface verified; rendered content states static Excel/interactive dashboard dissemination but does not expose a Q2 BOP workbook locator, API contract or payload.
- C154 Q2 release/BPM5 and stale NSDP boundaries reused. Matrix evidence_ref corrected to C154; national data/gates unchanged. GEO remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Matrix commit `9655247cb907dee8e4846bd9dd33e6b5d91f67c0`; blob `de7b182d3a3debee674c35c1e9fd980e99ab83b3`; C223 report commit `e279d4262f50e73311d1e306c812efb7909fdf67`.
- Do not repeat C154 press-release/NSDP extraction; reopen only on an exact official Q2 BOP dataset locator or export/API contract.


## Continuation 224 — GIN BCRG attachment target route fingerprint
- Official 2026 archive entry and 22nd MPC article were reopened. Archive links to the article; article contains a “Télécharger” label but inspected content exposes no file URL, attachment name or payload. No guessed media/API route used.
- C170 remains controlling for Q2 BOP scope; no Q2 portfolio legs/raw bytes captured. GIN BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED.
- Matrix commit `0c4f29eebc6b508e7f17473a26f0c28f6bbd90be`; blob `d6b1986f1c029f0ea4b69dd77549e0b6cbd596b3`; C224 report commit `9415534d63c43c5d3d64acf3b225ad8fb0e7eb23`.
- Duplicate gate: do not repeat this article/archive inspection; reopen only on a distinct official attachment locator or data export/API.


## Continuation 225 — AZE CBAR external-sector route fingerprint
- Official route: CBAR External Sector Statistics index https://www.cbar.az/page-43/external-sector-statistics?language=en; 2026 section exposes eight publication entries; Interactive Statistic Database link routes to navigation.e-cbar.az but text retrieval returns an empty shell.
- Q2 bulletin Table 1.4 has asset/liability financial-account rows; portfolio remains combined with other investment (-302/+2,466 USDm). Not admissible as portfolio-only national legs. No raw detailed Q2 export captured.
- C225 report: `docs/GCR_AZERBAIJAN_AZE_Q2_2026_CBAR_EXTERNAL_SECTOR_INDEX_AND_Q2_COMBINED_CATEGORY_BOUNDARY_CONTINUATION225_20261121.md`; matrix commit `b85f7d9cfc927b7301bf91591ae0b004d54a0282`.
- Duplicate gate: do not repeat C146/C225 bulletin/index inspection; reopen only with distinct detailed Q2 portfolio-only export/API and revision metadata.


## Continuation 226 — BDI BRB June-2026 monthly indicators source fingerprint
- Official BRB index `https://www.brb.bi/indicateurs_de_conjoncture` lists a distinct June-2026 “Indicateur de conjoncture” PDF. The official 18-page PDF covers macro indicators, trade, FX, fiscal, monetary and banking statistics; it has no BOP section and no “Balance des paiements” text match.
- This is not the Q2 BOP report and contains no separate portfolio asset/liability transaction legs. No raw BOP data, Q2 portfolio values, revision metadata or hash captured.
- C155 historical dual-leg Q4/Q3-2025 reports and C207 matrix evidence correction remain controlling; no repeat of those tasks. BDI remains PARTIAL / NOT PASS; both legs NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED.
- C226 detail: `docs/GCR_BURUNDI_BDI_Q2_2026_BRB_JUNE_2026_INDICATEURS_NON_BOP_SOURCE_BOUNDARY_CONTINUATION226_20261121.md`. Duplicate gate: do not repeat this monthly indicators PDF; reopen only on a distinct official Q2 BOP portfolio dual-leg export/API with revision metadata.


## Continuation 227 — MYS matrix evidence-reference read-back correction
- Existing controlling report `GCR_MALAYSIA_MYS_Q2_2026_BNM_OFFICIAL_FX_AND_DUAL_LEG_RECONCILIATION_20261120.md` already contains official BNM 1200-middle raw capture, separate asset/liability numeric checks and the unresolved same-vintage boundary.
- Corrected only the MYS matrix evidence_ref to that report; retained asset/liability PASS, vintage PENDING, FULL_PASS NO and aggregate NOT_AUTHORIZED. No numeric gate promotion.
- Matrix commit `7e544e73de2aac8c8f12d1e6e43391ae00ec3f05`; C227 report: `docs/GCR_MALAYSIA_MYS_Q2_2026_MATRIX_EVIDENCE_REFERENCE_READBACK_CORRECTION_CONTINUATION227_20261121.md`; queue appended under C227.
- Duplicate gate: do not repeat BNM FX raw capture, monthly/daily mean QA, IMF row extraction or dual-leg numeric comparisons. Reopen only on new dated BNM/DOSM revision-cutoff evidence or later archived IMF vintage.


## Continuation 228 — Run #339 raw-source artifact allowlist root cause
- Run #339 artifact 14660032260 independently downloaded and inspected: 17 entries; raw NSE CSVs, sessions, acquisition diagnostics, security master and manifest absent, despite job log/QA recording 200 raw files.
- Run #416 artifact 14632139339 also lacks original raw files/manifest; it contains normalized 200-session data and security master only.
- Exact defect: prospective workflow upload-artifact path allowlist omitted `data/raw/sec_bhavdata_full_*.csv`, sessions, acquisition diagnostics and security master. Corrected those paths on isolated audit branch; commit `46f4a359f21da676cb0c92e874fb08f14ee20d90`.
- Future-run artifact proof PENDING; per-file URL/retrieval-time/bytes/SHA manifest NOT_DONE; historical Run #339 raw recovery BLOCKED. Do not redownload or fabricate original provenance.
- Detail: `docs/NSE_RUN339_RAW_SOURCE_ARTIFACT_PACKAGING_ROOT_CAUSE_AND_RETENTION_FIX_CONTINUATION228_20261121.md`. Duplicate prevention: do not repeat artifact inventory/hash inspection absent a new artifact; next step is verify the next bounded workflow artifact and then implement acquisition-time manifest capture.

## Continuation 229 — CDSL archive capture fingerprint and duplicate-prevention update
| Country / stream | Exact route fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| India FPI / CDSL daily archive | https://www.cdslindia.com/Publications/ArchiveDataAfter2009.aspx; GET; artifact 14527092174; capture 2026-11-19T11:57:09.076562Z; 73,784 bytes; displayed cutoff 02-Mar-2026 | docs/GCR_CDSL_DAILY_ARCHIVE_RAW_FRESHNESS_AND_ARITHMETIC_QA_CONTINUATION229_20261125.md; raw member SHA-256 aa2a03c6621772e52b0b9ac52f11b525d82f1ce80539554302eda861145304df | Raw capture / displayed arithmetic PASS; archive freshness/completeness NOT PASS / UNKNOWN | Do not repeat same artifact parse/hash/arithmetic. Preserve C39 30-Sep, C68 31-Oct and C229 02-Mar snapshots as distinct HTTP-200 bodies; no canonical archive body inferred. | New official capture with reproducible date-specific query/export contract and matched NSDL/CDSL reporting semantics. |
- C229 arithmetic: daily/March/YTD 75/75 purchases-sales-net identities; cumulative 8/8; INR category subtotal 3/3 exact; USD daily/March -0.01 USDm residual retained as REVIEW.
- Next: NSDL Archive fresh-state interactive date selection and View Report once, only through supported browser interaction; no stale ViewState replay or guessed POST body. If unavailable, retain NOT_DONE.

## Continuation 230 — NSDL archival permission gate reconciliation (2026-11-25)
- C76/C229 public-form handoff is subordinate to the current Continuity Ledger's explicit NSDL FPI/DII archival BLOCKED-pending-written-permission gate. No written permission evidence was found; no postback attempted or authorized.
- NSDL rows NOT_CAPTURED; matched-date NSDL/CDSL reconciliation NOT_DONE. No guessed POST, stale ViewState, scraping or reverse engineering. Detail: docs/GCR_NSDL_ARCHIVAL_PERMISSION_GATE_RECONCILIATION_CONTINUATION230_20261125.md.
- Duplicate prevention: do not execute NSDL archival until written permission is evidenced. CHN/COL/POL existing blocked routes remain closed; proceed only with a genuinely new official route after exact route-history preflight. ₹0; UNKNOWN never PASS.


## Continuation 231 — RWA BNR WebDash route fingerprint and NPL handoff closure (2026-11-25)
| Country | Exact route fingerprint / prior evidence | C231 finding | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| NPL Nepal | NRB External Sector BPM6 XLSX + NSDP BOP SDMX; C58/C94/C130 | Current NSDP BOP SDMX link still resolves to stale NEPAL_BOP_2024_Q1.xml; known XLSX locator unchanged; no new official Q2 API/export | PARTIAL / BLOCKED | Keep both known routes closed; no repeated unsupported XLSX/XML requests | Distinct official Q2 BOP API/export or supported XLSX byte route with exact new locator |
| RWA Rwanda | BNR https://www.bnr.rw/esstatistics June-30-2026 JS portal item; new official subdomain https://webdash.bnr.rw/; C97/C130 | WebDash indexed BOP data is annual 2019–2023, combined portfolio row; no Q2-2026 separate legs or API/export contract. BNR June item URL unresolved; H1 net +14 USDm excluded | PARTIAL / NOT PASS; Q2 legs NOT_CAPTURED | Do not retry identical JS shell or treat annual/H1 net as Q2; preserve C231 route fingerprint | Exact BNR downloadable June-2026 Q2 BOP dataset/API exposing separate asset/liability transactions, metadata and vintage |

- RWA matrix evidence_ref/note now points to C231; all acceptance gates unchanged (BLOCKED; asset/liability NOT_CAPTURED; vintage UNKNOWN; FULL_PASS NO; aggregate NOT_AUTHORIZED).
- Detail: docs/GCR_RWANDA_RWA_Q2_2026_BNR_WEB_DASH_ALTERNATE_ROUTE_BOUNDARY_CONTINUATION231_20261125.md. Next follow-up: SLB C132 unresolved official transaction-FX conversion-method boundary; do not use generic quarterly FX or infer conversion method. ₹0; UNKNOWN never PASS.


## Continuation 232 — SLB CBSI Q2 dataset locator and transaction-FX boundary (2026-11-25)
| Country | New official route / evidence | C232 finding | Status | Duplicate prevention / reopen condition |
|---|---|---|---|---|
| SLB Solomon Islands | CBSI BOP page https://www.cbsi.com.sb/data-statistics/economic-statistics/balance-payments; linked Q2 workbook https://www.cbsi.com.sb/sites/default/files/2026-09/Balance-of-Payment-Statistics-2006-2026-Q2.xlsx; C99/C132 | Official page says BPM6, quarterly/annual, SB$ millions, latest 2026-Q2; XLSX URL resolves but raw byte retrieval fails (HTTP 400 unsupported XLSX MIME). Quarterly-average SBD/USD 8.08 is published, but CBSI does not say it is BOP transaction conversion rate. | PARTIAL / NOT PASS; transaction FX method NOT_ESTABLISHED; workbook bytes NOT_CAPTURED | Do not retry same XLSX through same unsupported path; reopen only on distinct supported raw-byte route or explicit CBSI BOP compilation methodology naming transaction conversion method |
- SLB matrix evidence_ref now points to C232; asset/liability REVIEW, vintage PENDING, FULL_PASS NO and aggregate NOT_AUTHORIZED unchanged.
- Detail: docs/GCR_SOLOMON_ISLANDS_SLB_Q2_2026_CBSI_OFFICIAL_DATASET_AND_TRANSACTION_FX_METHOD_BOUNDARY_CONTINUATION232_20261125.md. Next: SRB same-vintage/revision bridge; preflight C101/C103/C104/C109/C112 and do not repeat accepted monthly arithmetic/sign/FX work. ₹0; UNKNOWN never PASS.


## Continuation 233 — SRB route fingerprint / duplicate-prevention update (2026-11-25)
| Country | Route fingerprint / prior evidence | C233 finding | Status | Duplicate decision / reopen condition |
|---|---|---|---|---|
| SRB Serbia | NBS July 2026 Statistical Bulletin PDF candidate `https://www.nbs.rs/export/sites/NBS_site/documents-eng/publikacije/sb/sb_07_26.pdf`; C107–C111; September-vintage C109 | Current official archive still exposes generic interactive Select/Input/Show controls; XLS link routes to general Statistics landing page. No new July PDF/workbook byte route or Table 2.3 header found. | PARTIAL / NOT PASS; July vintage NOT_VERIFIED; revision NOT_DONE; raw bytes/hash NOT_CAPTURED | Do not repeat known direct July PDF timeout or infer month from unheaded 3,932 row. Reopen only with supported browser DOM+download or a genuinely new official NBS byte route. |
- C233 report: ${reportPath}; report commit ${created.result.commit_sha}. Existing PASS arithmetic, sign/FX method, IMF semantics and September-vintage rows retained; no IMF re-query/cohort rebuild. ₹0; UNKNOWN never PASS.


## Continuation 234 — MNG official Open Data API route-contract fingerprint (2026-11-25)
| Country | New official source / route evidence | C234 finding | Status | Duplicate decision / reopen condition |
|---|---|---|---|---|
| MNG Mongolia | NSO Open Data documentation https://www.1212.mn/en/data-base/open-data; documented GET example under https://data.1212.mn/api/v1/; official BOP table DT_NSO_0100_001V10_quarter.px | GET route pattern, metadata response schema (title, variables/code/text/values/valueTexts), JSON/XML formats now officially documented. MNG table-specific metadata response not retrieved; 69 indicator codes and separate portfolio A/L remain NOT_CAPTURED/NOT_VERIFIED. | BLOCKED / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN | Do not repeat old C190/C179 endpoint attempts. Reopen only with supported GET client to fetch exact MNG table metadata; obey <=1 request/sec/IP; do not infer indicator codes. |
- Detail: docs/GCR_MONGOLIA_MNG_Q2_2026_OFFICIAL_OPEN_DATA_API_DOCUMENTATION_AND_TABLE_ROUTE_BOUNDARY_CONTINUATION234_20261125.md; report commit fc9d3bfb4503c75e30341f90277823977a417d52. No matrix gate promotion, IMF re-query, cohort rebuild or production change. ₹0; UNKNOWN never PASS.

## Continuation 235 — MNG documented .px GET endpoint fingerprint (2026-11-25)
| Country | Exact route / source | C235 finding | Status | Duplicate prevention / reopen condition |
|---|---|---|---|---|
| MNG Mongolia | Official NSO Open Data GET route pattern; candidate https://data.1212.mn/api/v1/en/NSO/NSO__Economy,%20environment__Balance%20of%20Payments/DT_NSO_0100_001V10_quarter.px; C179/C190/C221/C234 | One .px suffix route variant returned “URL not accessible” from current retrieval surface; no HTTP status/headers/body/bytes/hash; no indicator codes or Q2 national legs. | BLOCKED / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN | Do not repeat exact URL through same reader. Reopen only with genuinely different supported GET-capable client/browser or official downloadable Q2 export. |
- Detail: docs/GCR_MONGOLIA_MNG_Q2_2026_DOCUMENTED_GET_METADATA_ENDPOINT_SUFFIX_TEST_CONTINUATION235_20261125.md; report commit 08c32ffc9d205e7141118a98c71c9637bcee1ee0. No IMF re-query/cohort rebuild, no matrix gate promotion, no production changes; ₹0; UNKNOWN never PASS.



## Continuation 236 — AGO BNA dissemination-calendar / public-access route fingerprint (2026-11-25)
| Country | New official evidence | C236 finding | Status | Duplicate prevention / reopen condition |
|---|---|---|---|---|
| AGO Angola | INE PASEN 2026 PDF https://ine.gov.ao/arquivos/geral/sen2026.pdf; IMF e-GDDS metadata https://dsbb.imf.org/e-gdds/dqaf-base/country/AGO/category/INR00; C142 | BNA Q2 BOP/IIP production is quarterly MBP6; public availability quarter n+1; BNA calendar says bimonthly website release after 60 days. Current IMF metadata says quarterly external-sector data are publicly posted simultaneously; this refines the earlier mailing-list-only reading. Q2 public release is confirmed but exposes only account-level totals, not portfolio A/L. No detailed attachment/API/schema or raw bytes/hash captured. | SOURCE_FOUND / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED | Do not repeat BNA SPA or guess API. Reopen only if supported official BNA public download/browser surface exposes detailed Q2 portfolio asset/liability rows with raw bytes, metadata and revision information. |
- C236 report: docs/GCR_ANGOLA_AGO_Q2_2026_BNA_DISSEMINATION_CALENDAR_AND_PUBLIC_ACCESS_BOUNDARY_RECONCILIATION_CONTINUATION236_20261125.md; commit 7aec846aef1f3a1079ad503215fba3579f72eeae.


## Continuation 237 — ALB official Q2 PDF dual-leg capture route fingerprint (2026-11-25)
| Country | New exact official route | C237 finding | Status | Duplicate prevention / reopen condition |
|---|---|---|---|---|
| ALB Albania | Bank of Albania Monthly Statistical Report 08/2026 PDF https://www.bankofalbania.org/rc/doc/RSM_gusht_2026_anglisht_35170.pdf; Table 2-1, Q2 2026 | Official quarterly BOP EURm table reports portfolio assets +156.25, liabilities +124.70, net +31.55; parent arithmetic exact. PDF text reader captured; raw bytes/response receipt/SHA-256 unavailable. Existing IMF raw legs reused; no FX conversion admitted. | DATA_CAPTURED / PARTIAL / NOT PASS; asset REVIEW; liability REVIEW; vintage UNKNOWN; aggregate NOT_AUTHORIZED | Do not repeat C140/C141/C192 legacy Main-data route or identical PDF text retrieval. Reopen only for independently supported raw-byte capture, dated revision record, or explicit official transaction-FX bridge. |
- Detail: docs/GCR_ALBANIA_ALB_Q2_2026_BOA_MONTHLY_STATISTICAL_REPORT_OFFICIAL_DUAL_LEG_CAPTURE_CONTINUATION237_20261125.md; commit 214a86283beb2ecc1cca5dfabf7d39201ac748cd.


## Continuation 238 — ALB BoA flow FX convention / revision route fingerprint (2026-11-25)
| Country | New official evidence | Finding | Status / duplicate decision |
|---|---|---|---|
| ALB Albania | BoA June-2014 BPM6 commentary PDF; BoA monthly-average FX metadata; IMF BPM6 §§3.105–3.106 | Flow conversion convention = published average FX; stock = end-period. Monthly BoA rates to ALL are simple daily-rate averages. Exact Q2 portfolio transaction aggregation and same-vintage revision cutoff not established. | Keep numeric gates REVIEW, vintage UNKNOWN, aggregate NOT_AUTHORIZED. Do not repeat commentary PDF, C237 PDF, legacy Main-data routes or IMF query. Reopen only on distinct Q2 dated revision record, detailed FX compilation note or transaction-level official FX inputs. |
- Detail: docs/GCR_ALBANIA_ALB_Q2_2026_BOA_OFFICIAL_FLOW_FX_RULE_AND_REVISION_BOUNDARY_CONTINUATION238_20261125.md; commit 01d226cb0c6d751643e988ff6f5377600e87adc7.


## Continuation 239 — BGD Bangladesh official Q2 publication route fingerprint (2026-11-25)
| Country | New official route | Finding | Status / duplicate prevention |
|---|---|---|---|
| BGD Bangladesh | Bangladesh Bank Quarterly Vol XXIII No.4, Apr-Jun 2026; Annexure 1 Table V.1; https://www.bb.org.bd/pub/quaterly/bbquarterly/bangladesh%20bank%20quarterly%2C%20%20vol%20xxiii%2C%20no%204.pdf | Calendar Q2-2026 maps to FY26 Q4; USDm; portfolio investment appears net-only. No separate portfolio A/L rows. Other-investment/reserve rows are different instruments. FY26 provisional; no exact IMF vintage ID. | SOURCE_FOUND / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED. Do not back-solve net or substitute other instruments. Reopen only on distinct official Q2 dual-leg export with revision metadata. |
- Detail: docs/GCR_BANGLADESH_BGD_Q2_2026_BB_Q4FY26_NET_ONLY_SOURCE_BOUNDARY_CONTINUATION239_20261125.md; report commit 68b6eb13da5ca33ba26f4f8d0ec5734f041642f3.


## Continuation 240 — TJK Tajikistan NBT workbook route fingerprint (2026-11-25)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| TJK Tajikistan | National Bank of Tajikistan; https://www.nbt.tj/en/payments_balance/; 2026 Standard XLSX st_pr_2026_2.xlsx and Analytical XLSX an_pr_2026_2.xlsx | C240 official page and exact 2026 locators; document reader returned unsupported XLSX MIME / HTTP 400; direct standard XLSX byte download failed; no raw bytes/schema/Q2 legs | SOURCE_FOUND / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED | Closed for same reader click and same direct download path; do not substitute IIP stock/operations, annual forecast or banking balance-sheet data | Distinct supported XLSX byte-transfer/browser route or new official NBT export with Q2 portfolio A/L and revision metadata |
- Report: docs/GCR_TAJIKISTAN_TJK_Q2_2026_NBT_OFFICIAL_STANDARD_BOP_XLSX_LOCATOR_AND_BYTE_ACCESS_BOUNDARY_CONTINUATION240_20261125.md; commit 35f0059e6d7a884db9f606d288c4d5919d0d1e85.


## Continuation 241 — MNE Montenegro CBCG PDF table-annotation route fingerprint (2026-11-25)
| Country | Authority / exact route fingerprint | New finding | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| MNE Montenegro | CBCG Bulletin archive https://www.cbcg.me/en/publications/regular-publications/cbcg-bulletin → Bulletin 9/2026 PDF https://www.cbcg.me/slike_i_fajlovi/fajlovi/fajlovi_publikacije/biltencbcg/2026/bilten_9-2026.pdf → BoP printed p.55 / PDF p.54, “Tables 5.1–5.4 - download tables” | Document reader exposes label and BPM6 quarterly EUR methodology but not the PDF annotation target/direct export URL. Same PDF byte download failed; no table bytes, Q2 portfolio legs, headers or hash. Preliminary/revisable warning retained. | PARTIAL / NOT PASS; Q2 A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED | Close identical PDF text-reader and byte-download routes; keep C180 ZIP and NSDP XML/Browse routes closed | Supported PDF annotation/link extraction or distinct official CBCG export page/API yielding Tables 5.1–5.4 payload and revision metadata |

- Detail: docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_BULLETIN_9_2026_TABLE_ANNOTATION_ACCESS_BOUNDARY_CONTINUATION241_20261125.md; report commit c7eb31705caef3183f90a848a08551210026402a. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 242 — PRY Paraguay BCP Statistical Annex route fingerprint (2026-11-25)
| Country | Authority / exact route fingerprint | New finding | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| PRY Paraguay | BCP Statistical Annex page https://www.bcp.gov.py/en/web/institucional/anexo-estadistico- → current XLSX https://www.bcp.gov.py/documents/20117/213069/Anexo_Estad%C3%ADstico_del_Informe_Econ%C3%B3mico_23_11_2026.xlsx/1fc7fda2-74cf-e07c-be5b-535f02a89ba3?t=1795456089070 | Distinct periodically updated official annex is described as including BOP statistics. XLSX reader rejects MIME (400); direct byte download failed. No bytes/sheets/Q2 scope/A-L/vintage/hash. BOP page says quarterly/annual dissemination with 3-month lag; next quarterly calendar date 30-Dec-2026. | PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED | Do not repeat C60 Q2-specific workbook or identical annex reader/download attempts | Distinct supported XLSX-capable byte route or official API/export exposing Q2 portfolio transaction legs and revision metadata |

- Detail: docs/GCR_PARAGUAY_PRY_Q2_2026_BCP_STATISTICAL_ANNEX_ALTERNATE_EXPORT_ACCESS_BOUNDARY_CONTINUATION242_20261125.md; report commit ec6e16fb0507a278cf1cc23e6c98548596cc81a5. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 243 — WSM Samoa official CBS index release-status recheck (2026-11-25)
| Country | Authority / route fingerprint | New finding | Status | Duplicate decision / reopen only if |
|---|---|---|---|---|
| WSM Samoa | CBS official Quarterly Bulletin index https://cbs.gov.ws/quarterly-bulletin; controlling C125/C126 | Directly opened index still lists June 2026 as latest and footer says last updated 18-Aug-2026. Search-index snippet naming September 2026 conflicts with direct page and is unconfirmed. June issue is Q1/2026, ending 2026-I; Q2-II legs not captured. | SOURCE_FOUND / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED | Do not repeat June 2026 PDF extraction. Reopen only when the direct official CBS index lists a later issue or a distinct official Q2-2026 BOP table file is published; inspect internal reporting period before extracting. |
- Detail: docs/GCR_SAMOA_WSM_Q2_2026_CBS_OFFICIAL_INDEX_RELEASE_STATUS_RECHECK_CONTINUATION243_20261125.md; commit 3fe2ccb003850611f6a9e7b4def92e04d13c79e9. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 244 — MEX Banxico Q3 scheduled release / Q2 vintage gate (2026-11-25)
| Country | Authority / route fingerprint | New finding | Status | Duplicate prevention / reopen only if |
|---|---|---|---|---|
| MEX Mexico | Banxico BOP publication page https://www.banxico.org.mx/publicaciones-y-prensa/balanza-de-pagos/balanza-pagos-comercio-invers.html; November dissemination calendar https://www.banxico.org.mx/viewers2/JSP/calendarioDifusion_es.jsp; controlling C137/C208 | Q2 assets/liabilities numeric comparisons already PASS at ±USD0.5m; vintage remains open. Official indexed calendar scheduled Q3 BOP for 25-Nov-2026 09:00 Mexico City; at 19:10 IST (07:40 Mexico City) the time had not arrived. No Q3 release or revised Q2 legs captured. | DATA_CAPTURED; asset PASS; liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED | Do not repeat Q2 PDF/SIE or IMF extraction. Reopen after scheduled time only if official Q3 release is posted; inspect Q2 revisions and explicit vintage bridge. No release date alone as vintage proof. |
- Detail: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_Q3_RELEASE_SCHEDULE_AND_VINTAGE_GATE_PRECHECK_CONTINUATION244_20261125.md; commit 86196e69abcd73f494e19e3ec2519e112f50e0d7.


## Continuation 245 — UZB Uzbekistan CBU Q2 latest-vintage / release-calendar boundary (2026-11-25)
| Country | Authority / route fingerprint | New finding | Status | Duplicate prevention / reopen only if |
|---|---|---|---|---|
| UZB Uzbekistan | CBU standard BOP dataset https://cbu.uz/en/statistics/bop/4616923/; e-GDDS BOP locator https://cbu.uz/en/statistics/e-gdds/data/127982/?mobile=Y; official release calendar https://cbu.uz/en/statistics/calendar/; H1 review https://cbu.uz/en/press_center/releases/4616748/ | Q2 dataset indexed update 29-Sep-2026; Q2 latest. Release calendar Q2 BOP 30-Sep, Q3 BOP 31-Dec. H1-2026 review has net portfolio inflows ~USD2bn, not separate Q2 A/L. H1 statistical bulletin XLSX search-index lead on 24-Nov could not be opened from stale dynamic page; no bytes/headers/hash. “million USD, end of period” time basis unresolved; same-vintage not established. | DATA_CAPTURED; asset PASS; liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED | Do not repeat C123 numeric comparison, IMF panel retrieval or same failed XLSX route. Reopen only with byte-preserving H1 bulletin/Q2 workbook capture plus workbook headers and revision metadata. |
- Detail: docs/GCR_UZBEKISTAN_UZB_Q2_2026_CBU_LATEST_VINTAGE_AND_RELEASE_CALENDAR_BOUNDARY_CONTINUATION245_20261125.md; report commit 5a4efbb7d5608682b482419d48e18070826ca6e9. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 245 — URY Uruguay BCU Q2 preliminary status / Q3 vintage release gate (2026-11-25)
| Country | Official route / new finding | Status | Duplicate prevention / reopen only if |
|---|---|---|---|
| URY Uruguay | BCU Q2-2026 BOP/IIP report https://www.bcu.gub.uy/Estadisticas-e-Indicadores/Balanza%20de%20Pagos/informe_m6.pdf; official calendar https://www.bcu.gub.uy/Estadisticas-e-Indicadores/Paginas/Default.aspx | Q2 report still marks figures preliminary; Table 9 is sector-level portfolio transaction flow. Calendar schedules Q3-2026 Cuentas Internacionales for 30-Dec-2026. No observation-specific Q2 revision ID/timestamp or BCU↔IMF vintage bridge found. Existing numeric dual-leg PASS reused; no new calculation. | DATA_CAPTURED; asset PASS; liability PASS; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED | Do not repeat prior Table 9 extraction or dual-leg arithmetic. Reopen after 30-Dec Q3 release only to inspect Q2 revised legs and explicit vintage bridge. |
- Detail: docs/GCR_URUGUAY_URY_Q2_2026_BCU_PRELIMINARY_STATUS_AND_Q3_RELEASE_VINTAGE_GATE_CONTINUATION245_20261125.md. Sources turn142592view0 / turn795836view0 / turn874156search0 / turn874156search4. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 246 — MEX Banxico Q3 post-release Q2 portfolio vintage recheck (2026-11-25)
| Country | New official route / fingerprint | Finding | Status | Duplicate prevention / reopen condition |
|---|---|---|---|---|
| MEX Mexico | Banxico BOP publication index; Q3-2026 PDF dated 25-Nov-2026: https://www.banxico.org.mx/publicaciones-y-prensa/balanza-de-pagos/%7BFE2A999A-C9E0-98B0-F65D-01340BA453AC%7D.pdf | Q2 portfolio assets USD 9,480m; liabilities USD 10,561m; net -1,082m. Release footnote identifies principal revisions in profits/dividends, direct investment and services, not portfolio-specific revision identity. No observation-specific revision timestamp/version bridge; raw PDF bytes/hash not captured. | DATA_CAPTURED; existing asset/liability PASS reused; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED | Do not repeat the same Q3 PDF extraction. Reopen only to compare exact Q2 portfolio rows against 25-Aug first release and obtain explicit revision/vintage metadata. No IMF re-query/cohort rebuild. |
- Detail: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_Q3_RELEASE_POSTPUBLICATION_VINTAGE_RECHECK_CONTINUATION246_20261125.md. ₹0; production unchanged; UNKNOWN never PASS.


## Continuation 247 — CHN China SAFE Q2 source / sign-vintage audit (2026-11-25)
| Country | Official source and new evidence | Status | Reopen only if |
|---|---|---|---|
| CHN China | SAFE Q2 2026 release 29-Sep, index 000014453-2026-0068, https://www.safe.gov.cn/en/2026/0929/2458.html; archived IMF CHN exact-sample A/L CSVs | SAFE portfolio assets -USD48.8bn and liabilities +USD43.3bn (rounded); archived IMF A +USD48.794459bn, L +USD43.286601bn. Asset sign mapping unresolved; rounded USD100m table cannot test ±USD0.5m. Q3 13-Nov standalone lacks portfolio row; cumulative table not back-solved. Detailed XLSX bytes/schema/hash/vintage bridge NOT_CAPTURED. | DATA_CAPTURED; asset REVIEW; liability PASS retained only from prior matrix; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED | Distinct supported official SAFE XLSX route or unrounded official machine-readable A/L + sign definitions + revision/vintage metadata. Do not repeat failed route or IMF query. |
- Report: docs/GCR_CHN_C247_STATUS_20261125.md. ₹0; fixed cohort; UNKNOWN never PASS.


## Continuation 248 — COL Colombia official portfolio-series scope / alternate-route boundary (2026-11-26)
| Country | Official route / new evidence | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| COL Colombia | BanRep SUAMECA official catalogue; quarterly national BOP portfolio net acquisition of financial assets and net incurrence of liabilities, current USDm, Q2-2026 coverage. Separate monthly “Flujo de inversión extranjera de cartera en el mercado local colombiano” also appears in catalogue. | Quarterly BOP A/L series identity/coverage PASS at metadata scope only; exact series IDs, Q2 observations, export bytes/hash, sign crosswalk and vintage NOT_CAPTURED/NOT_ESTABLISHED. Monthly local-market series is NOT_EQUIVALENT and NOT_ADMITTED. COL BLOCKED / NOT PASS; aggregate NOT_AUTHORIZED. | Do not repeat C162 SUAMECA 502, dashboard timeout, C152 desktop-procedure review or SDMX route (BOP excluded by guide). Reopen only with a genuinely distinct official export/API or supported desktop basket/export yielding both quarterly Q2 legs and metadata. |
- Detail: docs/GCR_COLOMBIA_COL_Q2_2026_OFFICIAL_PORTFOLIO_SERIES_SCOPE_AND_ALTERNATE_ROUTE_AUDIT_CONTINUATION248_20261126.md; report commit a1206349a0ae0285e97b5e406fdbfc05651296b2. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 249 — POL Poland NBP v2.1 publication / latest vintage route fingerprint (2026-11-26)
| Country | New official evidence | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| POL Poland | NBP public reporting list shows explanatory-notes v2.1 dated 13-Jul-2026; retrievable v2.0 notes specify transaction-date/prior-day rate and four-decimal conversion precision; latest 13-Nov monthly BOP release is preliminary September data | Existing Q2 legs remain 24,144 mn PLN assets / 70,910 mn PLN liabilities PASS; no matched USD Q2 dual-leg values, transaction-level FX weights or observation-specific vintage bridge; POL PARTIAL / NOT PASS | Do not infer v2.1 contents from listing metadata, repeat NBP PDF/XLSX downloads, use quarter-end/average FX or re-query IMF. Reopen only if v2.1 bytes/new conversion metadata, matched official Q2 USD dual legs, or transaction-level dated currency/amount source with vintage becomes available |
- Report: docs/GCR_POLAND_POL_Q2_2026_NBP_VERSION21_PUBLICATION_AND_LATEST_VINTAGE_BOUNDARY_RECHECK_CONTINUATION249_20261126.md; commit 37573606aa47bb1fa65a14ddbf66032088e98e42. Next candidate MNE; exact CBCG table export route only.

## Continuation 250 — MNE Montenegro official CBCG BPM6 data-page route fingerprint (2026-11-26)
| Country | New official source route | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| MNE Montenegro | CBCG BOP statistics page updated 19-Nov-2026; BPM6 (2010–2026) official download link resolves to https://www.cbcg.me/slike_i_fajlovi/fajlovi/fajlovi_publikacije/statistika/bop_sep_2026.zip; page states quarterly EUR BPM6 and net-acquisition/net-incurrence financial-account presentation | Locator PASS only; ZIP transfer unsupported in web reader and direct download failed; no bytes/hash/Q2 separate A/L legs/signs/vintage; MNE BLOCKED / PARTIAL / NOT PASS | Do not repeat C241 Bulletin PDF reader/byte attempt, old CBCG ZIP or MONSTAT NSDP XML/Browse. Reopen only if supported official ZIP retrieval or distinct CBCG endpoint supplies bytes and Q2 portfolio legs |
- Detail: docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_OFFICIAL_BPM6_DOWNLOAD_ROUTE_FINGERPRINT_CONTINUATION250_20261126.md; commit 0026acf7352ff6711b31b292fe2ab41963aad04c. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.

## Continuation 251 — ALB Albania official USD archive Q2-2026 eligibility route fingerprint (2026-11-26)
| Country | New official evidence | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| ALB Albania | BoA archive navigation exposes quarterly USD BOP and Financial Account series; legacy USD BOP child selector ends Q4-2013 and carries 11-Sep-2017 revision note; new-format USD Financial Account page shows A/L portfolio taxonomy but no Q2-2026 values and same 2017 revision note | Route discovery PASS; archive Q2-2026 ineligible; Q2 EUR→USD conversion and vintage unresolved; ALB PARTIAL / NOT PASS | Do not repeat legacy USD child URLs absent new official 2026 observations, a dated revision record or supported current export with Q2 USD portfolio dual legs |
- Detail: docs/GCR_ALBANIA_ALB_Q2_2026_BOA_LEGACY_USD_ARCHIVE_Q2_ELIGIBILITY_AND_VINTAGE_BOUNDARY_CONTINUATION251_20261126.md; commit 9835344450ed796d63bbaedbf633fb3bcc531296.

## Continuation 252 — HUN Hungary MNB monthly BOP calendar / vintage trigger (2026-11-26)
| Country | New official evidence | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| HUN Hungary | MNB calendar lists 13-Nov-2026 monthly BOP for September 2026; MNB homepage BOP/IIP latest remains Q2-2026 updated 25-Sep; no monthly portfolio A/L values or Q2 revision/vintage ID exposed | Existing C138 Q2 legs remain DATA_CAPTURED; cross-currency comparison NOT_DONE; vintage NOT_ESTABLISHED; PARTIAL / NOT PASS | Do not repeat C138 PDF/IMF or C139 monthly-data route. Reopen only on distinct monthly portfolio A/L dataset, Q2 revision artifact or Q3 BOP/IIP report with portfolio legs and revision metadata |
- Detail: docs/GCR_HUNGARY_HUN_Q2_2026_MNB_POST_C138_RELEASE_CALENDAR_AND_MONTHLY_BOP_VINTAGE_TRIGGER_RECHECK_CONTINUATION252_20261126.md; commit 8af5f5c0e9197078651f219b6aa14c058f60b89b.

## Continuation 253 — CHL Chile BCCh Q3-2026 Q2 revision / portfolio-vintage trigger (2026-11-26)
| Country | New official evidence | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| CHL Chile | BCCh Q3 report dated 18-Nov says Q1/Q2 BOP revised; Q2 portfolio net is USD +154m vs +299m in prior Q2 release (-USD145m). Revision table's Q2 asset/liability totals are whole financial-account aggregates, not portfolio-only legs. | Existing BDE A/L observations retained as earlier-vintage source-page evidence; current-vintage portfolio A/L NOT_CAPTURED; vintage PENDING; CHL PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED | Do not repeat C160 BDE extraction or C161 credential-gated API request. Reopen only with executed authorized public BDE Excel export or distinct official export exposing both revised Q2 portfolio legs, update/vintage metadata and raw bytes/hash; never infer legs from net/aggregate totals |
- Detail: docs/GCR_CHILE_CHL_Q2_2026_BCCH_Q3_RELEASE_PORTFOLIO_NET_REVISION_AND_VINTAGE_BOUNDARY_CONTINUATION253_20261126.md; report commit 02c7ff97ea91d09423ec1a30c9e589aa016a3ec2.


## Continuation 254 — MEX Mexico later IMF archive inventory / revision-vintage gate (2026-11-26)
| Country | New audit evidence | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| MEX Mexico | Inspected 19-Nov IMF panel report, exact-sample JSON receipt and both raw CSVs; bounded GitHub/Library search located no later MEX exact-key IMF snapshot. Exact MEX receipt remains 19-Nov-2026 06:45:19 UTC. | C246 Banxico Q3 shows Q2 assets +543m revision; liabilities unchanged. Existing archived IMF rows match the earlier release, not latest asset value. Asset REVIEW; liability PASS; vintage PENDING; MEX PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. | Do not re-query IMF or repeat Banxico Q3/first-release comparison. Reopen only on later archived IMF raw receipt with timestamp/hash or Banxico observation-specific Q2 revision/version bridge. |
- Detail: docs/GCR_MEXICO_MEX_Q2_2026_IMF_LATER_ARCHIVE_INVENTORY_AND_VINTAGE_BRIDGE_BOUNDARY_CONTINUATION254_20261126.md; commit ab937972f13098af06f4a25e35e47f0f7d3f35a0.


## Continuation 255 — ZAF South Africa SARB EXCX135D Q2 historical coverage boundary (2026-11-26)
| Country | New official evidence | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| ZAF South Africa | SARB OpenAPI confirms EXCX135D Rand per US Dollar, daily bank-weighted rate around 10:30am. No-date endpoint response exposes 24 visible rows, only 3 Q2 dates (1, 2, 7-Apr); date-bounded Q2 endpoint inaccessible through current retrieval channel; no May/June, raw Q2 bytes/hash or SARB BOP conversion rule captured. | Existing liability PASS retained; asset REVIEW; Q2 daily FX coverage NOT_CAPTURED; BOP FX convention NOT_ESTABLISHED; vintage PENDING; ZAF PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED | Do not repeat no-date 24-row response, date-format guesses, IMF fetch, SARB PDF extraction or OECD quarterly-average arithmetic. Reopen only with complete official Q2 daily export plus raw provenance and SARB-specific BOP conversion method |
- Detail: docs/GCR_SOUTH_AFRICA_ZAF_Q2_2026_SARB_EXCX135D_DAILY_SERIES_Q2_COVERAGE_AND_HISTORICAL_ENDPOINT_ACCESS_BOUNDARY_CONTINUATION255_20261126.md; report commit 81d155fe62f823d317c6d678f2f3bead446efd8e.


## Continuation 256 — CPV Cabo Verde BCV updated BOP statistical-table locator fingerprint (2026-11-26)
| Country | Authority / route fingerprint | New finding | Status | Duplicate prevention / reopen only if |
|---|---|---|---|---|
| CPV Cabo Verde | BCV official BOP statistical page https://www.bcv.cv/pt/Estatisticas/Quadros%20Estatisticos/Sector%20Externo/quadrosestatisticos/Paginas/BalancadePagamentos.aspx; page indexed 17-Nov-2026; “Balança de Pagamentos” XLS covering Q1-2012–Q2-2026 | New page-level locator found; actual attachment href/filename/MIME/bytes and workbook schema not exposed; page retrieval cache miss/timeout. No Q2 portfolio A/L cells or raw hash. C213 BPM6 methodology reused. | SOURCE_FOUND / PARTIAL / NOT PASS; A/L NOT_CAPTURED; vintage UNKNOWN; aggregate NOT_AUTHORIZED | Do not repeat old C153 XLS/XLSX route unless actual href proves a distinct attachment and supported byte-transfer path. Reopen only with exact XLS href, raw bytes/hash and workbook A/L/vintage evidence. |
- Detail: docs/GCR_CABO_VERDE_CPV_Q2_2026_BCV_UPDATED_BOP_STATISTICAL_TABLE_LOCATOR_AND_XLS_ACCESS_BOUNDARY_CONTINUATION256_20261126.md; report commit 47c8575c83f201653b7da3be67288547fa1d3e27. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 257 — UKR Ukraine NBU IIP transaction-to-BOP methodology route fingerprint (2026-11-26)
| Country | Authority / route fingerprint | New evidence | Status | Duplicate prevention / reopen only if |
|---|---|---|---|---|
| UKR Ukraine | NBU official BPM6 methodology https://p4.bank.gov.ua/admin_uploads/article/BoP_methodological_notes_en.pdf; IIP integrated statement; transaction column and financial-component row structure | Methodology states IIP data sources are same as BOP financial-account sources; component rows correspond to BOP financial-account structure; transaction column represents financial-account transactions, with valuation/FX/other changes separate. C134 Q2 legs +159/+34 USDm and numeric checks reused. | Asset PASS; liability PASS; semantic bridge PASS; vintage PENDING / NOT_ESTABLISHED; FULL_PASS NO; aggregate NOT_AUTHORIZED | Do not repeat C134 numeric extraction or stale BOP PDF. Reopen only on Q2-specific official revision/version metadata or a later release explicitly bridging Q2 observations to IMF vintage. |
- Detail: docs/GCR_UKRAINE_UKR_Q2_2026_NBU_IIP_TRANSACTION_TO_BOP_FINANCIAL_ACCOUNT_METHOD_BRIDGE_CONTINUATION257_20261126.md; commit 36b77c6e189a53d1616a236a8aef49e5c2a467b3. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 258 — UKR Ukraine official Q2 revision-vintage recheck (2026-11-26)
| Country | New official evidence / route check | Status | Duplicate prevention / reopen only if |
|---|---|---|---|
| UKR Ukraine | Current NBU Q2 IIP PDF remains last updated 23-Sep-2026; visible revision note concerns 2022–2025 FDI/trade-credit/currency-deposit assets, not Q2 portfolio A/L. NBU revision notice and external-sector page returned 403 in this retrieval channel; bounded official-domain search found no new Q2-specific revision/version ID. | Asset PASS; liability PASS; semantic bridge PASS; vintage PENDING / NOT_ESTABLISHED; FULL_PASS NO; aggregate NOT_AUTHORIZED. | Do not repeat C134 IIP extraction, C257 methodology bridge, stale BOP PDF or IMF query. Reopen only with new official Q2-specific revision/version metadata or later official release explicitly identifying Q2 portfolio A/L revision and observation vintage. |
- Detail: docs/GCR_UKRAINE_UKR_Q2_2026_NBU_OFFICIAL_REVISION_VINTAGE_RECHECK_CONTINUATION258_20261126.md; report commit 77eeab7e188bbda9e110c7f8ae18b7c308805b6a. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 259 — MNE Montenegro CBCG Bulletin 10/2026 annotation route fingerprint (2026-11-26)
| Country | New official route / evidence | Status | Duplicate prevention / reopen only if |
|---|---|---|---|
| MNE Montenegro | Distinct CBCG Bulletin 10/2026 PDF opened; printed p.55 shows Tables 5.1–5.4 download anchor, but annotation target not exposed. PDF says data are preliminary; methodology confirms BPM6 quarterly EUR and transaction-day/monthly-average/period-end FX conventions. Current BOP statistics page resolves to the exact C250 `bop_sep_2026.zip` URL. | Source/methodology metadata PASS only; attachment URL/bytes, Q2 portfolio A/L, raw hash and observation vintage NOT_CAPTURED; BLOCKED / PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. | Do not repeat C241 Bulletin 9 PDF/byte attempt or C250 exact ZIP route. Reopen only with supported annotation-target extraction or genuinely distinct official raw table export/API with Q2 A/L and vintage metadata. |
- Detail: docs/GCR_MONTENEGRO_MNE_Q2_2026_CBCG_BULLETIN_10_2026_TABLE_ANNOTATION_AND_PRELIMINARY_VINTAGE_BOUNDARY_CONTINUATION259_20261126.md; report commit 63dc9b93dccc553e8e0f77cfe0ee72fafef1f88c. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.

- C259 matrix evidence-link reconciliation: MNE row evidence_ref now points to C259; exact 30-column width preserved; no gate changed. Matrix commit 627add7c79f92effc7f5a21b4d9e64cdab53564d; blob 7ba199d908e441b0e3bc39cd8a35822d23576e4d.


## Continuation 260 — CPV Cabo Verde exact XLS attachment route fingerprint (2026-11-26)
| Country | Official route / exact identity | Status | Duplicate prevention / reopen only if |
|---|---|---|---|
| CPV Cabo Verde | Current BCV BOP statistical page link resolves to the exact C153 XLS URL: `https://www.bcv.cv/pt/Estatisticas/Quadros%20Estatisticos/Sector%20Externo/quadrosestatisticos/Documents/2026/Setembro/Balan%C3%A7a%20de%20Pagamentos%20%28Estat%C3%ADsticas%20do%201%C2%BA%20trimestre%20de%202012%20a%202%C2%BA%20trimestre%20de%202026%29.xls`. Reader 400 unsupported application/vnd.ms-excel. | Exact attachment identity PASS; raw bytes/sheets/Q2 A/L/hash/vintage NOT_CAPTURED; CPV SOURCE_FOUND / PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. | CLOSED as duplicate of C153. Do not repeat same browser click or direct-byte route. Reopen only on genuinely distinct official BCV API/export/file revision or supported byte-transfer route not used in C153. |
- Detail: docs/GCR_CABO_VERDE_CPV_Q2_2026_BCV_EXACT_XLS_ATTACHMENT_DUPLICATE_ROUTE_CLOSURE_CONTINUATION260_20261126.md; report commit 44c6004361efc7a7fd28e2f28ff7c6eab5cc9603. Matrix evidence_ref linked to C260; all gate states unchanged. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS.


## Continuation 261 — GEO Georgia NBG Q3-2026 release-calendar / revision-trigger recheck (2026-11-26)
| Country | New official evidence | Status | Duplicate prevention / reopen only if |
|---|---|---|---|
| GEO Georgia | NBG Advance Release Calendar currently lists Balance of Payments `30 Q3/2026` in the November-2026 column; date is 30-Nov-2026, still future on 26-Nov. NBG Data Revision Policy confirms preliminary data are regularly revised upon next-period release and extraordinary revisions can be notified publicly. | Calendar/revision-policy evidence PASS; Q2 portfolio A/L NOT_CAPTURED; BPM5/BPM6 conflict unresolved; vintage UNKNOWN; GEO SOURCE_FOUND / PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. | Do not repeat C154 Q2 release text, C223 Statistics Data shell, or stale NSDP Q3/21. Reopen after 30-Nov only if the Q3 release is actually available and exposes Q2 separate portfolio A/L revision values and methodology/vintage evidence. |
- Detail: `docs/GCR_GEORGIA_GEO_Q2_2026_NBG_Q3_RELEASE_CALENDAR_AND_REVISION_TRIGGER_RECHECK_CONTINUATION261_20261126.md`; report commit `5f37661b9378a46518356dff8a14d3da2f28b9ac`. Matrix evidence_ref linked to C261; all gate columns unchanged. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS.


## Continuation 262 — WSM Samoa September 2026 bulletin dual-leg route (2026-11-26)
| Country | New official source / period | Result | Duplicate prevention / remaining gates |
|---|---|---|---|
| WSM Samoa | CBS Quarterly Bulletin index directly lists September 2026 (updated 19-Nov); official PDF `https://cbs.gov.ws/media/Quarterly-Bulletin---September-2026.pdf`; Table B-1, printed p.35/PDF p.38, 2026-II/Q2, Tala million, BPM6. | Portfolio assets +9.5; liabilities +0.2; net +9.3; internal arithmetic consistent. National dual legs CAPTURED; WSM DATA_CAPTURED / PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. | Do not repeat C125/C126 June-issue extraction or C243 stale-index check. PDF raw bytes/hash unavailable; USD FX bridge and same-vintage link unresolved. Reopen only for supported byte route/hash and official conversion/vintage metadata. |
- Detail: `docs/GCR_SAMOA_WSM_Q2_2026_CBS_SEPTEMBER_2026_BULLETIN_TABLE_B1_DUAL_LEG_CAPTURE_CONTINUATION262_20261126.md`; report commit `9844972ddad36175a2c392bf87d1f165e97759e4`; matrix commit `cc12d52820b6ca2a4f6cf117b78375c564ccde58`. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 263 — SRB Serbia September 2026 Bulletin Table 2.3 route and capture (2026-11-26)
| Country | New official route / evidence | Status | Duplicate prevention / reopen only if |
|---|---|---|---|
| SRB Serbia | Distinct NBS September 2026 Statistical Bulletin PDF, Table 2.3, BPM6, preliminary EURm; Q2 monthly legs Apr/May/Jun assets +149/−25/+124; liabilities −19/+3,932/+199; net +168/−3,957/−75. Q2 sums +248/+4,112/−3,864 EURm. | National dual legs CAPTURED; quarterly arithmetic PASS; EUR/USD transaction comparison REVIEW; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED. | Do not repeat C233 July PDF/XLS route. Reopen only for official NBS transaction-period EUR/USD conversion methodology, observation-specific Q2 revision/version bridge, or later official corrected Table 2.3. |
- Detail: `docs/GCR_SERBIA_SRB_Q2_2026_NBS_SEPTEMBER_2026_BULLETIN_TABLE_2_3_MONTHLY_DUAL_LEG_CAPTURE_CONTINUATION263_20261126.md`; report commit 49f163b8b8a8477240060fc2b16f255314eda935; matrix commit 3dcc6132e83dbd8986796212bea09c3350f6fb81. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 264 — CHN China SAFE Q3 post-publication recheck (2026-11-26)
| Country | New official evidence | Status | Duplicate prevention / reopen only if |
|---|---|---|---|
| CHN China | Inspected SAFE official Q3 preliminary BOP release (13-Nov-2026): Q3 and first-three-quarters aggregates, but no distinct revised Q2 portfolio A/L pair in inspected release. Reused SAFE Q2 29-Sep rounded table and archived IMF exact-key rows. | Asset sign REVIEW / NOT ESTABLISHED; liability numeric PASS retained; vintage PENDING; detailed XLSX/raw hash NOT_CAPTURED; DATA_CAPTURED / PARTIAL / NOT PASS; FULL_PASS NO; aggregate NOT_AUTHORIZED. | Do not repeat Q2/Q3 page checks, failed XLSX route or IMF query. Reopen only on distinct supported SAFE Q2 detailed export with unrounded A/L, explicit sign definitions, observation-specific vintage/revision metadata and raw bytes/hash. |
- Detail: docs/GCR_CHINA_CHN_Q2_2026_SAFE_POSTPUBLICATION_Q3_REVISION_AND_SIGN_VINTAGE_RECHECK_CONTINUATION264_20261126.md; report commit 264e9044d0e9328056feda3fd98c8f1e91b8c754. ₹0; no cohort rebuild; UNKNOWN never PASS.


## Continuation 265 — SRB Serbia NBS transaction-date FX / sign methodology (2026-11-26)
| Country | New official evidence | Status | Duplicate prevention / reopen only if |
|---|---|---|---|
| SRB Serbia | NBS BPM6 Explanatory Notes: EURm/USDm dissemination; official NBS middle exchange rate on transaction date; assets/liabilities increase positive, decrease negative; net=assets−liabilities. Current official monthly and detailed XLS URLs found but reader returned HTTP 400 unsupported Excel MIME. NBS 18-Nov Jan–Sep report has portfolio net cumulative EUR4.4bn only. | Methodology/sign semantics PASS (scope only); C263 EUR legs retained; USD Q2 A/L NOT_CAPTURED; numeric comparison REVIEW; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED. | Do not use quarter-average FX or cumulative net back-solving. Reopen only on supported official USD Q2 workbook/transaction-level source and Q2-specific revision/vintage metadata. |
- Detail: `docs/GCR_SERBIA_SRB_Q2_2026_NBS_TRANSACTION_DATE_FX_AND_SIGN_METHODOLOGY_VINTAGE_BOUNDARY_CONTINUATION265_20261126.md`; report commit `9bc2128c3a56cecf749d8a18b02f4e22197a3ed5`. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS.


## Continuation 266 — TZA Tanzania Bank of Tanzania Q2-2026 portfolio net-only boundary (2026-11-26)
| Country | Official evidence | Status | Duplicate prevention / reopen only if |
|---|---|---|---|
| TZA Tanzania | Bank of Tanzania September-2026 Statistical Bulletin, Table 6.1, Quarterly BOP, USDm: Q2-2026 Portfolio investment net -14.0. No separate portfolio assets/liabilities. Adjacent A/L subrows are under Other Investment. | Net-only observation captured; separate portfolio A/L NOT_CAPTURED; TZA SOURCE_FOUND / PARTIAL / NOT PASS; vintage UNKNOWN; aggregate NOT_AUTHORIZED. | Do not use net as a leg or reclassify Other Investment A/L. Reopen only on distinct official Q2 portfolio A/L table/export with sign/unit/vintage metadata. |
- Detail: docs/GCR_TANZANIA_TZA_Q2_2026_BOT_SEPTEMBER_2026_STATISTICAL_BULLETIN_PORTFOLIO_NET_ONLY_BOUNDARY_CONTINUATION266_20261126.md; commit e7ee982ada8a6b2624028e2aef466ed51f310765. No IMF re-query/cohort rebuild; ₹0; UNKNOWN never PASS.


## Continuation 267 — GCR progress denominator reconciliation (2026-11-26)
| Measure | Current defensible interpretation | Value |
|---|---|---|
| Historical Overlay V1 milestone checkpoint | 5 of 8 milestones at the historical checkpoint; not full-project weighted completion | 62.5% historical |
| Q2-2026 63-country national-source capture | DATA_CAPTURED rows / fixed 63-country cohort | 29/63 = 46.03% |
| Overall GCR completion | Eight milestones and dependent hard gates not fully re-audited under one explicit scoring scheme | NOT_COMPUTABLE / NOT_CERTIFIED |
- Latest Mother File addenda 55–57 show Macro-Geo P0 6/8 and strict hard gate BLOCKED. Do not conflate denominators. C267 report docs/GCR_PROGRESS_BASELINE_RECONCILIATION_8_MILESTONE_VS_63_COUNTRY_CAPTURE_CONTINUATION267_20261126.md; commit bfcaef37166002e34614d0bc8caaea4119136368.


## GCR Continuation 268 — FBIL USD/INR public archive/export access boundary (26-Nov-2026)
- Re-read current Ledger, Priority Queue, Historical Registry, fixed 63-country matrix, C267 progress-baseline report and Library Mother File addenda 55–57. Selected unfinished Milestone 6 (Global Macro Data Ingestion); no repeat of prior RBI form/NSDL terms route attempts, IMF query or cohort rebuild.
- Fresh official FBIL homepage inspection confirms publicly rendered INR/1 USD reference-rate rows, but no documented complete historical daily export/API, schema, full date coverage, raw bytes or SHA-256 was exposed. Homepage displays a Terms of Use and Subscription Disclaimer notice; actual reuse/archival permission was not established.
- FBIL official 11-Jun-2018 methodology: actual spot USD/INR transactions during 11:30–12:30 Mumbai window; random 15-minute sample, >=10 transactions and USD25m threshold, +/-3SD filter, volume-weighted average; fallback polled quotes; published around 13:30 on Mumbai business days. This is benchmark data, not OHLC/DXY/carry.
- NSE/SEBI data-sharing list identifies FII/FPI & DII exchange trading activity as first-basket research data; separate NSE research page states research access is restricted to accredited academic institutions/recognized research organizations/think tanks and non-commercial research. No project eligibility assumed; do not substitute provisional exchange activity for final depository FPI.
- USD/INR remains BLOCKED/UNKNOWN; no raw daily archive or terms clearance; no collector code, workflow, or source-coverage change. Detail: docs/GCR_FBIL_USDINR_PUBLIC_REFERENCE_RATE_ARCHIVE_EXPORT_ACCESS_BOUNDARY_CONTINUATION268_20261126.md; report commit 6ebf881cd6bf72b503406c92e31612d8b566a989. ₹0; UNKNOWN never PASS; production unchanged.


## Continuation 269 — Milestone 6 next-action precondition / duplicate prevention (26-Nov-2026)
| Work item | Current evidence | Status | Reopen only if |
|---|---|---|---|
| FBIL USD/INR | C268 public rows only; complete historical export/API, schema, raw bytes/hash and reuse permission absent. | BLOCKED / UNKNOWN | Distinct documented official export/API plus terms clearance and raw observations. |
| H.10/FRED INR | Historical source, unit/base, equivalence and byte-route audits already exist; NY noon buying rate is not FBIL benchmark. | Existing audit retained; no repeat or silent substitution. | Explicit separate source-definition decision and fresh permitted evidence. |
| NSDL/CDSL FPI/DII | Daily routes identified; permitted export/schema and >=60-date/90-day coverage remain unverified. | BLOCKED / UNKNOWN | Documented lawful export/permission, source semantics, raw bytes/hash and coverage. |
| UKR Q2 vintage | C258 recheck found no observation-specific Q2 revision/version identity. | Asset/liability/semantic PASS; vintage PENDING; full NO. | New official NBU Q2 revision/version artifact with observation-level vintage linkage. |
| GEO Q2 revision | C261 NBG Q3 BOP release scheduled 30-Nov-2026. | WAIT; trigger not yet due. | After 30-Nov only if release is published and includes Q2 separate A/L revision plus vintage/methodology. |
- No new data or acceptance promotion. Macro-Geo P0 6/8; USD/INR disconnected; FPI/DII insufficient; strict hard gate BLOCKED. Detail: docs/GCR_CONTINUATION269_MILESTONE6_NEXT_ACTION_PRECONDITION_AND_NO_DUPLICATE_ROUTE_DECISION_20261126.md; commit adeee1a2a8ab820cbe94ffcf9c768b4fdd2d91f8. ₹0; no IMF re-query/cohort rebuild; UNKNOWN never PASS.


## GCR Continuation 270 — Mexico Q2-2026 Banxico Q3-release revision / vintage recheck (26-Nov-2026)
- New official Banxico Q3-2026 BOP release published 25-Nov-2026 (Cuadro 3) reports Q2 portfolio assets +USD9,480m and liabilities +USD10,561m; portfolio balance -USD1,082m. Prior 25-Aug Q2 release reported assets +USD8,937m and liabilities +USD10,561m. Q2 asset changed +USD543m; liability unchanged. Published balance differs from A-B by USD1m, consistent with whole-million rounding note.
- Reused IMF receipt 44474458684 / artifact 14505009889 (19-Nov): A_NFA_T +8,937.255098 USDm; L_NIL_T +10,561.285114 USDm. New Banxico Q3-release Q2 asset residual -542.744902 USDm (REVIEW / NOT MATCHED); liability residual +0.285114 USDm (PASS at ±0.5). IMF receipt predates new Banxico release; same-vintage not established. Revision cause/observation-level revision ID not established.
- MEX remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. Detail: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_Q3_RELEASE_REVISION_VINTAGE_RECHECK_CONTINUATION270_20261126.md; report commit d65bcb9cd08485ab4271f6a9dfef65ef8bc24609. Next: official observation-level revision/version bridge only; no repeat August extraction, IMF GET, cohort rebuild or IIP substitution. ₹0; UNKNOWN never PASS; production unchanged.


## Continuation 271 — MEX Banxico SIE CA737 corroboration / versions-route fingerprint (2026-11-27)
| Country | Authority / exact route fingerprint | New finding | Status | Duplicate decision / reopen condition |
|---|---|---|---|---|
| MEX Mexico | Banxico SIE CA737 analytical IIP table; official SIE API Swagger per-series versions route GET /v1/series/{idSeries}/versiones | CA737 Q2-2026 USDm portfolio transaction assets +9,480 and liabilities +10,561 corroborate C270 Q3 BOP values. API documents series-version metadata and version-data endpoints. Exact asset/liability parent series IDs and version payload not captured. | PARTIAL / NOT PASS; asset REVIEW / NOT MATCHED to archived IMF; liability numeric PASS; vintage PENDING; aggregate NOT_AUTHORIZED | Distinct official route candidate. Continue only after exact series IDs are obtained from official SIE metadata; then capture version metadata, exact URL, response bytes, timestamp, schema and SHA-256. No guessed IDs or repeated PDF/IMF work. |
- Detail: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_SIE_CA737_IIP_TRANSACTION_CROSSCHECK_AND_SERIES_VERSION_API_ROUTE_CONTINUATION271_20261127.md; report commit 920e98a09fa43f4c0dda093b4845977a1c0ef01d.


## Continuation 272 — MEX Mexico Banxico SIE version-history access gate (2026-11-27)
| Country | New evidence | Status | Duplicate prevention / reopen only if |
|---|---|---|---|
| MEX Mexico | CA737 and CE174 currently corroborate Q2-2026 portfolio assets +9,480 and liabilities +10,561 USDm. Official SIE metadata API requires token; exact target series IDs and observation-level /versiones history were not captured. Q3 release revision note does not name portfolio investment among principal revised items, but is not a Q2 vintage bridge. | Current numeric pair corroboration PASS; asset IMF reconciliation REVIEW; liability PASS (carried); same-vintage PENDING; MEX PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED. | Do not repeat CA737/CE174 numeric checks or IMF query. Reopen only with authorized exact SIE IDs and official version-history responses linking Q2 observation to dated vintage; do not guess IDs or call +543m a proven revision. |
- Detail: docs/GCR_MEXICO_MEX_Q2_2026_BANXICO_SIE_SERIES_ID_AND_REVISION_VINTAGE_ACCESS_GATE_CONTINUATION272_20261127.md; report commit f0b33ea547bf90771c6c39753a17ce7081aec8ab. ₹0; no cohort/workflow/production change; UNKNOWN never PASS.


## Continuation 273 — GEO publication trigger / MEX matrix evidence update (2026-11-27)
| Work item | New evidence / action | Status | Duplicate prevention / reopen condition |
|---|---|---|---|
| MEX matrix | Updated only evidence_ref and descriptive note to C272; retained DATA_CAPTURED, asset REVIEW, liability PASS, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED. | Metadata reconciliation PASS; no gate promotion. | Do not repeat C270/C271/C272 numeric/source checks. Reopen only with authorized exact SIE IDs and observation-level /versiones evidence. |
| NGA CBN | Current Q2-2026 revised PDF surface repeats the exact source URL and values already used in NGA report; assets USD0.70bn, liabilities USD7.09bn; prior PDF SHA retained. No new vintage bridge. | Both numeric legs PASS (existing); vintage PENDING. | Do not repeat 6/6 comparison. Reopen only on a genuinely new CBN bulletin/version with Q2 observation-specific revision details. |
| GEO Georgia | C261 NBG Q3-2026 BOP release trigger is scheduled 30-Nov-2026; not yet due on 27-Nov. | WAIT / NOT_CAPTURED. | After actual publication only; require Q2 separate portfolio A/L revision, BPM5/BPM6 bridge and observation-specific vintage evidence. |
- Detail: docs/GCR_CONTINUATION273_MEX_MATRIX_EVIDENCE_REF_RECONCILIATION_AND_GEO_RELEASE_TRIGGER_HANDOVER_20261127.md; report commit 5797fcd1d2dc58f3f8305ad4588725ed9274051d. ₹0; no IMF query/cohort rebuild/workflow/production change; UNKNOWN never PASS.

- C273 matrix serialization QA: CPV descriptive note was quoted to preserve the 30-column CSV schema; MEX evidence_ref points to C272. 63 rows / 63 unique country codes / 30 columns per row verified; no country status changed. Matrix commit 6bbb2eb094a72343dea6307fcaf4db9e069bb4b0.


## Continuation 274 — Macro-Geo archive contract regression gate (2026-11-27)
| Work item | Existing/new evidence | Status | Reopen / duplicate rule |
|---|---|---|---|
| PW-LSN-20261122-002 | Original KeyError verified in Run #45038111510; fix commit afa063959b39846c6722370afa655cb77335d4df; AST test commit 491cf1ff7b94ce40129f00c9e8baea499d6087c8; dedicated five-minute workflow commit 12cce4a15fdf9defa099fc17fa1675e2972505ee. | Regression execution NOT_VERIFIED / PENDING. | Do not repeat patch. Require successful workflow test + read-back JSON artifact before PASS. |
| Macro-Geo recovery | Run #45038111510 Step 9 failure left P0 CSVs and downstream reports missing. | BLOCKED. | After regression PASS, separately authorize bounded recovery using retained Run #398 handoff; no NSE raw re-download. |
| GEO Q2 vintage | C261 release calendar lists NBG Q3-2026 BOP for 30-Nov. | WAIT. | Reopen after actual release only; require Q2 separate portfolio A/L revision and vintage/methodology evidence. |
- Detail: docs/GCR_CONTINUATION274_MACRO_GEO_ARCHIVE_REPORT_CONTRACT_REGRESSION_ISOLATED_VERIFICATION_20261127.md; commit 7579afc4cde9ca4482aa997d5912501949701d42. ₹0; no IMF re-query/cohort rebuild/production change; UNKNOWN never PASS.


## Continuation 275 — PW-LSN-20261122-002 dispatch/access recheck (2026-11-27)
| Work item | Evidence | Status | Next action / duplicate prevention |
|---|---|---|---|
| Dedicated regression workflow | Existing branch `audit/prospective-selector-tracking`; workflow blob `dd64726cd9da2690fea1e47b7a31b21886b0f823`; `workflow_dispatch`, 5-minute timeout, pytest-only, JSON artifact upload | CONFIG VERIFIED; EXECUTION NOT_VERIFIED | Manually dispatch through GitHub Actions; no connected dispatch/list-runs action. Do not repeat patch or infer PASS from empty status. |
| JSON evidence | Expected `archive_report_contract_validation.json` | NOT_VERIFIED | Read back only after actual run; capture run/job/artifact IDs and ZIP SHA-256. |
| Macro-Geo recovery | Retained Run #398 handoff artifact #14757294944 | BLOCKED / NOT_AUTHORIZED | Consider only after regression PASS and separate bounded authorization; no NSE raw re-acquisition. |
- Detail: `docs/GCR_CONTINUATION275_ISOLATED_REGRESSION_DISPATCH_ACCESS_BOUNDARY_20261127.md`. ₹0; UNKNOWN never PASS; no production change.


## Continuation 277 — duplicate-prevention update (27-Nov-2026)
| Work item | Latest evidence | Status / duplicate rule |
|---|---|---|
| PW-LSN-20261122-002 | Existing isolated workflow config re-read; blob dd64726cd9da2690fea1e47b7a31b21886b0f823; no verified run/artifact | PENDING. Do not repeat patch or workflow. Require real Run URL/ID, pytest PASS and JSON artifact read-back. |
| Data Export Phase 4–6 | Phase-4 non-image 51 match/2 missing; Phase-5 image 106 match/216 missing; Phase-6 216-row checklist built | Filename+size presence only; no cryptographic identity. Do not repeat listing/checklist; recover only with manifest and exact payload evidence. |
- Detail: `docs/GCR_CONTINUATION277_PART7_REGRESSION_GATE_AND_EXPORT_SCOPE_RECHECK_20261127.md`.


## Continuation 278 — regression route closed / recovery handoff (27-Nov-2026)
| Work item | Evidence | Status / duplicate rule |
|---|---|---|
| PW-LSN-20261122-002 isolated regression | Run `45946811444`; job `140333274465`; pytest 1 passed; artifact `15174937795`; ZIP SHA-256 `0175914054f725206d0862771277f04c300da085f509a50a1900ba34d0e8b732`; JSON `status=PASS` | CLOSED / PASS. Do not rerun absent code change. |
| Macro-Geo recovery | Retained Run #398 handoff artifact `14757294944` | NEXT / NOT_YET_EXECUTED; requires separate bounded authorization; no NSE raw re-acquisition. |
| Macro-Geo P0 / GCR hard gate | Current Ledger and C278 report | BLOCKED / NOT_AUTHORIZED; candidate release false. |
- Detail: `docs/GCR_CONTINUATION278_PART8_ARCHIVE_CONTRACT_REGRESSION_EXECUTION_AND_ARTIFACT_VERIFICATION_20261127.md`.


## Continuation 279 — official source reuse / capture gate (27-Nov-2026)
| Work item | Evidence | Status / duplicate rule |
|---|---|---|
| USD/INR RBI archive | Official USD/date-range/Excel UI confirmed; request/response/schema/raw hash absent | BLOCKED / UNKNOWN; next technical task is exact official export capture. |
| NSDL FPI/DII archive | Separate archive routes confirmed; terms prohibit reproduction/redistribution/transmission; no compatible permission established | NOT_ADMISSIBLE for automated archival under current evidence; do not download/ingest absent applicable permission. |
| C278 isolated regression | Run `45946811444`, pytest 1 passed, JSON PASS | CLOSED / PASS; do not rerun absent code change. |
| Strict GCR hard gate | Last artifact-backed P0 6/8 | BLOCKED / NOT_AUTHORIZED; no candidate release. |
- Detail: `docs/GCR_CONTINUATION279_PART9_OFFICIAL_SOURCE_INGESTION_FEASIBILITY_GATE_20261127.md`.


## Continuation 280 — official USD/INR source verification (27-Nov-2026)
| Work item | Evidence | Status / duplicate rule |
|---|---|---|
| FBIL USD/INR historical series | IMF India SDDS metadata confirms daily dissemination since 10-Jul-2018 and historical availability on FBIL site; FBIL current page exposes recent daily rows; RBI archive has USD/date/Excel UI. | Source family/availability statement CONFIRMED; exact request, raw workbook, schema, hash and row QA NOT_CAPTURED. Keep BLOCKED / UNKNOWN. |
| Third-party compiled USD/INR datasets | Not used or promoted. | Prohibited under official-source-only rule; do not import. |
| C278 regression | Run 45946811444 / job 140333274465 / artifact 15174937795 / JSON PASS. | CLOSED; do not rerun absent code change. |
| FPI/DII | C279 NSDL terms/reuse boundary. | BLOCKED / NOT_ADMISSIBLE for automated archival absent compatible permission; do not substitute NSE provisional or CDSL FPI for DII. |
| GCR hard gate | Last artifact-backed P0 6/8. | BLOCKED; candidate release false. |
- Detail: `docs/GCR_CONTINUATION280_PART10_OFFICIAL_USDINR_HISTORICAL_SOURCE_VERIFICATION_20261127.md`; commit `203b45f333ddc9da1a9147de5d0d14983d0b74b1`.


## Continuation 283 — USD/INR duplicate prevention and historical coverage gate (27-Nov-2026)
| Work item | Evidence | Status / duplicate rule |
|---|---|---|
| BankWise raw payload | 57,289-byte HTML-table payload; SHA-256 `379318c3e4b048eeba63824bc09d26b2e6f5d9418e17bd589059d4c0b63e93e2`; two Library entries are exact duplicates | Raw integrity PASS; keep both existing objects unchanged; do not upload another copy. |
| Row-level data QA | 1,119 parsed rows; 1,119 unique dates; 0 duplicate dates; 0 blank/malformed rows; positive numeric rates | PASS for the captured partial extract only. |
| Historical coverage | 2018=1, 2019–2021=0, 2022=176, 2023=242, 2024=240, 2025=243, 2026=217; 1,358-day gap and 969 weekday dates between 24-Jul-2018 and 12-Apr-2022 | Full continuity FAIL; do not promote to complete 2018–2026 series. |
| Calendar session completeness | 35 gaps >3 calendar days; 1,008 intervening weekdays. RBI excludes Saturdays, Sundays and Mumbai bank holidays from expected publication schedule. | UNKNOWN until official Mumbai holiday/publication calendar is joined; do not call all weekdays missing sessions. |
| Next action | Official FBIL complete historical daily reference-rate payload not yet captured | Acquire via genuinely executable official route; preserve partial extract; then calendar join. No mirror, proxy, imputation or same failed RBI UI retry. |
| GCR hard gate | Macro-Geo P0 last artifact-backed 6/8; FPI/DII separate blocker | BLOCKED / NOT_AUTHORIZED; candidate release false. |
- Detail: `docs/GCR_CONTINUATION283_PART3_RBI_USDINR_CALENDAR_GAP_AUDIT_20261127.md`.


## Continuation 284 — RBI reference-rate publication scope / duplicate-prevention gate (27-Nov-2026)
| Work item | Evidence | Status / duplicate rule |
|---|---|---|
| RBI Table 218/222/223 | Official pages state values are based on RBI Reference Rate and FBIL dissemination commenced 10-Jul-2018. Visible date windows: 24-Dec-2019–31-Jul-2020; 02-Jan-2023–28-Jul-2023; 01-Jan-2024–31-Jul-2024; 01-Jan-2025–31-Jul-2025; 01-Jan-2026–30-Jun-2026. | Source identity PASS; displayed-period only. Not a full 2018–2026 daily archive. No payload downloaded/hashed. |
| BankWise / C283 gap | 1,119 unique observations; 1,358-day hole from 24-Jul-2018 to 12-Apr-2022; 2019–2021 rows absent. | Partial raw extract only; continuity FAIL; full ingestion BLOCKED/UNKNOWN. Do not infer that RBI table pages bridge the full gap. |
| RBI DBIE interbank series | RBI DBIE brochure confirms series existence; exact current official table key, schema and downloadable raw payload not identified. | SOURCE EXISTS / TABLE KEY UNKNOWN / PAYLOAD NOT_CAPTURED. Never substitute prototype mirror. |
| Next action | Exact official machine-readable FBIL history or RBI DBIE export route. | Continue bounded official-route research only; no paid license, UAT form, personal data, external contact, proxy, mirror, or raw re-acquisition. |
| GCR gate | Macro-Geo P0 last artifact-backed 6/8; FPI/DII separate blocker. | Strict gate BLOCKED; candidate release false. |
- Detail: `docs/GCR_CONTINUATION284_PART4_RBI_REFERENCE_RATE_PUBLICATION_SCOPE_AUDIT_20261127.md`.


## C285 — RBI DBIE daily interbank USD/INR source identity and export audit (27-Nov-2026)
- Evidence: RBI DBIE Brochure 2022 explicitly lists daily interbank forex rates (USD vis-a-vis INR); RBI April-2026 Comprehensive Guide identifies DBIE as official platform and describes reusable extended time-series availability.
- Boundary: official portal JS response did not expose catalogue/payload. Exact official table ID/key, schema, downloadable raw payload and SHA-256 NOT_VERIFIED / NOT_CAPTURED. Prototype r691 on dbie.rbihub.in remains discovery-only and is not accepted.
- Decisions: series existence PASS; official platform/general export capability PASS; exact table identity UNKNOWN; raw payload NOT_CAPTURED; ingestion BLOCKED. Do not conflate with RBI/FBIL reference fixing or monthly USD purchase/sale table.
- Next: ordinary-session official DBIE catalogue/export inspection by user/authorized operator; attach original export for QA. No hidden endpoint, mirror, access bypass, paid service or external contact.
- Report: docs/GCR_CONTINUATION285_PART5_RBI_DBIE_INTERBANK_USDINR_IDENTITY_EXPORT_AUDIT_20261127.md


## C286 — official DBIE report export fallback (28-Nov-2026)
- User screenshots confirm official RBI DBIE report title and six visible fields (date, interbank open/high/low/close, RBI reference rate), stated coverage since Aug-2000. This is not proof of complete downloaded history.
- Official RBI DBIE export guide and MoSPI dataset compendium document report export and DBIE navigation. Workaround is Excel > Reports > Forex Rates (Current Report) > Export; TXT Reports fallback. Data radio being disabled does not block report export.
- FBIL Fetch repeated failure reported by user; server outage not established. Dataful and RSI catalogue copies are non-official discovery-only; inconsistent row counts/metadata mean not accepted or merged.
- Export file not yet received; coverage, row QA, hash and ingestion remain blocked. Next action: attach original official DBIE Excel/TXT report export.
- Report: docs/GCR_CONTINUATION286_PART5B_OFFICIAL_DBIE_REPORT_EXPORT_FALLBACK_20261128.md


## C287 — alternative USD/INR source survey (28-Nov-2026)
- Existing Library RBI DBIE XLSX (5,302 bytes) parsed as an empty/incomplete report template: no observation rows; do not count as captured dataset or re-upload.
- Exact official daily interbank OHLC alternate not found. RBI Reference Rate Archive and FBIL provide reference-rate only; keep separate from interbank OHLC.
- Dataful, Measure of India, RSI/DeepInsights, Zenodo and GitHub are secondary compilations/indexes. Dataful metadata mismatch 6,308 vs 6,331 rows; Measure vintage 09-Oct-2026 ends 30-Jun-2026 with per-series counts; RSI 31,191 rows lacks dates; Zenodo/GitHub archive is reference-rate only. Discovery/cross-check only, no raw values imported.
- Next: stable authorized session export from official DBIE and separately collect RBI Reference Rate Archive Excel where accessible. Interbank remains BLOCKED until raw official bytes, schema/coverage QA and SHA-256.
- Report: docs/GCR_CONTINUATION287_ALTERNATIVE_USDINR_SOURCE_SURVEY_20261128.md


## C288 — Library FX Clear Spot CSV intake audit (28-Nov-2026)
- Five new Library CSVs inspected; 660,562 rows, 331 unique dates, 2025-01-01–2026-11-27. Fields: Trade Date, Quantity, Trade Price, Trade Timestamp.
- Combined exact duplicate tuples 213,519; overlap date 2025-10-01 has 1,048 common exact tuples between files (3)/(4). Intra-file duplicate ratios 2.93%, 19.02%, 17.10%, 42.58%, 94.01% respectively.
- 1,123 zero/negative price rows in files (2)/(3); 0 nulls; timestamp shape HH:MM:SS. 2026 late-year date coverage sparse, October absent.
- No source URL/publisher, currency pair, instrument identifier, units or price definition. Cannot assume USD/INR or compute OHLC. Preserve raw files unchanged; no ingestion.
- RBI-named XLSX (5,302 bytes) is still empty/incomplete template with no observations.
- Next: obtain original source URL/portal screenshot and data dictionary; then establish publisher, instrument, units, record semantics, duplicate handling and expected-date completeness. GCR interbank blocker remains BLOCKED.
- Report: docs/GCR_CONTINUATION288_LIBRARY_FX_CLEAR_SPOT_CSV_INTAKE_AUDIT_20261128.md


## C288 provenance correction — CCIL FX-Clear USD/INR SPOT
- User screenshot and official CCIL FX-Clear page confirm source/product/pair/segment: CCIL > FX-Clear > USD/INR > SPOT > Individual Trade Details. Page states FX Clear hosted at Clearcorp, spot rates in Rupees, and max date range 182 days / 6 months.
- Previous UNKNOWN publisher/pair conclusion superseded by SOURCE_CONFIRMED provenance. Data acceptance still BLOCKED for OHLC due unresolved duplicates, non-positive prices, sparse later 2026 coverage, and field semantics/usage terms.
- Separate from RBI DBIE daily interbank OHLC and FBIL reference rates. No ingestion/deduplication until source definitions reconciled.


## C289 — RBI DBIE interbank forex TXT export QA
- Library TXT file is substantive RBI-labeled USD forex report, 348,819 bytes, SHA-256 `ac8cbec57bc8c87b2c4cacd5a02f68620e44672f488bd711fd0f81565ca6bf1c`.
- 6,330 unique date rows from 08-Aug-2000 to 31-Jul-2026; six fields Date/Open/High/Low/Close/RBI Reference; no duplicate dates/records or malformed rows; reverse chronological.
- 206 rows contain dashes/missing rates. Critical issue: reported High < Low in 6,017/6,124 complete OHLC rows; likely column inversion but unconfirmed. 140 rows have Open/Close outside reported range. 21-Mar-2016 Open is 3,355.7300. Do not silently repair.
- Latest row 31-Jul-2026 (120 calendar days old on 28-Nov-2026); Aug–Nov 2026 absent. Thus historical capture materially advanced but not current or clean for ingestion.
- Raw integrity PASS; history PARTIAL; High/Low semantics/outlier/missingness/current tail remain BLOCKED. Keep separate from CCIL spot transaction dataset and FBIL reference fixing.
- Report: docs/GCR_CONTINUATION289_RBI_DBIE_DAILY_INTERBANK_FOREX_TXT_EXPORT_QA_20261128.md


## C293 — Kazakhstan NBK release-catalogue correction / next vintage trigger (28-Nov-2026)
- Existing KAZ C144/C145 dual-leg numeric work is CLOSED/PASS; do not repeat the Q2 extraction, IMF request or rounding arithmetic.
- Correct catalogue classification: 30-Sep-2026 = “Balance of Payments … first half of 2026”; 30-Oct-2026 = distinct “Preliminary Estimate … for the 9 months of 2026” (26.38 KB). The 9M file bytes/content/hash were not captured; no Q2 portfolio-leg claims may be made from the catalogue title.
- Official NBK BOP metadata states preliminary initial quarterly data, final at T+90, prior-quarter updates on final releases, and October/April revisions covering two prior years. KAZ Q2 is revision-eligible, but no observation-specific Q2 A/L revision key or IMF synchronized-vintage receipt is captured.
- Current KAZ: DATA_CAPTURED / ASSET_PASS / LIABILITY_PASS / VINTAGE_PENDING / FULL_PASS=NO. No matrix gate changed.
- Next permitted trigger: NBK BOP catalogue next publication 31-Dec-2026; inspect only the new Q3/final release for Q2 A/L revision and vintage evidence. Detail: docs/GCR_CONTINUATION293_KAZAKHSTAN_NBK_RELEASE_CATALOGUE_AND_VINTAGE_BOUNDARY_CORRECTION_20261128.md.


## C294 — Georgia GEO Q3-2026 pre-publication trigger gate (28-Nov-2026)
- Re-read current Ledger, Priority Queue, matrix, C293 and Library Mother File; no repeat of accepted Q2/calendar work beyond verifying the official current release calendar.
- NBG Advance Release Calendar lists November Balance of Payments as “30 Q3/2026”; scheduled trigger confirmed for 30-Nov-2026. On 28-Nov, no Q3 payload is claimed.
- GEO remains SOURCE_FOUND / no national Q2 A/L capture / BPM5-BPM6 conflict unresolved / vintage UNKNOWN / FULL_PASS=NO; no matrix promotion. After release, inspect only separate Q2 portfolio A/L revisions, methodology bridge and observation-specific vintage metadata; retain pending if absent.
- Detail: docs/GCR_CONTINUATION294_GEORGIA_NBG_Q3_2026_RELEASE_TRIGGER_PREPUBLICATION_GATE_20261128.md; report commit 986bb67e86622e0bb99e91975aae5dcfdc301716. No IMF re-query, cohort rebuild or production change.


## C295 — Samoa WSM official PDF source and Q2 BOP Table B-1 verification (28-Nov-2026)
- Re-read current Ledger, Priority Queue, immutable matrix, C294 and Library Mother File. Reused C262 numeric extraction; no IMF re-query, cohort rebuild or repeated arithmetic.
- Official CBS index: https://cbs.gov.ws/quarterly-bulletin; direct official PDF: https://cbs.gov.ws/media/Quarterly-Bulletin---September-2026.pdf. Interior cover/body confirms September 2026 Vol XLV No.3. Table B-1 p.34 confirms 2026-II, Tala million: portfolio assets +9.5, liabilities +0.2, net +9.3; arithmetic identity and BPM6 note pass.
- First graphic PDF page is stale June 2026 cover, conflicting with interior cover; retain document-control warning. Raw PDF bytes/hash not captured through browser surface. FX conversion and observation-specific vintage remain pending; WSM REVIEW/REVIEW/UNKNOWN, FULL_PASS=NO; no matrix change.
- Detail: docs/GCR_CONTINUATION295_SAMOA_CBS_Q2_2026_BOP_PRIMARY_PDF_SOURCE_AND_TABLE_AUDIT_20261128.md; report commit faf4d2b4822554afd030526e734fac98f9765b1d. Do not repeat PDF text extraction; next raw-byte capture and official FX/vintage bridge only.


## C296 — Samoa WSM Q2-2026 official FX-rate bridge feasibility audit (28-Nov-2026)
- Reused C295 Tala-million dual-leg values and existing IMF cohort; no IMF re-query, cohort rebuild or repeated arithmetic.
- Official CBS monthly-average USD/TALA: Apr 2.7244, May 2.7069, Jun 2.7394 Tala/USD. Calendar-day weighted proxy 2.7233835165 gives illustrative USDm assets 3.4883 / liabilities 0.07344 / net 3.4149 only; this proxy is NOT an official BOP transaction conversion rule and is not accepted for IMF comparison.
- Official Q2 BOP FX convention NOT_ESTABLISHED; observation-specific CBS/IMF vintage UNKNOWN; C295 PDF raw bytes/hash NOT_CAPTURED. WSM remains REVIEW/REVIEW/UNKNOWN, FULL_PASS=NO; no matrix promotion.
- Detail: docs/GCR_CONTINUATION296_SAMOA_Q2_2026_OFFICIAL_FX_RATE_BRIDGE_FEASIBILITY_AUDIT_20261128.md; commit 08471c59bfbd95fb197058bd185b4eaad9ed8fc3. Next: documented BOP conversion rule, PDF raw-byte/hash capture, and vintage evidence. No duplicate PDF extraction or IMF request.


## C297 — Samoa WSM Q2-2026 BOP SDMX and CBS FX workbook route audit (28-Nov-2026)
- Reused C295/C296 accepted evidence; no repeated PDF extraction, IMF re-query, cohort rebuild or arithmetic.
- SBS NSDP BOP SDMX locator confirmed: https://www.sbs.gov.ws/images/sbs-documents/SDMX/CBS/BOP_samoa.xml; XML MIME unsupported by retrieval and raw bytes not captured.
- CBS first-party B1 BOP XLSX and B11 Foreign Currency per Tala XLSX locators confirmed: https://cbs.gov.ws/media/B1-Balance-of-Payments-9.xlsx and https://cbs.gov.ws/media/B11--Foreign-Currency-per-Tala-5.xlsx; Excel MIME unsupported and raw bytes not captured. IMF DSBB BOP metadata locator confirmed; metadata body not rendered.
- No official Q2 transaction FX convention or synchronized vintage established. WSM remains REVIEW/REVIEW/UNKNOWN, FULL_PASS=NO; no matrix promotion.
- Detail: docs/GCR_CONTINUATION297_SAMOA_Q2_2026_BOP_SDMX_AND_CBS_FX_WORKBOOK_ROUTE_AUDIT_20261128.md; commit f3f239a3cd5eeff6422f71207ce8308b7868797d. Next: capture official raw XML/XLSX bytes, inspect conversion/revision metadata; no IMF re-query or repeated extraction.


## C298 — South Africa ZAF Q2-2026 SARB BOP transaction and FX methodology boundary (28-Nov-2026)
- Re-read current Ledger, Priority Queue, Registry, fixed cohort, C297/C255 and Library Mother File. WSM exact official XML/XLSX capture attempts failed (unsupported MIME / direct download failure); no raw bytes/hash. WSM remains pending; moved to next cohort country ZAF per C297 fallback.
- SARB B03 Guide May-2021 confirms accrual/economic-ownership timing, gross assets/liabilities, thousand-ZAR reporting currency, quarterly transactions vs quarter-end stocks, asset/liability flow signs and separate revaluations. It does not disclose the published Q2 portfolio-flow FX rate source/fixing/frequency.
- IMF BPM6 Compilation Guide general guidance is not proof of SARB implementation. EXCX135D remains candidate only; no Q2 average/reconciliation recalculation. ZAF asset REVIEW, liability PASS carried, vintage PENDING, FULL_PASS NO.
- Detail: docs/GCR_CONTINUATION298_SOUTH_AFRICA_ZAF_Q2_2026_SARB_BOP_TRANSACTION_FX_METHODOLOGY_BOUNDARY_20261128.md; commit 49ae67793a08ba083f98a13470db8484961db70c. Next: only use EXCX135D if an explicit SARB BOP conversion link and full supported Q2 series are captured; otherwise advance to next unfinished cohort country.

## C299 — MYS Q2-2026 BNM ↔ IMF publication-vintage / revision-cutoff audit (28-Nov-2026)
- Reused existing BNM national dual-leg/FX reconciliation, IMF exact MYS raw rows and archived panel receipt; no IMF query, FX recapture, arithmetic repeat or cohort rebuild.
- New DOSM Q3-2026 Technical Notes p.90 revision policy captured (preliminary at seven weeks; previous-year revisions in Q1; final one year after revised release). DOSM Q3 release corroborates Q2 portfolio net outflow RM35.2bn only; not a separate A/L pair. OpenDOSM recent-eight-quarter revision caveat is net-only context.
- BNM Q3 Annex Table 3 continues to mark Q2 A/L preliminary. IMF panel transport receipt 19-Nov 06:43–06:45 UTC follows BNM publication 18-Nov, but no observation-specific IMF source-vintage/revision ID exists. Same-vintage remains NOT_ESTABLISHED.
- Preserve MYS asset PASS and liability PASS at existing published rounding, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED. Detail: docs/GCR_MALAYSIA_MYS_Q2_2026_BNM_IMF_PUBLICATION_VINTAGE_REVISION_CUTOFF_AUDIT_CONTINUATION299_20261128.md; commit 6167dbafb46c270c720d663c88eeab66c8ae0658. Reopen only on new official observation-level revision/vintage evidence.

## Continuation 300 — Thailand THA Q2-2026 annual revision / vintage boundary (28-Nov-2026)
- New official NESDC Q3 report says BOT annual BOP revision occurred Sep-2026 after July preliminary release; H1-2026 current-account deficit revised USD16.3bn to USD4.3bn. NESDC BPM7 note is limited to international trade data; no portfolio A/L revision is identified.
- Existing BOT Q2 portfolio A/L values and 2/2 numeric comparisons reused, not recalculated. BOT table remains Q2/2026 p, last updated 30-Sep-2026 14:33.
- IMF panel receipt 19-Nov is later than BOT page update but is only retrieval chronology. No observation-specific IMF source vintage/revision ID or matched BOT release identifier. Same-vintage NOT_ESTABLISHED.
- Preserve THA asset PASS, liability PASS, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED. Do not infer portfolio revision from current-account revisions or trade BPM7 note.
- Detail: docs/GCR_THAILAND_THA_Q2_2026_BOT_SEPTEMBER_ANNUAL_REVISION_AND_IMF_VINTAGE_BOUNDARY_AUDIT_CONTINUATION300_20261128.md; commit 7aa7c75a93545a3221ef42fd9d42ab118f367cff. Next: reopen only on portfolio-specific BOT revision metadata/new pair or matched IMF vintage metadata. ₹0; UNKNOWN never PASS.

## Continuation 301 — Türkiye TUR Q2-2026 CBRT September release / revision boundary (28-Nov-2026)
- Official CBRT September-2026 BOP PDF Table 2 separately reports portfolio A/L for September month, Jan–Sep cumulative and rolling 12-month periods. These do not expose a Q2-only April–June pair.
- Official September data ZIP and Revision Policy PDF locators were found, but both first-party retrievals timed out; no bytes, schema, Q2 observations, headers or hashes captured. Methodological index identifies 13-Aug financial-account revision and 13-May investment-fund shares on portfolio liabilities, but no Q2-specific revision ID. July 24 press release No.2026-29 concerns currency/deposits and derivatives, not portfolio liabilities.
- Reused prior Q2 asset PASS and liability REVIEW (USD87m residual); no arithmetic or IMF query repeated. Same-vintage NOT_ESTABLISHED; TUR remains DATA_CAPTURED / PARTIAL / NOT PASS, vintage PENDING, FULL_PASS NO, aggregate NOT_AUTHORIZED.
- Detail: docs/GCR_TURKIYE_TUR_Q2_2026_CBRT_SEPTEMBER_RELEASE_Q2_REVISION_AND_PORTFOLIO_LEG_BOUNDARY_AUDIT_CONTINUATION301_20261128.md; commit 755643fe7b306d6547fb68624966ac703bd2bed8. Reopen only with distinct supported official Q2 monthly legs and revision metadata. ₹0; UNKNOWN never PASS.

## C302 — Burundi BDI Q2-2026 BRB publication-catalogue and INSBU scope audit (28-Nov-2026)
- Reused C155 historical BRB dual-leg table and archived IMF Q2 rows; no repeated extraction or IMF query.
- BRB “Autres Documents” visible catalogue still shows Q4-2025 BOP monetary-policy report (26-Feb-2026), not a Q2-2026 BOP report. BRB monthly bulletin index exposes Jan–Mar 2026 only.
- INSBU Q2-2026 provisional bulletin is listed for Aug-2026, but the page characterizes the series as foreign-trade bulletins; it is not evidence of portfolio BOP asset/liability legs.
- No new Q2 A/L values or raw bytes/schema/vintage captured. Keep BDI SOURCE_FOUND / NOT_CAPTURED / PARTIAL; do not promote. This is a bounded index audit, not proof that no other BRB distribution route exists.
- Detail: docs/GCR_BURUNDI_BDI_Q2_2026_BRB_PUBLICATION_CATALOGUE_AND_INSBU_QUARTERLY_SCOPE_AUDIT_CONTINUATION302_20261128.md; commit 647fe7f41653e404d7e2dad6528d528d54d93bb0. Reopen only on new official BRB Q2 BOP report, distinct machine-readable export, or dated portfolio revision record.


## C303 — CCIL FX-Clear USD/INR SPOT CSV 182-day window / duplicate / field-semantics audit (28-Nov-2026)
- Re-read current continuity records and Library Mother File; C288 five raw CSVs materialized read-only and all SHA-256 values reproduced.
- CCIL official page: SPOT/C-SPOT/R-SPOT are distinct, spot rates in Rupees, Individual Trade Details CSV max date range 182 days/six months. All five file spans are under cap but coverage completeness is not established.
- July-2024 Forex Settlement Regulations define Spot as second-business-day settlement value date. Oct-2022 notification describes R-Spot matched spread/quantity/timestamp and reference-rate adjustment; do not apply this R-Spot price formula to ordinary SPOT without documentation.
- Combined exact duplicate extras 213,519; 58,415 duplicate groups; maximum tuple multiplicity 240; 1,123 non-positive prices (404 negative, 719 zero). No stable trade ID, Quantity unit, status/cancellation or duplicate-export policy captured. Keep raw rows unchanged; no OHLC or GCR ingestion.
- Detail: docs/GCR_CONTINUATION303_CCIL_FX_CLEAR_SPOT_182_DAY_WINDOW_DUPLICATE_AND_FIELD_SEMANTICS_AUDIT_20261128.md; commit 66e183d1a98c475d11a05903c6fc5f2e7cee57bc. Reopen only with official field dictionary/export metadata and approved transaction identity/dedup definition; no paid access or external contact.


## Continuation 304 — CCIL FX-Clear official FAQ semantics follow-up (28-Nov-2026)
- Preflight: current Ledger, Queue, Registry, fixed 63-country matrix, Library Mother File and C303 report reread; accepted C303 arithmetic/hash work reused, not repeated.
- Official CCIL USD/INR FAQ confirms IFN300 transaction reference (Field 20), related reference (Field 21), NEWT/AMND/CANC, duplicate-message and original-deal validation; accepted/matched Spot cancellation requires both counterparties before cut-off; unmatched transactions can be cancelled unilaterally with CANC.
- Scope boundary: IFN300 is a settlement/reporting message, not the public Individual Trade Details CSV schema. No CSV mapping, stable trade ID, cancellation-row inclusion, Quantity unit/scale or ordinary SPOT Trade Price definition established. Exact tuple deduplication remains BLOCKED; raw rows unchanged; no OHLC/GCR admission.
- Superseded 2019 notification not used as current schema; 2022 R-Spot notification not generalized. No country matrix edit. Report docs/GCR_CONTINUATION304_CCIL_FX_CLEAR_OFFICIAL_FAQ_CANCELLATION_AND_FIELD_SEMANTICS_BOUNDARY_20261128.md. ₹0; UNKNOWN never PASS; production invariants unchanged.


## Continuation 305 — CCIL Data Sharing Policy / Terms of Use permission gate (28-Nov-2026)
- Preflight: current Ledger, Queue, Registry, fixed 63-country matrix, Library Mother File and C303/C304 reports reread. Accepted CSV integrity/QA and IFN300 lifecycle findings reused; no duplicate extraction or arithmetic.
- Official Oct-2025 Data Sharing Policy: public website data may be used for non-commercial purposes; non-commercial bespoke data request requires formal request, approval and Undertaking; no redistribution; data must be cited; index/instrument creation restricted unless agreement permits. The exact project/user classification and undertaking status were not established.
- Official Website Terms prohibit systematic or automated collection including scraping, data mining, extraction and harvesting; commercial use requires express written consent. Therefore CCIL automated website acquisition is CLOSED / NOT_ADMISSIBLE absent separate written authorization.
- Existing five CSVs remain unchanged as user-uploaded evidence; no new CCIL acquisition. No legal conclusion about the user's past download route. No redistribution, automated downloader, scraper, dedup, OHLC or GCR admission; no matrix edit.
- Detail: docs/GCR_CONTINUATION305_CCIL_DATA_SHARING_POLICY_AND_AUTOMATED_COLLECTION_TERMS_GATE_20261128.md. ₹0; no external contact without explicit approval; UNKNOWN never PASS; production invariants unchanged.


## Continuation 306 — RBI DBIE research-use / automated acquisition terms audit (28-Nov-2026)
- Preflight reread current Ledger, Queue, Registry, fixed cohort, Library Mother File and C289/C305. Reused existing RBI TXT hash/QA; no duplicate download or scan.
- RBI Copyright Policy permits accurate, unmodified reproduction with RBI acknowledgement, subject to third-party rights. DBIE FAQ says public access without account and permits research use with courtesy to DBIE/RBI. May-2022 brochure describes reusable/downloadable time-series and lists daily interbank USD/INR rates.
- RBI DBIE is a stronger official candidate for manual, cited research downloads. Explicit API/scraping/scheduled acquisition permission was not found; automation remains NOT_ESTABLISHED. No automated collector approved or built.
- C289's latest date 31-Jul-2026, High/Low inversion and outliers remain unchanged; no column swap, OHLC or GCR ingestion. Keep separate from CCIL SPOT transaction records and FBIL benchmark rates.
- Detail: docs/GCR_CONTINUATION306_RBI_DBIE_USDINR_RESEARCH_REUSE_AND_AUTOMATION_TERMS_AUDIT_20261128.md. ₹0; no external contact; UNKNOWN never PASS; production invariants unchanged.


## Continuation 307 — RBI DBIE empty XLSX intake classification (28-Nov-2026)
- Preflight reread current Ledger, Queue, Registry, fixed cohort, Library Mother File and C306/C289. Materialized exact Library XLSX file_00000000bb648211b164e248f8375c0d read-only: 5,302 bytes, 11×5 worksheet, only title/source/Date heading and dash marker, zero observation rows. SHA-256 7d730c669776fdabb6ca63a1b6ce299a9da80bd0ef7599649e9445bb658741ad.
- Classify as EMPTY EXPORT / NOT_DATASET; do not merge or re-upload. Existing RBI TXT C289 remains substantive through 31-Jul-2026; no TXT re-scan or data repair. No OHLC/GCR admission, no country matrix change.
- Detail: docs/GCR_CONTINUATION307_RBI_DBIE_EMPTY_XLSX_INTAKE_AND_DUPLICATE_SOURCE_CLASSIFICATION_20261128.md. ₹0; no unapproved automation; UNKNOWN never PASS; production invariants unchanged.


## Continuation 308 — RBI Reference Rate Archive manual-export route audit (28-Nov-2026)
- Preflight reread current Ledger, Queue, Registry, fixed cohort, Library Mother File and C305–C307. Reused DBIE interbank source audit; no duplicate data download or CCIL route attempt.
- Official RBI Reference Rate Archive page exposes USD selection, From/To date fields and Excel download. No export payload or selected date observations captured. RBI Press Release 2018-2019/35 states FBIL assumed USD/INR reference-rate computation/dissemination from 10-Jul-2018; RBI homepage 27-Nov-2026 attributes current reference rates to FBIL.
- Treat as separate reference benchmark, not interbank OHLC or CCIL SPOT. Locator PASS; payload NOT_CAPTURED; no merge or GCR admission. Report docs/GCR_CONTINUATION308_RBI_REFERENCE_RATE_ARCHIVE_OFFICIAL_MANUAL_EXPORT_AND_SERIES_BOUNDARY_20261128.md. ₹0; no unapproved automation, no external contact; production unchanged.


## Continuation 309 — RBI DBIE official metadata timeliness and lineage audit (28-Nov-2026)
- Preflight reread current Ledger, Queue, Registry, fixed cohort, Library Mother File and C306–C308 reports; reused C289 data QA, no repeated extraction or arithmetic.
- MoSPI Government of India Compendium 2025 metadata identifies RBI DBIE daily interbank USD/INR series, daily frequency, one-month timeliness, collection from AD Category-I banks and authorised standalone Primary Dealers through CIMS, and final RBI FMRD validation. Metadata dates 14/15-May-2026; MoSPI directs users to source agencies for current updates.
- Existing TXT latest date 31-Jul-2026 is 120 calendar days old on 28-Nov-2026; stale relative to the one-month benchmark, but not proof of formal SLA breach. C289 OHLC anomalies remain blocked; C307 XLSX empty; C308 FBIL reference fixing remains non-equivalent. No new payload or automation permission established; no GCR admission.
- Detail: docs/GCR_CONTINUATION309_RBI_DBIE_OFFICIAL_METADATA_TIMELINESS_AND_DATA_LINEAGE_AUDIT_20261128.md. No country matrix change; ₹0; UNKNOWN never PASS; production invariants unchanged.



| FX / India DBIE | RBI DBIE public daily USD/INR | C306–C310; official Master Direction FTD/GPB and CIMS reporting | DBIE OHLC field semantics NOT_ESTABLISHED; C289 High<Low anomaly unresolved; OHLC admission BLOCKED | CLOSED for generic Master Direction / Annex-II interpretation; do not repeat | Only a new official DBIE-specific data dictionary/methodology with field definitions, observation window and aggregation semantics |


## Continuation 311 — RBI DBIE USD/INR OHLC official documentation gap adjudication (28-Nov-2026)
- Preflight re-read current Ledger, Queue, Registry, fixed 63-country matrix and Library Mother File; reused C289/C306–C310 evidence without repeat extraction or processing.
- RBI Data Definitions page (17-Jun-2026) yielded no DBIE OHLC field definition. MoSPI 2025 entry 4.1.58 covers Forex Turnover and points to FTD/GPB Annex-II; that reporting methodology is not a public OHLC dictionary. RBI older spot/interbank definitions and reference-rate explanation are generic and non-equivalent.
- Decision: OHLC Open/High/Low/Close semantics and observation window NOT_ESTABLISHED; C289 anomaly BLOCKED/REVIEW; GCR NOT_ADMITTED. No raw data, 63-country matrix, or production change.
- Detail: `docs/GCR_CONTINUATION311_RBI_DBIE_USDINR_OFFICIAL_OHLC_DOCUMENTATION_GAP_ADJUDICATION_20261128.md`; commit `20871c5ae02ced8e58824f4bb42fede229cd1deb`. Next only official report-specific DBIE metadata/export footnote or RBI OHLC data dictionary. ₹0; UNKNOWN never PASS; no external contact or automation.

 
## Continuation 312 — RBI DBIE Forex Market navigation and report-specific metadata access audit (28-Nov-2026)
- Preflight re-read current Ledger, Queue, Registry, C311 report and Library Mother File / pages 32–37 FX registers; reused prior evidence and skipped completed C289/C307–C311 tasks.
- RBI April-2026 Comprehensive Guide maps monthly RBI USD purchase/sale Table 4 to Statistics > Financial Market > Forex Market; Table 4 is not daily interbank OHLC. RBI DBIE Brochure 2022 confirms the daily interbank USD/INR series exists but does not define its modern report ID, OHLC fields, observation window or aggregation.
- Official portal root returned 418 and /DBIE/ returned a JS shell with no readable catalogue through this retrieval surface. Access limitation only; no claim of outage or nonexistence.
- Status: report-specific metadata NOT_LOCATED / NOT_CAPTURED; OHLC semantics NOT_ESTABLISHED; C289 BLOCKED/REVIEW; GCR NOT_ADMITTED. No mirror/API, substitution, raw data change or matrix edit.
- Detail: `docs/GCR_CONTINUATION312_RBI_DBIE_FOREX_MARKET_NAVIGATION_AND_REPORT_METADATA_ACCESS_AUDIT_20261128.md`; commit `6eacea7c66f8f9b95e1ba419a12a4c851ed2b0a2`. Next C313 normal browser manual navigation to inspect exact official daily interbank report metadata/footnotes and actual export; if unavailable, preserve blocker. ₹0; UNKNOWN never PASS; no unapproved automation or production change.

 
## Continuation 313 — RBI DBIE manual-access attempt and external catalogue cross-check (28-Nov-2026)
- Preflight re-read current Ledger, Queue, Registry, C312 report, Library Mother File and FX evidence pages 30, 32–39; skipped prior PASS audits C289/C307–C312.
- Official DBIE normal route returned a JS shell with zero readable lines; no interactive session available to submit a report search/export form. No guessed API, scraping, reverse engineering or bypass.
- MoSPI 2024 entry 4.1.59 and RBI turnover press releases cover daily merchant/interbank turnover in USD million, not USD/INR OHLC.
- Third-party RSI catalogue's `IB_FOREX_RT_RN` is discovery-only, not verified by RBI. Dataful secondary snapshots conflict: 6,308 rows/latest 30-Jun-2026 vs indexed 6,331 rows/latest 31-Jul-2026; no file downloaded or admitted.
- Status: official report ID/metadata/export NOT_CAPTURED; OHLC semantics NOT_ESTABLISHED; C289 BLOCKED/REVIEW; GCR NOT_ADMITTED. No raw file/matrix changes or substitutions.
- Detail: `docs/GCR_CONTINUATION313_RBI_DBIE_MANUAL_ACCESS_AND_SECONDARY_CATALOGUE_CROSSCHECK_20261128.md`; commit `73b0b25b10ce588164f8bab77992511cde8c5930`. Next C314 requires RBI-owned report-specific publication/export reference or authorized browser capture of exact report and original bytes. ₹0; UNKNOWN never PASS; no automation or production changes.

 
## Continuation 314 — RBI-owned publication reference and official interbank OHLC export gate (28-Nov-2026)
- Preflight re-read current Ledger, Queue, Registry, C313 report, Library Mother File and page-34 identity register; skipped completed C289/C307–C313 work.
- RBI DBIE Brochure 2022 confirms exact daily interbank USD-vis-a-vis-INR series title/existence. RBI 2024 URL-change release confirms data.rbi.org.in as official portal. Neither provides current report ID or raw export.
- RBI Report 722 is reference-rate polling methodology (11:45–12:15 IST, randomly selected five-minute window), not interbank OHLC. RBI Foreign Exchange Turnover releases and MoSPI FTD/GPB metadata concern USD-million turnover/reporting, not daily rate OHLC.
- Status: series existence PASS only; live report ID/metadata NOT_CAPTURED; official raw export NOT_ACQUIRED; OHLC semantics NOT_ESTABLISHED; C289 BLOCKED/REVIEW; GCR NOT_ADMITTED. No raw data, matrix or production changes.
- Detail: `docs/GCR_CONTINUATION314_RBI_OWNED_PUBLICATION_REFERENCE_AND_OFFICIAL_INTERBANK_OHLC_EXPORT_GATE_20261128.md`; commit `58b05b1d2edcf976422659fdeab9c9ae060fac7d`. Next C315 requires public interactive browser or user-provided official DBIE report capture and original export bytes/hash/QA. Do not repeat generic searches. ₹0; UNKNOWN never PASS; no automation or production change.

 
## Continuation 315 — Library RBI USD/INR interbank candidate-file intake and forensic QA (29-Nov-2026)
- Preflight re-read current Ledger, Queue, Registry, C314 report, Library Mother File 1–53 and pages 29, 30, 33, 34, 42; skipped C289/C307–C314 accepted/bounded work. No duplicate upload.
- TXT candidate `Daily Interbank Forex Rates (USD vis-a-vis INR) (1).txt`: 348,819 bytes, SHA-256 `ac8cbec57bc8c87b2c4cacd5a02f68620e44672f488bd711fd0f81565ca6bf1c`; 6,330 rows 08-Aug-2000–31-Jul-2026; zero parse/date/duplicate/order errors. Header claims RBI but official URL/report ID/retrieval proof absent: NOT_VERIFIED. XLSX companion 11×4 shell, no observations; SHA-256 `7d730c669776fdabb6ca63a1b6ce299a9da80bd0ef7599649e9445bb658741ad`.
- Candidate QA: 6,124 complete OHLC rows; 6,017 High<Low under printed labels; 14 pass conventional bounds as printed; hypothetical swap passes 5,971, leaves 153 failures; no swap performed. 21-Mar-2016 Open 3,355.73 outlier corroborated as misprint by secondary Measure of India page only. Dataful later snapshot 6,331 rows vs candidate 6,330; Measure per-series counts one higher after comparable period/misprint handling; one-row reconciliation unresolved.
- Status: local structural QA PASS only; official provenance NOT_VERIFIED; OHLC mapping BLOCKED; outlier BLOCKED/REVIEW; secondary reconciliation UNRECONCILED; GCR NOT_ADMITTED. No source substitution, data edit, matrix change, workflow or production integration.
- Detail: `docs/GCR_CONTINUATION315_LIBRARY_RBI_USDINR_INTERBANK_CANDIDATE_FILE_FORENSIC_QA_20261129.md`; commit `91a37eb8ad484324fb2b81a1703ba8e64403ca16`. Next C316 requires official RBI DBIE report 691 capture/export evidence and original untouched bytes, metadata, field order, units, coverage and retrieval timestamp; only then reconcile row gap and OHLC failures. ₹0; UNKNOWN never PASS; no automation/external contact.


## Continuation 316 — RBI DBIE report identity disambiguation / official export access gate (29-Nov-2026)
- Mandatory preflight re-fetched current Ledger, Queue, Registry and C315 report; reused Library Mother File and FX evidence pages; skipped C289–C315 completed/bounded work and did not rescan or rehash the existing TXT/XLSX.
- Narrow official RBI Publications lookup of numeric `ID=691` resolves to a 2015 Primary Dealers prudential-guidelines Master Circular, not the daily USD/INR interbank series. This distinguishes RBI Publications ID namespace from a possible internal DBIE table/report identifier; it does not disprove a separate DBIE identifier 691.
- No RBI-owned report-specific DBIE metadata/export, OHLC definitions, observation window, field order, units, coverage or original bytes were captured. The available DBIE rendering is a JS shell and no interactive form-submission browser is available in this session.
- C316 completed only as report-ID disambiguation/access-gate audit. Underlying export acquisition remains NOT_CAPTURED; C289 candidate provenance NOT_VERIFIED, OHLC NOT_ESTABLISHED/BLOCKED, 6,330 vs 6,331 UNRECONCILED, GCR NOT_ADMITTED. No API guessing, scraping, mirror substitution, reference-rate/turnover substitution, raw edits, matrix/workflow/production changes.
- Detail: `docs/GCR_CONTINUATION316_RBI_DBIE_REPORT_IDENTITY_DISAMBIGUATION_AND_EXPORT_ACCESS_GATE_20261129.md`; commit `4afcea5617c66d93e1539730644bd3148305846c`. Next: authorized normal browser capture or user-provided official DBIE report/export with report metadata, fields, units, coverage, retrieval time and untouched bytes/hash. ₹0; no external contact/automation; UNKNOWN never PASS.


## Continuation 317 — Federal Reserve H.10 USD/INR alternative-source eligibility audit (29-Nov-2026)
- Preflight re-fetched current Ledger, Queue, Registry and C305 terms gate; reused Library Mother File and existing FX records. C305's handoff asks for a distinct official USD/INR source with explicit reusable terms and machine-readable historical coverage. Existing Library `FRB_H10 (3)(1).csv` is monthly; it was reused as metadata only, not re-downloaded or rescanned. CCIL C303–C305 and RBI C289–C316 were not repeated.
- Official Federal Reserve H.10 country page confirms daily INR per USD noon buying rates in New York, based on a sample of market participants; weekly release cadence is Monday 4:15 p.m. ET through prior Friday. Current India page visibly spans 03-Jan-2000–20-Nov-2026; DDP package metadata lists `H10/H10/RXI_N.B.IN`, 1973-01-02–2026-11-20, 14,059 observations. The 1973 metadata vs page-visible 2000 start requires raw-export reconciliation.
- Federal Reserve Board Disclaimer says, unless otherwise indicated, Board-site information is public domain and may be copied/distributed without permission with source citation. This is a Board-originated reference benchmark, not RBI DBIE interbank OHLC, CCIL transaction tape or FBIL fixing.
- Official Board XML route identified (`https://www.federalreserve.gov/releases/h10/data/FRB_h10_xml.zip`), but one-time retrieval failed in this environment; no raw bytes/hash or row-level QA. Machine-readable route IDENTIFIED; payload NOT_CAPTURED; GCR NOT_ADMITTED. Potential future factor name `FED_H10_USDINR_NOON_BUYING_RATE`, pending raw QA and PIT/factor suitability.
- Detail: `docs/GCR_CONTINUATION317_FEDERAL_RESERVE_H10_USDINR_ALTERNATIVE_SOURCE_ELIGIBILITY_AUDIT_20261129.md`; commit `72185b5da3be57c8d578113af69ee2824fe66552`. Next: supported official XML/CSV download or user-provided original file; preserve bytes/hash; reconcile 1973/2000 coverage; validate schema, ND, duplicates, missingness, revisions and latest date. No FRED API key/account assumed; ₹0; no external contact/CCIL automation; no matrix or production changes.


## Continuation 318 — Federal Reserve H.10 official India daily history / DDP CSV access audit (29-Nov-2026)
- Preflight re-fetched current Ledger, Queue, Registry and C317 report; reused existing Library `FRB_H10 (3)(1).csv` metadata. That Library file is monthly (`RXI_N.M.IN`), not daily; it was not re-downloaded, re-uploaded or rehashed. Skipped C289–C317 completed work except C317's open raw payload gate.
- Official Federal Reserve H.10 Country Data > India page opened successfully. It is titled Historical Rates for the Indian Rupee, states INR per USD and displays daily history 03-Jan-2000–20-Nov-2026 in release vintage 23-Nov-2026. Page includes `ND` states; do not forward-fill or convert to zero. Last five rows: 16-Nov 93.9200; 17-Nov 93.4700; 18-Nov 93.4700; 19-Nov 93.2900; 20-Nov 92.6700 INR/USD.
- Official methodology: New York noon buying rate for cable transfers payable in foreign currencies, based on a sample of market participants collected by FRBNY. Not RBI interbank OHLC, CCIL transaction SPOT or FBIL fixing.
- Official DDP Choose page still lists H.10 Statistical Release — Daily rates CSV, last 10 observations, 3.5 KB, 23 series; Format page lists CSV/Excel/SDMX and date-range controls, but legacy Build Your Package is retired. Do not assume arbitrary historical date-range construction works. Preformatted packages scheduled for removal 31-Mar-2027; DDP page 01-Jul-2027. XML link exists but retrieval surface rejected ZIP content type; no raw bytes/hash captured.
- C317's 1973-01-02 / 14,059 metadata claim against `H10/H10/RXI_N.B.IN` remains UNRECONCILED: C318 cannot prove that this is India-only daily observation count or that India page history begins in 1973. Only page-level coverage 03-Jan-2000–20-Nov-2026 is accepted. Monthly Library `RXI_N.M.IN` is not daily substitute.
- Decision: official page-level daily history PASS; DDP recent 10-observation CSV package identified PASS; full daily raw payload NOT_CAPTURED; row-level QA/ND count/revision/PIT NOT_DONE; 1973 metadata UNRECONCILED; GCR NOT_ADMITTED. No synthetic CSV made from page snippets, no scraper/automation, no API key or paid service.
- Detail: `docs/GCR_CONTINUATION318_FEDERAL_RESERVE_H10_INDIA_DAILY_HISTORY_AND_DDP_CSV_ACCESS_AUDIT_20261129.md`; commit `5e441ddd702c7ff16c77bc5cd228c40ee08d92b8`. Next: ordinary official DDP last-10 CSV download by user/authorized operator or supported official long-history XML/CSV payload; preserve original bytes/hash then validate schema, coverage, unique dates, ND, gaps and revisions. ₹0; no matrix or production change; UNKNOWN never PASS.


## Continuation 319 — Federal Reserve H.10 daily sample intake (29-Nov-2026)
- New non-country-series evidence task; no change to the immutable 63-country cohort or its status denominator.
- Existing Library `FRB_H10 (1)(1).csv`: 3,672 bytes, SHA-256 `cafe63d09de50d3e051f0733f5c6ded7382ebf2194447d128b9f5d28fd5012d9`; INR identifier `H10/H10/RXI_N.B.IN`; 10 unique dates 26-Oct–06-Nov-2026, 24 columns, numeric INR values. Exact 10/10 match to official 23-Nov H.10 India history page.
- This sample's original DDP download provenance is NOT_ESTABLISHED and it is not the current latest-ten package through 20-Nov. Full history/ND/gap/revision/PIT gates remain NOT_DONE; H.10 GCR admission NOT_ADMITTED. No country row promoted; cohort/matrix unchanged.
- Detail report: `docs/GCR_CONTINUATION319_FEDERAL_RESERVE_H10_EXISTING_DAILY_CSV_FORENSIC_QA_20261129.md`. Next: C320 current official DDP daily CSV capture if supplied through ordinary download; otherwise preserve access blocker and choose next executable priority item.

## Continuation 320 — H.10 DDP current payload route closure (29-Nov-2026)
- Official DDP page confirms latest release 23-Nov-2026 and H.10 Daily rates CSV last 10 observations / 23 series. Direct Output.aspx URL resolved, but current retrieval returned unsupported CSV content type and normal download failed; no bytes/hash/row QA captured.
- C319 existing sample is not current through 20-Nov. H.10 remains NOT_ADMITTED; no country row or cohort status changed.
- Report: `docs/GCR_CONTINUATION320_FEDERAL_RESERVE_H10_CURRENT_DDP_DOWNLOAD_ACCESS_BLOCKER_20261129.md`. Reopen only with an original user/authorized-browser payload or a genuinely new supported transfer route; otherwise advance queue after a fresh duplicate preflight.


## Continuation 322 — H.10 DDP series coverage metadata reconciliation (29-Nov-2026)
- Reused C321 raw file and 115/115 overlap result; no duplicate processing.
- Official DDP Review 16-Nov vs 23-Nov metadata: same 23 H.10 daily series, each series Available To advances 13-Nov to 20-Nov and each observation count increases exactly +5.
- India Rupee series `H10/H10/RXI_N.B.IN` Available From 1973-01-02, 14,054 → 14,059 observations. The former 1973-vs-2000 discrepancy is resolved for series metadata only; no raw pre-2000 history admitted.
- Full raw-history payload, original download provenance, revision/PIT and GCR admission remain NOT_CAPTURED / NOT_ESTABLISHED / NOT_DONE / NOT_ADMITTED. VEB/VES alias unresolved.
- Report `docs/GCR_CONTINUATION322_FEDERAL_RESERVE_H10_23_SERIES_COVERAGE_METADATA_RECONCILIATION_20261129.md`, commit `5a4dbe4a5f32bd16354aaf433b899ae69ca0b50b`.
- Next: wait for GEO NBG Q3-2026 release trigger 30-Nov-2026; inspect only new Q2 revision pair and vintage metadata after publication; otherwise select next Rank-1 country after matrix and report-history preflight. No duplicate C261/C294 checks, no IMF re-query/cohort rebuild, ₹0, UNKNOWN never PASS.


## Continuation 325 — IDN India trade-exposure overlay fingerprint (2026-11-29)
| Country | Authority / source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| IDN Indonesia | PIB 19-Nov-2026 India-Indonesia WGTI release; Embassy Jakarta Economic & Commercial Brief 02-Nov-2026 (DGCIS); DGCIS TIA portal; Indonesian Ministry of Trade CY2025 / Jan-Sep 2026 release | C325: docs/GCR_CONTINUATION325_INDONESIA_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | FY2025-26 Indian bilateral trade USD24.78bn; exports USD4.491bn; imports USD20.292bn; commodity exposure mapped; listed-sector hypotheses only; no stock signal | Do not repeat PIB/Embassy commodity extraction or merge Indian FY with Indonesian CY series. Keep C185/C186/C193 BOP work closed absent new vintage evidence; no IMF GET | New official dated trade/catalyst update or company-level filing plus synchronized Indian market confirmation; for BOP, a new archived IMF vintage/observation timestamp or official BI-IMF same-vintage bridge |


## Continuation 326 — MYS India trade-exposure overlay fingerprint (2026-11-29)
| Country | Authority / source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| MYS Malaysia | Indian Department of Commerce TradeStat; IBEF India-Malaysia trade profile (FY2025-26); Malaysia MFA official visit release (CY2025); MITI/MATRADE trade releases | C326: docs/GCR_CONTINUATION326_MALAYSIA_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | Indian FY26 exports USD6.82bn, imports USD14.17bn; Malaysian CY25 total USD18.59bn kept as separate series; commodity/sector hypotheses mapped; no issuer-level stock signal | Do not merge FY and CY series; do not repeat MYS BNM FX capture, IMF raw extraction or A/L numeric comparisons; retain C299 vintage unresolved | New dated bilateral trade/market-access/commodity catalyst or issuer disclosure plus synchronized NSE evidence; BOP reopen only on observation-specific vintage/revision metadata |


## Continuation 327 — THA Thailand India trade-exposure overlay fingerprint (2026-11-29)
| Country | Authority / source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| THA Thailand | PIB 14th India–Thailand JTC release (16-Nov-2026); Department of Commerce TIA/DGCIS portal; IBEF India–Thailand FY26 profile (Oct-2026) | C327: `docs/GCR_CONTINUATION327_THAILAND_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md` | PIB FY26 trade USD21.49bn (+12.6%); IBEF USD21.47bn (exports 5.05bn/imports 16.42bn); discrepancy retained. Commodity/sector map only; no issuer-level market signal | Do not repeat C209 matrix evidence-link correction, C300 BOT annual revision audit, or existing BOT/IMF A/L numeric comparisons. Do not treat IBEF summary as raw DGCIS payload. | New official dated trade/commodity release or issuer filing with synchronized NSE evidence; BOP only on portfolio-specific BOT revision metadata or matched IMF observation vintage |


## Continuation 328 — ZAF South Africa India trade-exposure overlay fingerprint (2026-11-29)
| Country | Authority / source fingerprint | Evidence | Status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| ZAF South Africa | High Commission of India Pretoria (MoCI figures); Department of Commerce TIA/DGCIS; IBEF country profile Apr-2026; RBI Table 116 | C328: `docs/GCR_CONTINUATION328_SOUTH_AFRICA_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md` | HCI FY26 Apr-Jan total USD13.0234bn; IBEF approximate FY26 USD15.56bn kept separate. Secondary commodity map led by gold/coal/ores imports and engineering/petroleum/pharma exports; no issuer signal | Do not repeat SARB EXCX135D route probes, C255/C298 BOP FX methodology, IMF numeric comparisons, or treat IBEF commodity summary as raw DGCIS data | New official dated HS-level DGCIS capture or issuer filing with synchronized NSE evidence; BOP only on complete Q2 FX payload + SARB BOP conversion method |


## Continuation 329 — BGD Bangladesh India trade-exposure overlay fingerprint (2026-11-29)
- Preflight re-read current Ledger, Queue, Registry, fixed cohort/matrix, India Trade Exposure overlay, Library Mother File and C239 BGD report. Reused C239 net-only source boundary; no repeated PDF extraction, net-to-leg inference, IMF GET or cohort rebuild.
- New trade evidence: Assistant High Commission of India Rajshahi FY26 through-Feb values USD9.73bn exports / USD1.62bn imports / USD11.35bn total; IBEF Oct-2026 FY26 profile USD10.58bn / USD1.78bn / USD12.36bn. Different period/vintage windows retained without forced reconciliation.
- Commodity overlay: IBEF profile identifies cotton/textiles USD2.05bn, engineering USD1.92bn, petroleum USD807.86m, chemicals USD668.02m, rice USD546.64m, spices USD328.46m, minerals USD308.31m and pharma USD301.92m exports. RBI Tables 117/118 independently corroborate selected rice/spices/oil-meal/cotton-textile values; FY26 provisional status retained.
- DGFT port restrictions (May/Aug 2025) and Aug/Oct-2026 bilateral trade-barrier discussions documented as policy/logistics channels, not implemented changes. No raw HS8 DGCIS export, issuer-level exposure or synchronized NSE evidence.
- BGD remains SOURCE_FOUND/PARTIAL; portfolio A/L NOT_CAPTURED; vintage UNKNOWN; FULL_PASS NO; aggregate NOT_AUTHORIZED. No matrix/cohort/production/workflow changes.
- Detail: docs/GCR_CONTINUATION329_BANGLADESH_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md; report commit 1ceab2f09ebd4b93112cd909105888b24ef68e6a. Next: official DGCIS HS8 FY26 and monthly Apr–Sep-2026 raw extract/filters/vintage/hash, then issuer filings + synchronized NSE evidence. ₹0; UNKNOWN never PASS.


## Continuation 330 — Bangladesh DGCIS HS8 trade-data acquisition gate audit (29-Nov-2026)
- Preflight re-read current Ledger, Queue, Registry, fixed 63-country matrix and C329; Library search found no verified BGD HS8 raw payload or mapping file. Reused C329 next action; no C239 PDF repeat, no IMF query/cohort rebuild.
- TIA Data Extraction public route exposes FY/CY, month, country BANGLADESH PR, Export/Import/Both, HS8, Value/Volume and currency; official FAQ confirms CSV/XLSX export after submit + CAPTCHA, monthly extraction and 10,000-row all-country/all-commodity HS8 restriction. DGCIS data coverage through Sep-2026.
- TradeStat MEIDB Country-wise Principal Commodity wise all HSCode route found; Jan-2018–Sep-2026, Revised Final through Mar-2026 and Final through Sep-2026, last updated 18-Nov-2026. UI filters visible, but no form submission/download possible in this session.
- TIA says current data uses DGCIS mapping 2026-27; visible mapping links end at 2025-26. 2025-26 workbook locator resolved but XLSX bytes/hash not captured; 2026-27 mapping not located. MEIDB warns HS code reallocation/drop and unit changes from Apr-2026; bridge NOT_ESTABLISHED.
- Exact extraction spec: FY25-26 Apr-Mar and FY26-27 Apr-Sep; Bangladesh; separate Export/Import; HS8; Value USDm and Volume separate; split monthly if >10k; save untouched bytes/hash, filters, update/vintage and QA. Raw BGD HS8 payload NOT_CAPTURED; CAPTCHA/download NOT_EXECUTED; GCR NOT_ADMITTED.
- BGD C239 national BOP remains separate: portfolio A/L NOT_CAPTURED; vintage UNKNOWN; FULL_PASS NO; aggregate NOT_AUTHORIZED. No matrix/cohort/production/workflow changes.
- Detail: docs/GCR_CONTINUATION330_BANGLADESH_DGCIS_HS8_TRADE_DATA_ACQUISITION_GATE_AUDIT_20261129.md; report commit 546b8e27f367793860adb190bd62cf219bdbda38. Next: normal public portal download and original bytes, plus official 2026-27 mapping/change notice; then QA and issuer/NSE join. ₹0; UNKNOWN never PASS.


## Continuation 331 — Vietnam VNM India trade-to-equity overlay (29-Nov-2026)
- Preflight re-read current Ledger, Queue, Registry, fixed 63-country matrix, Library Mother File and C330. VNM matrix status source FOUND, capture NO, A/L NOT_CAPTURED, vintage UNKNOWN, FULL_PASS NO, aggregate NOT_AUTHORIZED.
- Reused VNM C59/C124. C124 already closed official SBV Q2-2026 national portfolio dual-leg source search; no repeat SBV annual reports, NSO adjacent releases, IMF query or cohort rebuild. Trade overlay is a distinct workstream.
- Official Embassy Hanoi page: FY2025-26 bilateral merchandise trade USD18.28bn (+15.98%); India exports USD6,665.86m; Vietnam fifth-largest ASEAN partner/19th global. Embassy's printed Vietnam-export-to-India unit is malformed (“USD 11,615.23 billion”); do not use or silently correct. Commodity summaries recorded as profile evidence, not raw HS8.
- IBEF Oct-2026 secondary profile cross-check: USD18.27bn trade, exports USD6.66bn/imports USD11.61bn; commodity summary remains secondary. Joint Statement 06-May-2026: USD25bn 2030 target, market-access/supply-chain and investment cooperation.
- Issuer-specific exposure, dated catalyst, synchronized NSE price-volume/sector relative strength and FII/DII confirmation NOT_VALIDATED/NOT_CAPTURED; no stock call or factor admission. Raw DGCIS HS8 payload/hash NOT_CAPTURED.
- VNM national BOP remains PARTIAL / NOT PASS under C124; no matrix/cohort/denominator change.
- Detail: docs/GCR_CONTINUATION331_VIETNAM_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md; report commit 9b4d91d2a626ca4db9ac588deab63ffd908183d4. Next: advance to next eligible in-cohort country after fresh matrix and route-history preflight; reopen VNM only on genuinely new official trade raw data/issuer evidence or new Q2 dual-leg BOP publication. ₹0; UNKNOWN never PASS.


## Continuation 332 — NPL Nepal India trade-to-equity overlay (2026-11-29)
| Country | Source-route / task fingerprint | Evidence | Status | Duplicate-prevention decision | Reopen condition |
|---|---|---|---|---|---|
| NPL Nepal | Embassy of India Kathmandu Commerce Wing Brief; DGCI&S ITJ India–Nepal Country Profile; PIB 18-Sep-2026 IGSC; prior NPL C94 NRB BPM6 route | C332 report: docs/GCR_CONTINUATION332_NEPAL_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | FY26 bilateral merchandise trade USD9.38899bn (Indian FY); CY2024 UN COMTRADE HS-2 commodity composition; policy/connectivity and power channel mapped; issuer-level exposure and NSE confirmation NOT_CAPTURED | C94 NRB XLSX route is closed; do not repeat NRB byte retrieval or IMF query. Keep calendar-year HS-2 and FY26 totals separate. | New official FY26 item-wise DGCIS HS8 file, implemented policy change, issuer disclosure plus synchronized NSE evidence; BOP only on a new official Q2 A/L source with vintage metadata. |


## Continuation 333 — BRA Brazil India trade-to-equity overlay (2026-11-29)
| Country | Source-route / task fingerprint | Evidence | Status | Duplicate-prevention decision | Reopen condition |
|---|---|---|---|---|---|
| BRA Brazil | Embassy of India Brasília; Consulate General of India São Paulo; PIB TMM 07-Oct-2025; Embassy Brazil New Delhi | C333 report: docs/GCR_CONTINUATION333_BRAZIL_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | CY2025 bilateral trade USD15.21bn; CY2024 ComexStat HS commodity table; H1 CY2026 aggregate USD8.774bn; conditional sector channels; issuer/NSE signal NOT_CAPTURED | Distinct trade overlay, not a BOP task. Do not retry closed BCB/IMF Q2 routes or repeat Brazil Reconstruction. Keep CY2024 item values separate from CY2025/H1-2026 totals. | New official item-level data or implemented policy; issuer filing plus synchronized NSE market evidence. BOP only with new official Q2 portfolio A/L and vintage metadata. |


## Continuation 334 — PHL Philippines India trade overlay fingerprint (2026-11-29)
| Country | Source / evidence fingerprint | Status | Duplicate-prevention decision | Reopen only if |
|---|---|---|---|---|
| PHL Philippines | Department of Commerce TIA/DGCIS FY26 YTD partner snapshot; PIB 14th JWGTI 05-Jun-2026; DGCI&S FY2024-25 Country Profile Report | C334 report: docs/GCR_CONTINUATION334_PHILIPPINES_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | FY26 YTD exports USD2.33bn/imports USD1.57bn, PIB total USD3.9bn; FY25 exports USD2,162.05m/imports USD1,210.04m; FY25 pharma/petroleum/tyres/engineering exports and gold/electronics imports mapped. No issuer-level or NSE signal. Existing PHL C212 BOP remains DATA_CAPTURED, asset/liability REVIEW, vintage PENDING, FULL_PASS NO. | New official dated HS-level data/implemented policy, issuer filing plus synchronized NSE evidence; BOP only with new official portfolio revision record or IMF observation-level vintage field. Do not repeat C212 parser, IMF acquisition or generic vintage search. |


## Continuation 335 — CHL Chile India trade overlay fingerprint (2026-11-29)
| Country | Source / evidence fingerprint | Status | Duplicate-prevention decision | Reopen only if |
|---|---|---|---|---|
| CHL Chile | Embassy of India Santiago Bilateral Brief (03-Oct-2026); Embassy Chile Fact Sheet; Chile Government SUBREI Ficha País 2025 (Apr-2026); DGCIS TIA FY26 YTD; PIB CEPA update (30-Aug-2026) | C335 report: docs/GCR_CONTINUATION335_CHILE_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | FY25 India DGCIS total USD3,758.50m; Chile Customs CY25 approx USD5.38–5.393bn; Chile SUBREI CY25 USD5,691.8m; FY26 TIA YTD USD1.22bn exports / USD5.03bn imports. Chile SACH CY25 export-to-India: copper concentrates USD2,222m, gold USD1,026m, iodine USD229m, molybdenum USD178m, copper anodes USD107m. No issuer/NSE signal. CHL BOP C253 remains revised net-only with current-vintage portfolio A/L not exposed. | Do not repeat C160/C161/C253 BDE/BCCh BOP extraction or credential-gated API route. Do not merge Chile SACH with India HS8 or calendar and fiscal-year series. | New official raw HS-level/period-matched data, implemented CEPA/tariff or contract, issuer disclosure with synchronized NSE evidence; BOP only with permitted official export exposing both revised Q2 portfolio legs, series IDs, update/vintage metadata and raw bytes/hash. |


## Continuation 336 — MEX Mexico India trade overlay fingerprint (2026-11-29)
| Country | Source / evidence fingerprint | Status | Duplicate-prevention decision | Reopen only if |
|---|---|---|---|---|
| MEX Mexico | Embassy of India Mexico brief (updated 27-Nov-2026); DGCI&S Embassy Profile (04-Feb-2026); RBI Bulletin Nov-2025; NITI Aayog Trade Watch Q4 FY26; PIB PTA release 28-Oct-2026 | C336 report: docs/GCR_CONTINUATION336_MEXICO_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | FY24-25 DGCI&S USD8.62bn; CY2025 Embassy USD11.090bn; FY24-25 engineering exports USD3.5bn, auto group USD1.8bn; NITI HS30 2025 pharma exports USD0.29bn; PTA talks launched, not implemented. No issuer/NSE signal. MEX BOP C272 remains asset REVIEW/liability PASS, vintage PENDING. | Do not repeat C246/C254/C272 BOP numeric/vintage work or token-gated SIE API. Reopen trade only on official HS-level data, implemented PTA/tariff, issuer filing plus synchronized NSE evidence. Keep CY and FY periods separate. |


## Continuation 337 — PER Peru India trade overlay fingerprint (2026-11-29)
| Country | Source / evidence fingerprint | Status | Duplicate-prevention decision | Reopen only if |
|---|---|---|---|---|
| PER Peru | Embassy of India Lima page (last updated 01-Nov-2026); DGCI&S ITJ Peru Country Profile (20-May-2026); PIB 9th India–Peru negotiation round (06-Nov-2025); Peru MFA 04-Feb-2026; PIB FTA status list | C337 report: docs/GCR_CONTINUATION337_PERU_INDIA_TRADE_TO_EQUITY_TRANSMISSION_PRIORITY_AUDIT_20261129.md | FY24-25 trade USD5,985.07m; FY25-26 Embassy USD10.02bn; FY24-25 gold imports USD4,438.73m (89.08%), bulk minerals USD428.21m; FY26 commodity split not captured. FTA talks ongoing, not implemented. PER BOP asset NOT_STARTED, liability PASS, vintage PENDING, FULL_PASS NO. | Do not infer FY26 gold/copper split from FY25 composition. Reopen trade on official DGCIS FY26 monthly HS8 raw export/mapping/vintage/hash, implemented FTA tariff, issuer filing plus synchronized NSE evidence. Keep BOP asset-side source task separate. |


## Continuation 338 — PER Peru DGCIS HS8 acquisition gate fingerprint (2026-11-29)
| Country | Source-route / task fingerprint | Evidence | Status | Duplicate-prevention decision | Reopen condition |
|---|---|---|---|---|---|
| PER Peru | MEIDB monthly Country-wise Principal Commodity-wise all HSCode; TIA FY/month/country/Import-Export/HS8/Value/Volume controls; DGCIS FY2025-26 mapping workbook | C338: docs/GCR_CONTINUATION338_PERU_DGCIS_HS8_ACQUISITION_AND_MAPPING_GATE_20261129.md | Route selectors and PERU filter visible; mapping workbook locator found; original mapping bytes/hash and raw monthly HS8 payload NOT_CAPTURED; mapping vintage applicability UNKNOWN | C337 aggregate baseline reused; no BOP/IMF re-query, no commodity share extrapolation, no cohort rebuild. Do not count source discovery as raw-data capture. | Original mapping bytes/hash and executed monthly FY25-26 Peru HS8 raw exports/imports with source vintage, units and metadata; then issuer filing plus synchronized NSE confirmation. |


## Continuation 339 — SAU SAMA October-2026 release-day gate fingerprint (2026-11-29)
| Country | Source-route / task fingerprint | Evidence | Status | Duplicate-prevention decision | Reopen condition |
|---|---|---|---|---|---|
| SAU Saudi Arabia | SAMA Advance Release Calendar (29-Nov-2026 October data); SAMA Monthly Bulletin Statistics; September-2026 Table 2 Contd.6 p.131 | C339: docs/GCR_CONTINUATION339_SAUDI_ARABIA_SAMA_OCT2026_RELEASE_DAY_VINTAGE_GATE_20261129.md | October bulletin not located/captured in checked public retrieval surface; September Q2 A/L numeric PASS retained; Q2 estimated; vintage PENDING; FULL_PASS NO; aggregate NOT_AUTHORIZED | Do not repeat September PDF extraction, prior ±0.5m numeric comparison or IMF query. Release calendar date is a due trigger, not evidence of publication. | October-2026 bulletin becomes accessible and exposes Q2 portfolio A/L revision plus observation-specific vintage/revision metadata. |

## Continuation 339 — LKA Sri Lanka India trade-to-equity overlay fingerprint (2026-11-29)
| Country | Source / evidence fingerprint | Status | Duplicate-prevention decision | Reopen condition |
|---|---|---|---|---|
| LKA Sri Lanka | Lok Sabha Committee Sixteenth Report (Sep-2026); HCI Colombo; Sri Lanka MFA/EDB; Sri Lanka DoC ISFTA; NSE-hosted MAZDOCK/CEAT filings; APSEZ annual report and CWIT release | C339 report: docs/GCR_CONTINUATION339_SRI_LANKA_INDIA_TRADE_TO_EQUITY_PRIORITY_AUDIT_20261129.md | LKA fixed-cohort Tier-4 member; prior C188 is BOP-only, no prior LKA trade overlay found. FY26 Indian DoC and CY25 Sri Lankan series kept separate; direct issuer ownership/operations evidence found for MAZDOCK, ADANIPORTS and CEAT; no earnings materiality or synchronized NSE signal. | New period-matched HS8 payload, implemented ETCA/tariff, executed contract, or issuer disclosure + synchronized NSE evidence. BOP only on distinct current CBSL Table 2.10 export/revision/vintage ID; do not repeat C175–C177 closed routes. |


## C338 Part-2 — PER Peru DGCIS HS8 extraction method / raw-data blocker fingerprint (2026-11-29)
| Country | Source / task fingerprint | Status | Duplicate-prevention decision | Reopen condition |
|---|---|---|---|---|
| PER Peru | Official TIA Data Extraction manual/FAQ; FY25-26, PERU, monthly, HS8, Import/Export, Value/Volume, CSV/XLSX controls; DGCIS FY25-26 mapping link | C338 updated report: docs/GCR_CONTINUATION338_PERU_DGCIS_HS8_ACQUISITION_AND_MAPPING_GATE_20261129.md | Extraction method confirmed; no Peru post-submit rows returned; mapping link fetch failed at official host. Raw monthly HS8 export/import and mapping bytes/hash remain NOT_CAPTURED. Do not label method discovery as acquisition PASS. | Obtain official mapping workbook and run 12-month FY25-26 Peru HS8 Import/Export downloads with original files, units, filters, metadata and SHA-256; then QA before issuer/NSE join. |


## C338 Part-3 — interactive TIA CAPTCHA blocker fingerprint (2026-11-29)
| Country | Source / task fingerprint | Status | Duplicate-prevention decision | Reopen condition |
|---|---|---|---|---|
| PER Peru | Official TIA Data Extraction dashboard + FAQ/User Manual CAPTCHA workflow | C338 report: docs/GCR_CONTINUATION338_PERU_DGCIS_HS8_ACQUISITION_AND_MAPPING_GATE_20261129.md | FY25-26/PERU/HS8/Import-Export/Value-Volume selectors confirmed; FAQ requires CAPTCHA after Submit and again at CSV/XLSX download. No interactive browser control in this assistant session; raw data and mapping bytes NOT_CAPTURED. Paid DGCIS route excluded. | One-time authorized CAPTCHA/download in official TIA UI; then assistant hashes, validates 12-month HS8 keys, units/vintage, mapping and issuer evidence. |


## C338 Part-4 — Peru DGCIS Library files fingerprint and duplicate prevention (2026-11-29)
| Country | Source/file fingerprint | Status | Duplicate-prevention decision | Reopen condition |
|---|---|---|---|---|
| PER Peru | DGCIS_DATA (1)–(5).csv; SHA-256, row counts and code sets in C338 Part-4 report | Annual India→Peru export value+quantity 2,646 HS8 rows exact code/description match; annual Peru→India import value+quantity 154 HS8 rows exact match; annual totals USD1,149.132m and USD8,870.465m. Monthly India→Peru file only Apr-Feb, 2,586 codes; March missing and 60 codes absent. Mapping XLSX not found; metadata/vintage incomplete. | Do not re-fetch or reprocess annual files absent new version/source; do not infer missing March or map commodity to issuer without disclosures. C337 bilateral totals reused. | Add March and full monthly HS8 export series, attach FY25-26 mapping workbook and source vintage metadata; then proceed to issuer filing evidence and synchronized NSE confirmation. |


## Cross-country DGCIS Library batch fingerprint gate (29-Nov-2026)
| Batch | Evidence | Status | Duplicate-prevention / reopen condition |
|---|---|---|---|
| DGCIS_DATA (6)–(25) | 20 CSVs, ten value/quantity pairs, 152,697 rows; exact pairwise HS8+description sequence alignment; HS8 width 8; repeated HS8 keys in every file; no country/direction metadata | DATA_CAPTURED; identity/direction UNKNOWN; row grain QA HOLD | Do not infer partner or direction; do not deduplicate repeated HS8 rows. Reopen when a country/direction/vintage/filter manifest and report-grain explanation are attached. |


## Continuation 340 — MDA Moldova Q2-2026 national portfolio-flow source gate fingerprint (29-Nov-2026)
| Country | Source / task fingerprint | Status | Duplicate-prevention decision | Reopen condition |
|---|---|---|---|---|
| MDA Moldova | NBM official Q2-2026 BOP release (30-Sep-2026), standard/detailed/analytic BPM6 attachments; IMF SDDS NSDP; prior IMF Q2 observations | C340 report: docs/GCR_CONTINUATION340_MOLDOVA_Q2_2026_NATIONAL_PORTFOLIO_FLOW_SOURCE_GATE_20261129.md | Source discovery PASS; Q2 portfolio net located but not A/L; raw workbook/hash, separate asset/liability flow values and same-vintage NOT_CAPTURED. IIP stocks excluded; no IMF re-query. | Capture official NBM workbooks and validate separate Q2 A/L flows, units/signs, SHA-256 and observation vintage. |


## Continuation 340 Addendum — Official alternate NBM route and financial-account boundary (29-Nov-2026)
- Found the Romanian-language official NBM international-accounts release dated 30-Sep-2026. Its downloadable attachments are: Dashboard `02_Dashboard_q2_2026.xlsx`, Statistical Bulletin `03_Buletin_statistic_3_2026.xlsx`, Tables & Charts `04_Tabele_Diagrame_2026_q2.xlsx`, Annexes `05_Anexe_CI_2026_q2.xlsx`; the release also links full analytical PDF `01_NA_CI_q2_2026_CI.pdf`. These are an alternate official naming set, not the older 02_Tables_Charts / 01_Statistical bulletin filenames. Official source page: https://bnm.md/ro/printpdf/content/conturile-internationale-ale-republicii-moldova-trimestrul-ii-2026-date-provizorii
- The NBM release text states Q2-2026 financial-account net inflows EUR 896.2m, composed of net transactions reducing residents' external financial assets by EUR 769.8m and net transactions increasing residents' liabilities to nonresidents by EUR 126.4m. This is the whole financial account, not portfolio investment; do not allocate these totals to portfolio A/L.
- NBM Interactive Database report generator search-index evidence identifies report DBP22 as Balance of Payments BPM6 analytical presentation, supports Quarterly and EUR/USD, and contains distinct Portfolio investment rows: 3.2 Portfolio investment; 3.a.2 Net acquisition of financial assets; 3.p.2 Net incurrence of liabilities. This confirms the required table schema and route, but the selected-period Q2-2026 numeric output was not retrieved in this session.
- Direct open of the analytical PDF, XLSX and interactive DBP17 route still failed (cache miss/internal error). The indexed DBP22 generator page is visible but selected-period values are not exposed. Therefore no Q2 portfolio A/L number, raw file bytes, SHA-256 or vintage is claimed.
- IMF SDDS NSDP page states last update 27-Nov-2026 and reports Q2/26 portfolio investment net USD -29.00m. This is a net-only national summary statistic; it does not close the separate A/L gate.
- Status remains source discovery PASS; national dual-leg capture NOT_CAPTURED; dual-leg comparison NOT_DONE; same-vintage PENDING; MDA full acceptance NO; aggregate NOT_AUTHORIZED.


## Continuation 340 Part-4 — MDA DBP22 duplicate-prevention fingerprint (29-Nov-2026)
| Country | Source/task fingerprint | Status | Duplicate-prevention decision | Reopen condition |
|---|---|---|---|---|
| MDA Moldova | NBM DBP22 official interactive BPM6 analytical report; Quarterly; EUR/USD; 2026; portfolio 3.2 / assets 3.a.2 / liabilities 3.p.2 | C340 Part-4 report | Series-tree and configuration confirmed; selected Q2 numeric output unavailable (cache miss); A/L bytes, values and vintage NOT_CAPTURED | Official selected-period Q2 export or original XLSX/PDF bytes with metadata, hash and separate leg values. Do not repeat tree search, net-only lookup or IMF query. |


## Continuation 69 Part-5 — PER C338 priority scorecard fingerprint (29-Nov-2026)
| Country/task | Priority evidence | Current score completeness | Status / duplicate prevention | Reopen condition |
|---|---|---|---|---|
| PER — FY25-26 DGCIS HS8 monthly + mapping | FY26 bilateral Embassy USD10.02bn; annual Peru-to-India HS8 gold+copper 97.419%; fixed cohort member; active monthly/mapping blocker | 40% trade input available but not cohort-normalized; 25% commodity criticality evidenced; 20% issuer transmission UNKNOWN; 10% shock catalyst not established; 5% provenance/vintage partial. Composite NOT_CALCULATED. | Continue C338; skip C337 overlay and annual five-file QA; no IMF/BOP re-query. Annual files PASS; monthly export 11/12 and 60 codes missing; monthly import not captured; mapping bytes/hash absent. | Official interactive TIA CSV/XLSX export after user-side CAPTCHA and official mapping workbook bytes/hash plus metadata. |


## Continuation 69 Part-6 — SAU October-2026 bulletin publication / Q2 vintage fingerprint (30-Nov-2026)
| Country | Source/task fingerprint | Status | Duplicate-prevention decision | Reopen condition |
|---|---|---|---|---|
| SAU Saudi Arabia | Official SAMA Monthly Bulletin Statistics page; official Advanced Release Calendar; October-2026 publication card dated 29-Nov-2026 | October bulletin publication CONFIRMED; PDF/table content, Q2 A/L revision values, bytes/hash and observation-vintage metadata NOT_CAPTURED; September Q2 A/L numeric PASS retained; VINTAGE_PENDING; FULL_PASS=NO | Do not repeat September PDF extraction, accepted ±USD0.5m arithmetic, or IMF GET. Do not infer October table values from publication card or unrelated reserve statistics. | Retrieve official October PDF and extract Q2 portfolio assets/liabilities plus revision/vintage metadata; only then test same-vintage against archived IMF snapshot. |


## GCR Continuation 341 — Morocco MAR Q2-2026 FX conversion method gate (30-Nov-2026)
- Preflight re-fetched Master Continuity Ledger, GCR Master Priority Queue and Historical Task Registry; reviewed C87 MAR report and fixed 63-country matrix. Reused C87 accepted national Q2 portfolio legs, component arithmetic, archived IMF rows and hashes; no duplicate extraction or IMF query.
- Official Bank Al-Maghrib 2024 reference-rate methodology and 25-Dec-2023 press release verified. From 02-Jan-2024, daily reference USD/MAD is based on qualifying interbank market-maker transactions between 08:30–15:30, otherwise five-minute firm bid/ask observations; daily reference is published 16:15. BAM explicitly says reference rates are mainly for revaluation of foreign-currency assets/liabilities and are not intended as reference for FX transactions.
- Office des Changes 2024 annual BOP/PEF methodology confirms financial-account net acquisition/net incurrence presentation and bank settlement reports as principal source, but reviewed text does not specify the portfolio transaction USD/MAD conversion rule or quarterly aggregation. Older settlements-statistic methodology cannot be transplanted to BOP transaction flows.
- Therefore BAM reference methodology PASS as methodology discovery only; Office des Changes transaction conversion rule NOT_ESTABLISHED; Q2 daily/quarterly transaction FX series NOT_CAPTURED; no numeric MAD/USD conversion, residual or same-vintage claim. MAR remains PARTIAL / NOT PASS; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_CONTINUATION341_MOROCCO_MAR_Q2_2026_FX_CONVERSION_METHOD_GATE_20261130.md; commit 63e09dffd0b6aa89d7e235dc05ee9d07a4dea6ee.
- Exact next: obtain official Office des Changes/BAM documentation explicitly naming transaction-flow FX conversion source/rule or official Q2 transaction conversion export; if unavailable, retain PARTIAL and advance to next unfinished in-cohort task. No matrix/cohort/production/workflow/selector changes; ₹0; official/free only; UNKNOWN never PASS.


## GCR Continuation 333 Part-2 — Brazil FY2025-26 Library HS8 payload QA / India market transmission (2026-12-01)
- Re-fetched current Master Ledger, GCR Priority Queue, Historical Task Registry, India Market Transmission Country Priority Layer, fixed 63-country cohort and matrix; re-read C333 Brazil, C334 Philippines and related Library records. C333 was previously completed as a bounded trade overlay; its explicit reopen condition permits a new official/item-level commodity dataset. Reopened only the trade overlay, not BRA BOP.
- Library country folders contain four Brazil FY2025-26 HS8 files: IMPORT value+quantity (1,630 rows each) and EXPORT value+quantity (3,750 rows each). Exact HS8+description sequence alignment PASS in both pairs; all HS codes eight digits; no duplicate HS8 keys; one export quantity Unit Name is blank; quantities have mixed units and must not be summed across units. Raw SHA-256 values and byte counts are in the C333 Part-2 report.
- Library value totals: India imports from Brazil USD8,050,427,665; exports to Brazil USD7,022,096,144; two-way USD15,072,523,809; derived India trade balance -USD1,028,331,521. Official PIB Commerce release 31-Aug-2026 reports FY25-26 bilateral trade USD15.07bn; Library sum reconciles at two-decimal-billion headline precision. PIB validates aggregate only, not the Library split.
- Import top-10 HS8 concentration = 80.645% (crude oil, cane sugar, soybean oil, iron ore, cotton, copper ore, gold, mung beans, iron/steel scrap, sesame). Export top-10 concentration = 30.031% (insecticides, diesel, medicines, fungicides, ATF, auto/motorcycle parts, agrochemicals, aluminium billets). Mixed commodity exposure creates conditional channels to refining/OMCs, sugar/edible oils, metals/mining/copper, textiles, food/agri-processing, agrochemicals, pharma, auto components and aluminium/engineering.
- Official Embassy source names Indian corporate presence in Brazil across oil & gas, automotive, IT, pharma and aluminium. This is presence evidence only; Brazil-specific listed-issuer revenue/materiality, current catalyst and synchronized NSE/FPI/DII confirmation remain NOT_VALIDATED/NOT_CAPTURED. 1–5 session edge UNKNOWN; no stock signal.
- Library workbooks lack source URL, exact extraction timestamp, filter receipt and mapping vintage. Raw pair QA PASS; provenance/vintage PARTIAL. Do not overstate publisher attribution from filename alone.
- Brazil national Q2-2026 BOP remains BLOCKED / NOT PASS due the existing BCB PA/Dataflow identity/history issue; no BOP/BCB/IMF route was retried. Fixed 63-country cohort/matrix unchanged; aggregate NOT_AUTHORIZED.
- Report: docs/GCR_CONTINUATION333_PART2_BRAZIL_INDIA_DGCIS_HS8_LIBRARY_QA_AND_NSE_SECTOR_TRANSMISSION_20261201.md; commit c11a1422ca517d81015a3a5e081852b68a85220b.
- Next: recover Library source/filter/vintage receipt; then test Brazil-linked issuer materiality from official filings and dated NSE evidence. If no material issuer exposure/market confirmation, keep edge UNKNOWN and select next unfinished country using the 40/25/20/10/5 research-only policy and actual Library folders. No production/workflow/selector changes; ₹0; UNKNOWN never PASS.


## GCR Continuation 333 Part-3 — Brazil issuer exposure / dated catalyst check (2026-12-01)
- Reused C333 original trade overlay and C333 Part-2 Library HS8 QA; no repeated HS8 arithmetic, raw-file downloads, BOP/BCB/IMF work or cohort rebuild. BRA remains in fixed 63-country cohort; national Q2-2026 BOP remains BLOCKED / NOT PASS.
- Official Bajaj Auto FY2025-26 MD&A confirms wholly owned Bajaj Do Brasil subsidiary, nearly 32,000 CY2025 unit sales (vs >13,000 CY2024), Manaus local production, 50,000 annual capacity, >60 dealerships in 24 states and >54,000 riders. Brazil subsidiary revenue/profit share is not separately established in the reviewed MD&A. The India→Brazil HS8 motorcycle-parts line cannot be assigned to Bajaj without exporter/importer identifiers.
- Official Sun Pharma SEBI Regulation 30 disclosure dated 29-Jul-2026 confirms ANVISA approval to manufacture/market semaglutide injection in Brazil and planned launch with Hypera Pharma; Brazil semaglutide market estimate USD413m is total market, not Sun Pharma sales. Sun Pharma Brazil page confirms sales/distribution operations; actual post-approval launch status and Brazil-specific realized revenue not captured. HS8 pharma rows cannot be assigned to Sun Pharma.
- Issuer operational exposure is now CONFIRMED for Bajaj Auto and Sun Pharma, but issuer materiality and HS8 company-level attribution remain PARTIAL/NOT_ESTABLISHED. No synchronized NSE price-volume/sector RS, FX, commodity or FPI/DII response captured; Brazil 1–5 session edge UNKNOWN; no stock call.
- Report: docs/GCR_CONTINUATION333_PART3_BRAZIL_ISSUER_EXPOSURE_AND_DATED_CATALYST_VERIFICATION_20261201.md; commit 057d6329cdc5c2d3ff43b3b83c4833ddcb5ffa65.
- Next: obtain subsidiary financials / post-approval launch update and issuer-specific shipment/order evidence; then synchronize NSE and FPI/DII. If materiality remains unproven, keep UNKNOWN and advance to next unfinished Library country. No BOP/matrix/cohort/production/workflow/selector change; ₹0; UNKNOWN never PASS.



## GCR Continuation 342 Part-1 — MAR Library trade overlay (2026-12-01)
| Country | Work fingerprint | Status | Duplicate-prevention decision | Reopen / next evidence |
|---|---|---|---|---|
| MAR Morocco | FY2025-26 country-specific IMPORT/EXPORT HS8 VALUE+QUANTITY workbooks; 320 import rows and 2,566 export rows; PPL/FACT/Tata Chemicals OCP-linked exposure | Pair alignment and duplicate-key QA PASS; strict HS8 structure PARTIAL (12 import / 53 export exceptions); trade-to-sector overlay PARTIAL; national Q2 BOP PARTIAL / NOT PASS | Do not repeat C87 national extraction, IMF raw-row retrieval, generic BAM reference-rate methodology, or the C342 Library pair arithmetic. Do not rebuild fixed 63-country cohort. | Recover original TIA source/filter/extraction/mapping receipts; issuer shipment-level attribution; synchronized NSE/sector/FX/commodity/FPI-DII panel. Reopen C341 FX only on new official Office des Changes/BAM BPM6 transaction-flow conversion documentation. |
- Report: docs/GCR_CONTINUATION342_PART1_MOROCCO_INDIA_HS8_LIBRARY_TRADE_TO_EQUITY_TRANSMISSION_20261201.md.



## GCR Continuation 343 Part-1 — NPL FY2025-26 Library HS8 addendum (2026-12-01)
| Country | Work fingerprint | Status | Duplicate-prevention decision | Reopen / next evidence |
|---|---|---|---|---|
| NPL Nepal | New FY2025-26 country-specific IMPORT 537-row and EXPORT 7,891-row HS8 VALUE+QUANTITY combined workbooks; IOC pipeline/supply and NTPC/NVVN cross-border power role | Pairing/duplicate QA PASS; strict HS8 PARTIAL (21 import / 292 export 7-digit exceptions); description/unit completeness PARTIAL; aggregate value reconciliation REVIEW (+USD0.229880m vs DGCI&S total); sector overlay PARTIAL; stock edge UNKNOWN; national Q2 BOP BLOCKED / NOT PASS | C332 aggregate baseline and CY2024 HS-2 mapping are not repeated. New FY26 item-wise payload satisfies C332 reopen condition. Do not repeat closed NRB XLSX route, IMF query or cohort rebuild. Do not replace C332 baseline until source/filter/mapping reconciliation is resolved. | Recover TIA/DGCIS source/filter/extraction/mapping receipt; resolve total discrepancy; shipment-level IOC/NTPC/edible-oil counterparty; synchronized NSE/sector/FX/commodity/final FPI-DII. BOP only on new official Q2 portfolio A/L + vintage evidence. |
- Report: docs/GCR_CONTINUATION343_PART1_NEPAL_FY2025_26_LIBRARY_HS8_TRADE_TO_EQUITY_ADDENDUM_20261201.md.


## ISR Israel — FY2025-26 Library bilateral HS8 trade overlay (C344, 2026-12-01)
- Scope is trade-to-India-equity overlay only; distinct from fixed Q2-2026 IMF BOP dual-leg national validation. Do not infer Q2 BOP legs or change cohort membership.
- Library fingerprint: ISRAEL_IMPORT_HS8_VALUE_2026-12-01.xlsx + ISRAEL_IMPORT_HS8_QUANTITY_2026-12-01.xlsx; ISRAEL_EXPORT_HS8_VALUE_2026-12-01.xlsx + ISRAEL_EXPORT_HS8_QUANTITY_2026-12-01.xlsx; FY2025-26 monthly INR/USD and quantity fields.
- State: Value/Quantity HS-code pair QA PASS (1,522 import; 3,609 export); strict eight-digit coverage PARTIAL (1,505/1,522 imports; 3,483/3,609 exports); unit cleanliness PARTIAL (whitespace-only 1 import/2 export); aggregate reconciliation REVIEW (Library USD3.901414bn vs PIB USD3.93bn). Issuer transmission PARTIAL; event impact UNKNOWN.
- Closed duplicate boundary: do not rerun exact four-file pair audit unless new source bytes/revision appear. Reopen for original source URL/filter/export timestamp/mapping hash, official exact FY26 reconciliation, shipment counterparty data, or new dated tariff/FTA/event evidence.
- Report: docs/GCR_CONTINUATION344_PART1_ISRAEL_FY2025_26_LIBRARY_HS8_TRADE_TO_EQUITY_ADDENDUM_20261201.md.


## KAZ Kazakhstan — India bilateral HS8 trade overlay gap audit (C345, 2026-12-01)
- Scope distinct from fixed Q2-2026 IMF BOP validation. C144/C145 BOP numeric legs CLOSED/PASS; C293 vintage trigger pending; no IMF/BOP retry or cohort rebuild in C345.
- Library files: IMPORT quantity 112 rows; EXPORT value+quantity 1,509 rows each, exact HS-key/description pair. IMPORT value file NOT_LOCATED. Export HS8 1,453/1,509; import quantity HS8 109/112; mixed quantity units preserved.
- Export USD185.233690m (all source codes), strict HS8 USD173.402182m. No import value => no bilateral total/balance; GCR trade-scale score NOT_CALCULABLE. Market impact NOT_RANKED; 1–5 session edge UNKNOWN.
- Duplicate prevention: do not repeat export pair QA absent new bytes; reopen when KAZ import Value payload and provenance appear. Detail docs/GCR_CONTINUATION345_PART1_KAZAKHSTAN_FY2025_26_LIBRARY_HS8_TRADE_PAIR_GAP_AUDIT_20261201.md.


## PER Peru — C346 monthly HS8 / DGCIS mapping revalidation (2026-12-01)
- PER remains in fixed 63-country cohort; queue continues C338 active trade-data blocker. Netherlands (NLD) is Tier-1 in India trade priority list but not a cohort member; no denominator substitution.
- Existing Library annual FY26 import/export Value+Quantity pair PASS retained from C338; no duplicate annual pair QA. Five files and hashes documented in C338/C346. Monthly export 11/12, March absent, 60 annual HS8 codes absent; monthly import payload NOT_CAPTURED; FY25-26 mapping workbook bytes/hash NOT_CAPTURED.
- Official TIA page currently states classification uses DGCIS 2026-27 mapping and mapping file list includes 2025-26; no mapping workbook bytes or FY25-26 applicability bridge acquired. Interactive page timed out; no CAPTCHA bypass or hidden endpoint.
- Reopen only on user-side normal official TIA monthly import/export download (March and missing monthly imports) and original mapping bytes/hash; then reconcile and proceed issuer/NSE panel. Detail docs/GCR_CONTINUATION346_PART1_PERU_LIBRARY_MONTHLY_HS8_AND_DGCIS_MAPPING_REVALIDATION_20261201.md. BOP status unchanged; no IMF re-query/cohort rebuild.


## PER Peru — C346 monthly HS8 / DGCIS mapping revalidation (2026-12-01)
- PER remains in fixed 63-country cohort; queue continues C338 active trade-data blocker. Netherlands (NLD) is Tier-1 in India trade priority list but not a cohort member; no denominator substitution.
- Existing Library annual FY26 import/export Value+Quantity pair PASS retained from C338; no duplicate annual pair QA. Five files and hashes documented in C338/C346. Monthly export 11/12, March absent, 60 annual HS8 codes absent; monthly import payload NOT_CAPTURED; FY25-26 mapping workbook bytes/hash NOT_CAPTURED.
- Official TIA page states current classification uses DGCIS 2026-27 mapping. Its 2025-26 link resolves to https://www.dgciskol.gov.in/QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx, but direct download failed; bytes/hash and FY25-26 applicability bridge remain NOT_CAPTURED/UNKNOWN. Official user instructions require ordinary submit/download with CAPTCHA; no bypass.
- Reopen only on user-side normal official TIA monthly import/export download (March and missing monthly imports) and original mapping bytes/hash; then reconcile and proceed issuer/NSE panel. Detail docs/GCR_CONTINUATION346_PART1_PERU_LIBRARY_MONTHLY_HS8_AND_DGCIS_MAPPING_REVALIDATION_20261201.md. BOP status unchanged; no IMF re-query/cohort rebuild.


## PER Peru — C347 DGCIS legacy mapping route / TIA protocol (2026-12-01)
- C338 annual FY26 import/export Value+Quantity pairing PASS retained; C346 monthly/mapping blocker still open. Library re-search yielded no new Peru March export, monthly import or mapping workbook bytes.
- Official old DGCI&S site exposes FY25-26 mapping link; link resolves to XLSX but fetch failed due unsupported MIME and download failure. Mapping bytes/hash NOT_CAPTURED. TIA says current mapping 2026-27; no FY25-26 applicability bridge.
- Official TIA FAQ documents monthly country-specific HS8 Value/Volume Import/Export and CAPTCHA CSV/XLSX process. Reopen when user-side normal official download supplies missing payloads and mapping bytes/hash. Report C347. No BOP/cohort retry.


## C348 — Peru active blocker / KAZ duplicate quantity guard (2026-12-01)
- Preflight re-read Ledger/Queue/Registry/India Transmission. Peru remains active per queue; no country/cohort substitution.
- Library delta search: no new Peru March monthly export, monthly import or mapping workbook. KAZ import quantity file 112 rows is same C345 quantity-side evidence; duplicate copy not a new revision. No KAZ import value file surfaced.
- Do not rerun Peru annual pairing or KAZ export pairing. Reopen Peru on official TIA monthly Import/Export HS8 Value+Volume files and FY25-26 mapping bytes/hash. Report C348.


## C349 — Peru active monthly HS8 blocker / KAZ import-value absence (2026-12-01)
- Library recheck found no new Peru March monthly export, monthly import HS8 Value/Quantity or FY25-26 mapping bytes/hash. C338 annual pair PASS remains closed; do not rerun absent new bytes.
- Kazakhstan Import Value remains NOT_LOCATED; existing 112-row quantity file and duplicate are same C345 evidence, not a revision.
- Peru remains active per queue and fixed cohort; reopen on official TIA monthly Import/Export HS8 Value/Volume files and FY25-26 mapping bytes/hash. Report C349.


## GCR Continuation 360 — Uruguay Library HS8 trade-pair audit (2026-12-02)
- New country-specific Library files were inspected under /URUGUAY. URY is a member of the immutable 63-country cohort; no cohort change. C353/C355 Peru PASS work and C359 mapping-vintage boundary reused; no duplicate PASS work.
- IMPORT Value/Quantity: 81/81 rows; all URUGUAY; exact HS-code/description/country sequence; zero duplicates; 80/81 strict HS8; one 7-digit code 4041020 retained unchanged. Pair alignment PASS; HS8 PARTIAL; provenance/vintage not accepted.
- EXPORT Value/Quantity: 802/996 rows; 802 common codes, 194 quantity-only codes, zero duplicates and zero description mismatches among common codes; strict HS8 781/802 value and 970/996 quantity. Pair FAIL / NOT_ACCEPTED; do not rank from the unmatched pair.
- FY25-26 monthly USD Value-file totals, provisional and not reconciled to official portal receipts: India imports from Uruguay USD289.547124m; exports USD143.641618m; combined USD433.188742m; derived balance -USD145.905506m. Import top lines: crude petroleum USD137.130m (47.36%), saw logs USD72.438m (25.02%), other logs USD38.630m (13.34%). Export Value-file leads: 1000–1500cc cars USD41.611m (28.97%), edible fixed vegetable oils USD28.294m (19.70%), <=1000cc cars USD10.580m (7.37%). Export lines are descriptive only because pair fails.
- No source/filter receipt, original portal URL or mapping-vintage evidence found. Issuer-specific shipment/counterparty/materiality, synchronized NSE/sector/FX/commodity/VIX/final FPI-DII and 1–5 session edge remain NOT_ESTABLISHED / UNKNOWN / NOT_RANKED. Country FULL_PASS=NO; no normalized 63-country rank.
- Detailed report: docs/GCR_CONTINUATION360_URUGUAY_LIBRARY_HS8_TRADE_PAIR_AUDIT_AND_63_COUNTRY_INVENTORY_DELTA_20261202.md; commit b98b1ddf563dbec725b41470d5934c768e311f5a.
- Uruguay status: IMPORT_PAIR_PASS; EXPORT_PAIR_FAIL; HS8_PARTIAL; PROVENANCE_PARTIAL; ISSUER_LINK_NOT_ESTABLISHED; MARKET_EDGE_UNKNOWN. Peru remains the active separate mapping/monthly-source blocker under C359; C353/C355 PASS not rerun.
- Next: reconcile Uruguay's 194 quantity-only export codes with the original source/filter; complete fixed-63 country manifest using cohort codes, deduplicating aliases/root copies; continue issuer attribution only from official evidence. ₹0; no cohort/BOP/production/workflow/selector/ranking/invariant change; UNKNOWN never PASS.


## GCR Continuation 361 — Serbia Library HS8 trade-pair audit (2026-12-02)
- SRB is in the immutable 63-country cohort. Reused C233 Serbia BOP source-boundary work; this is a distinct India bilateral trade overlay, with no BOP/IMF/cohort retry. Repository search found no prior Serbia trade-to-equity overlay acceptance.
- Library contains four FY2025-26 files. IMPORT Value/Quantity 217/217; all SERBIA; 217 common codes, zero duplicates, zero description mismatches; HS8 212/217 in both; five 7-digit source codes retained unchanged. Import pair alignment PASS; HS8 PARTIAL; provenance/vintage NOT_ACCEPTED.
- EXPORT Value/Quantity 990/997; 990 common codes, 7 quantity-only, zero value-only, zero duplicates, zero description mismatches among common codes; HS8 981/990 Value and 988/997 Quantity; nine 7-digit codes retained unchanged. Export pair PARTIAL / NOT_ACCEPTED.
- Provisional FY25-26 monthly USD Value-file totals (no portal receipt): India imports from Serbia USD47.067600m; exports USD103.293240m; combined USD150.360840m; derived surplus +USD56.225640m. Import top line rotating electric plant parts USD28.669m (60.91%); export leads include compressor parts USD12.872m, turbojet parts USD9.153m and HS93069000 USD9.071m. Export Value-only lines remain descriptive due to 7 quantity-only codes.
- Source/filter receipt, mapping vintage, issuer-specific counterparty/materiality and synchronized NSE/sector/FX/commodity/VIX/final FPI-DII evidence absent. Serbia PARTIAL / NOT_RANKED; no 1–5 session edge or stock call. Report: docs/GCR_CONTINUATION361_SERBIA_LIBRARY_HS8_TRADE_PAIR_AUDIT_AND_63_COUNTRY_INVENTORY_DELTA_20261202.md; commit 68158437e6a225a0f4cd9dd434661d69fd7a5ba3.
- Peru remains a separate active blocker under C359; C353/C355 accepted QA reused. No fixed-cohort/BOP/production/workflow/selector/ranking/invariant change; ₹0; UNKNOWN never PASS.


## GCR Continuation 362 — Nigeria Library HS8 trade-pair audit (2026-12-02)
- NGA is in the immutable 63-country cohort. Reused C202 Nigeria national-BOP comparison; this is a distinct bilateral merchandise overlay. Repository search found no prior Nigeria trade-to-equity HS8 overlay acceptance.
- Library four-file FY25-26 set inspected. IMPORT Value/Quantity 373/373; all NIGERIA; 373 common codes, zero duplicates/description mismatches; HS8 357/373; 16 non8 retained unchanged. EXPORT Value/Quantity 996/996; 996 common codes, zero duplicates/description mismatches; HS8 954/996; 42 non8 retained unchanged. Both pair alignments PASS; HS8 PARTIAL; provenance/vintage NOT_ACCEPTED.
- Provisional FY25-26 USD Value-file totals (no portal receipt): India imports from Nigeria USD5,895.840m; exports USD541.144m; combined USD6,436.984m; derived deficit USD5,354.696m. Import leaders: crude petroleum USD4,089.135m (69.36%), LNG USD1,190.607m (20.19%), cashew nuts USD261.065m (4.43%), fertilizer-grade urea USD163.796m (2.78%). Export leads: three-wheelers USD128.947m (23.83%), specified antimalarial medicines USD32.749m (6.05%), synthetic-fibre dresses USD17.473m (3.23%), ferro-silico-manganese USD15.555m (2.87%).
- Energy imports dominate: crude + LNG approximately 89.55% of Nigeria import Value-file total. Product-to-sector channels documented, but no issuer-specific Nigeria shipment/counterparty/materiality, source/filter receipt, mapping-vintage or synchronized NSE/FX/commodity/VIX/final FPI-DII evidence. Nigeria PARTIAL / NOT_RANKED; no 1–5 session edge or stock call.
- Report: docs/GCR_CONTINUATION362_NIGERIA_LIBRARY_HS8_TRADE_PAIR_AUDIT_AND_63_COUNTRY_PRODUCT_PRIORITY_20261202.md; commit 2a8a76afead63e83f72a24e3c64243d9a0f203eb.
- Peru remains a separate active blocker under C359; C353/C355 PASS reused. No cohort/BOP/production/workflow/selector/ranking/invariant change; ₹0; UNKNOWN never PASS.


## GCR Continuation 363 — Peru FY2025-26 V3 mapping and Hindalco country-origin bridge (2026-12-02)
- Mandatory preflight re-read current Ledger, Priority Queue, Historical Task Registry, immutable fixed-63 cohort and C359/C356/C355/C353/C358. Peru remains the active in-cohort blocker; no country switch. Cohort remains 63 unique codes; no BOP or cohort change.
- New Library evidence after C359: V2 mapped Import/Export, V2 QA and Peru India Market Impact Matrix. Full raw FY25-26 annual pair QA: Import 154/154 and Export 2,646/2,646; exact row sequence and Sr.No/HSCode/description/country keys; all PERU; zero duplicate codes. USD totals Import 8,870,464,667; Export 1,149,132,060.
- V2 defect found: leading-zero restorations were recorded in QA but not propagated into the mapping join; 14 Import and 23 Export mapped rows had blank commodity groups. V2 outputs not accepted as final; originals left untouched.
- Corrected V3 joins on explicit Normalized HS8. Import mapping joins 154/154; 14 verified leading-zero restorations; 0 unresolved. Import exceptions: 17 description mismatches, 1 unit mismatch, 1 mapping unit missing. Export joins 2,645/2,646; 22 verified leading-zero restorations; one unresolved 7-digit 3049900. Export exceptions: 265 description mismatches, 28 unit mismatches, 3 mapping-unit-missing. Both remain PARTIAL_PASS; no silent correction or unit conversion.
- V3 workbook SHA-256 c1ea952c0e064d28b4e0994e20aac7cab4ba40b4ac3a099a2ef775850ad5d86d; saved Library /Peru/QA/PERU_FY2025-26_GCR_HS8_MAPPED_V3_AND_ISSUER_BRIDGE.xlsx; Library file id file_000000007b088211967ca21795cb59ac. Workbook contains normalized mapped rows, QA, exception tabs, Top50 import/export and issuer bridge.
- FY25-26 import basket: unwrought gold HS71081290 USD7,920.946m (89.30%); copper ores HS26030000 USD720.593m (8.12%); tin primary forms USD64.784m (0.73%). Gold+copper=97.42% of Peru-origin import value. Exports led by passenger cars 1000-1500cc USD125.396m (10.91%), motorcycles 75-250cc USD69.731m (6.07%), grey cotton yarn USD66.859m (5.82%), three-wheelers USD59.761m (5.20%), cotton yarn USD51.657m (4.50%), coir pith USD48.192m (4.19%), and other medicaments USD43.041m (3.75%).
- New official issuer-origin evidence: Hindalco Copper Business Supply Chain Due Diligence Report (1-Aug-2024 to 30-Sep-2025) explicitly lists Peru among copper sourcing countries; scope covers Dahej Copper Unit and upstream copper concentrate/cathode suppliers. This verifies country-origin link, but not Peru-specific tonnage, supplier, purchase value, share, HS8 customs match or earnings materiality. Hindalco = COUNTRY_ORIGIN_VERIFIED / MATERIALITY_UNKNOWN. Adani Kutch Copper 0.5 MTPA capacity verified but Peru sourcing not; HCL sector benchmark only. Gold-sector watch names remain unverified for Peru sourcing.
- WITS/UN Comtrade CY2025 HS260300 India imports from Peru USD668.599m / 230.612m kg; 12.70% value and 16.06% quantity share of India's HS260300 imports. Calendar-year HS6 benchmark not mixed with FY25-26 HS8 figures. DGCIS TIA says current data uses 2026-27 mapping; FY25-26 map is not assumed valid for FY26-27.
- FY25-26 extraction receipt/filter timestamp remains absent; FY26-27 effective mapping bytes/bridge absent; FY25-26 March Export and full 12-month monthly Import Value+Quantity absent. FY26-27 remains Apr-Sep only, C353 pair QA reused. Issuer materiality and synchronized NSE/sector/FX/commodity/VIX/final FPI-DII remain UNKNOWN; no country score, stock signal or 1-5 session edge.
- Detailed report: docs/GCR_CONTINUATION363_PERU_FY2025_26_MAPPING_V3_NORMALIZATION_FIX_AND_HINDALCO_ISSUER_BRIDGE_20261202.md; commit f4c504e63cb813b2a082fdb14092a1c6e232d65c.
- Next queue remains Peru: FY26-27 official effective mapping proof/bytes; FY25-26 missing monthly payloads and official filter receipts; issuer materiality only from permitted official disclosures; synchronized market panel only after issuer link. ₹0; fixed 63 cohort and all production invariants unchanged; UNKNOWN never PASS.


## GCR Continuation 364 — Peru issuer evidence correction and India–Peru FTA catalyst status (2026-12-02)
- Mandatory preflight re-read current Ledger, Priority Queue, Historical Task Registry, fixed-63 cohort and C363; Peru remains active queue dependency. No PASS raw pair QA repeated; C353/C363 reused. Fixed cohort 63 unique; no membership change.
- Corrected C363 issuer bridge: Hindalco official Copper Business Due Diligence Report (Aug-2024–Sep-2025) covers Dahej and upstream concentrate/cathode suppliers and explicitly lists Peru as a sourcing country. Company-primary country-origin verified; supplier/tonnage/spend/share/customs HS8/earnings materiality remain undisclosed.
- Adani/Kutch Copper: Reuters 01-Mar-2024 reports planned concentrate sourcing agreements with miners/traders in Peru, Chile and Australia; Reuters 05-Dec-2025 reports Adani and Hindalco at early-stage Peru copper investment exploration. These are reported plans, not proof of actual Peru shipment or executed contract. Status revised from "sector-capacity watch only" to "REPORTED PROCUREMENT PLAN / INVESTMENT EXPLORATION; EXECUTION UNKNOWN".
- Hindalco additional lead: Reuters 11-May-2026 attributes to Peru's ambassador that Hindalco was looking to buy copper and trying to negotiate; company did not immediately respond. Status REPORTED NEGOTIATION, not executed/quantified.
- Hindustan Copper remains sector benchmark only; no Peru-origin sourcing link established.
- India–Peru FTA: official PIB confirms 9th negotiation round 03–05 Nov 2025 including critical minerals. Government answer 06-Feb-2026 still lists FTA under negotiation. Commerce Minister statement reported 04-Jul-2026 says unlikely soon due to market-access concerns. Latest located Reuters update 11-Sep-2026 says Peru awaited India's response to a counterproposal and hoped to sign in 2027. Status NEGOTIATION / COUNTERPROPOSAL PENDING; NOT SIGNED / NOT IMPLEMENTED; no tariff benefit booked.
- No 1–5 session signal or country ranking; actual company volumes and market transmission remain UNKNOWN. Peru mapping/monthly-source blockers unchanged. ₹0; fixed cohort and all production invariants unchanged.
- Detailed report: docs/GCR_CONTINUATION364_PERU_ISSUER_EVIDENCE_CORRECTION_AND_FTA_CATALYST_STATUS_20261202.md; commit 0eb8ad51bba47702cb5fb33ba0f54e3de7f2619e.

## Continuation 365 — PER Peru CY2024/CY2025 HS260300 share route fingerprint (2026-12-02)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| PER Peru | WITS / UN Comtrade, India reporter, HS 260300, CY2024 and CY2025, Import, partner Peru vs ALL; Peru reporter CY2025 Export cross-check | C365 report docs/GCR_CONTINUATION365_PERU_COPPER_IMPORT_SHARE_CY2024_CY2025_20261202.md | National origin-share comparison completed; CY2025 Peru share 12.70% value / 16.06% quantity; Peru reporter discrepancy retained | CLOSED for same CY HS6 comparison; do not mix with FY HS8 or repeat unchanged comparison | New official revision, new year, or source-side reconciliation evidence |

## Continuation 366 — PER Peru DGCIS FY2026-27 mapping-vintage route fingerprint (2026-12-02)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| PER Peru | Department of Commerce TIA /public/de DGCIS Mapping Files; DGCI&S official home; TRADESTAT; DGFT Schedule-I/II notifications | C366 report docs/GCR_CONTINUATION366_DGCIS_2026_27_MAPPING_VINTAGE_GATE_AND_DATA_AVAILABILITY_20261202.md | TIA states current classification uses 2026-27 mapping; visible download list through 2025-26 only; mapping bytes/effective statement not captured; FY26-27 remains NOT_ACCEPTED / UNKNOWN | CLOSED for identical public-page inspection and policy-notification-as-statistical-mapping substitution | Official 2026-27 QE/PC mapping bytes or verifiable user-side official export with vintage/effective date; do not repeat same page inspection absent changed content |
- C365/C366 report read-back verification: C365 blob SHA-1 315127a108a0ec7b7ce8d27a07217a5343398422; C366 blob SHA-1 807a403f38966f6df901b79b17620b333cc3eeee.
- The next Peru task remains gated by new evidence: official mapping-vintage bytes/receipt, missing FY25-26 monthly files, and issuer executed shipment/contract materiality. Do not rerun accepted C353/C363/C365/C366 routes without the stated reopen trigger. Fixed cohort remains 63; UNKNOWN is neither PASS nor FAIL.

## Continuation 367 — PER Peru FY26-27 source metadata / monthly bridge / issuer update (2026-12-02)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| PER Peru | Library raw four-file Apr-Sep FY2026-27 Value/Quantity workbooks; TIA /public/de; DGCI&S; TRADESTAT MEIDB/FTSPCC; Adani/Hindalco issuer disclosures | C353 exact pair PASS and four raw SHA-256s; C366 mapping-vintage gate; C367 report docs/GCR_CONTINUATION367_PERU_FY2026_27_SOURCE_METADATA_SIX_MONTH_VALUE_BRIDGE_AND_ISSUER_UPDATE_20261202.md | Same four hashes as C353; source filter receipt/extraction timestamp absent; six-month raw Value totals reproduce C353; mapping FY26-27 NOT_ACCEPTED / UNKNOWN; issuer Peru materiality UNKNOWN | CLOSED for unchanged row-pair QA and six-month arithmetic; do not rerun C353. C367 source metadata check complete; no provenance PASS | New official TIA receipt/filter/export record, official 2026-27 QE/PC mapping bytes/effective-vintage proof, new missing FY25-26 monthly payloads, or official Peru-origin issuer contract/shipment evidence |
- C367 report commit 20a2732e5346d2c1f5d7e262e0d6f4010e481ad2. C353 hashes remain the four source hashes recorded in C353; C367 independently re-computed and matched them.
- Adani Attero domestic recycled-anode agreement is not Peru-origin and does not close the Peru issuer link. Chile Codelco supply is Chile-origin. Hindalco country-origin evidence does not establish Peru-specific volume/value/materiality. Fixed cohort remains 63; UNKNOWN neither PASS nor FAIL.


## Continuation 368 — PER Peru TIA user-side extraction route fingerprint (2026-12-02)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| PER Peru | TIA public Data Extraction FAQ/manual: FY, months, country Peru, Import/Export, HS8, Value/Volume, currency; Filter Parameter; manual CAPTCHA; Excel/CSV download; DGCIS public PC query separately | C368 report docs/GCR_CONTINUATION368_PERU_OFFICIAL_TIA_EXTRACTION_ROUTE_AND_MISSING_EVIDENCE_GATE_20261202.md | Extraction route documented; no new raw source bytes/receipt; FY26-27 mapping NOT_ACCEPTED / UNKNOWN; FY25-26 missing monthly files NOT_CAPTURED | CLOSED for same FAQ/manual route discovery; do not repeat absent changed portal instructions or new data | New official mapping bytes/effective-vintage proof, user-side extraction receipt/raw files, or issuer executed shipment evidence |
- C368 report commit c7273486172da1ab842db4b9c71e2b72758e16f4. No upstream data gate accepted as PASS. Fixed 63 cohort and production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 368A — PER Peru FY26-27 four-file Library locator correction (2026-12-02)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| PER Peru | Library exact files: PERU_IMPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx; PERU_IMPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx; PERU_EXPORT_HS8_VALUE_FY2026-27_Apr-Sep.xlsx; PERU_EXPORT_HS8_QUANTITY_FY2026-27_Apr-Sep.xlsx | C353 pair QA; C367 source hashes/value bridge; C368A targeted Library search | All four raw files present, Apr-Sep 2026 only; structural pair PASS reused; mapping vintage / extraction receipt remains UNKNOWN | CLOSED for unchanged file locator and pair QA; do not re-run | New source bytes/receipt, mismatch or changed monthly coverage |
- C368A corrects the earlier over-broad C368 statement that no raw source files were found. Files were already in Library. FY25-26 missing March Export and full-year Import Value+Quantity remain outstanding.


## Continuation 369 — PER Peru FY26-27 HS8 mapping-vintage gate (2026-12-02)
| Country | Authority / exact route fingerprint | Prior evidence | Last known status | Duplicate decision | Reopen only if |
|---|---|---|---|---|---|
| PER Peru | Four FY26-27 Apr-Sep raw workbooks compared against available 2025-26 QE/PC mapping; official TRADESTAT HS-code/unit change warning | C353/C367 pair QA; 2025-26 mapping workbook; C369 report | Raw pairs PASS; cross-vintage diagnostic PARTIAL_PASS (Import 124/126, Export 2,216/2,225); official FY26-27 mapping/effective-vintage NOT_ACCEPTED / UNKNOWN; TIA filter receipt UNKNOWN | CLOSED for unchanged raw-pair QA and FY25-26 mapping workbook inspection; no repeat | New official FY26-27 mapping bytes/effective-vintage evidence, TIA receipt, source discrepancy or changed data |
- 11 strict HS8 codes unmatched against the older map; do not normalize/pad/fuzzy-match. FY25-26 mapping is diagnostic only. Quantity units heterogeneous; no mixed-unit aggregation.
- C369 report docs/GCR_CONTINUATION369_PERU_FY2026_27_HS8_CROSS_VINTAGE_DIAGNOSTIC_AND_SOURCE_VINTAGE_GATE_20261202.md; commit ad3c49dad88de8f67e5d87fac227099b86de96d7. Fixed 63 cohort; UNKNOWN neither PASS nor FAIL.


## Continuation 372 — RV74 Part 3 fixed-63 product/issuer transmission initial batch (2026-12-03)
- Scope: cross-country India bilateral HS8 product comparison and Indian listed-sector transmission; separate from national BOP dual-leg validation.
- Preflight: current Ledger, Queue, Registry, fixed cohort, India trade-priority overlay and C360-C371 reviewed. Cohort = 63 rows / 63 unique codes; immutable source retained.
- Reuse: C353/C363 Peru pair QA, C355/C369 mapping diagnostics, C360 Uruguay import pair, C361 Serbia import pair, C362 Nigeria import/export pairs. No duplicate PASS execution.
- Library: 18 in-cohort country locations checked; 12 FY25-26 product profiles compiled; 45 manifest rows NOT_INVENTORIED. Detailed per-country status in `docs/evidence/trade_overlay/2026Q2_fixed63_hs8_trade_inventory_20261203.csv`.
- Report: `docs/GCR_CONTINUATION372_RESEARCH_VERIFICATION74_PART3_FIXED63_COUNTRY_PRODUCT_AND_ISSUER_TRANSMISSION_INITIAL_BATCH_20261203.md`; report commit `99c5d5bcfaf8aad5cf3d6285cb7cdccd8d4c9a27`; manifest commit `3c00e3c58db8ec8acaab946a1d9cbbcab713461e`.
- Status: initial batch complete; 63-country comparable matrix PARTIAL / NOT_CERTIFIED; no composite score/rank, no issuer materiality PASS beyond Peru/Hindalco country-origin-only, no synchronized market panel or stock signal.
- Next unfinished actions: resolve CHN/IDN/THA/VNM/PHL mismatches; inspect SAU/ZAF/NPL/LKA combined files; repair KAZ and search MYS aliases; inventory remaining 45 countries; capture source receipts/vintage; issuer and market gates thereafter. Fixed cohort, ₹0/free-source policy and all production invariants unchanged. UNKNOWN is neither PASS nor FAIL.

- Report correction read-back commit `99c5d5bcfaf8aad5cf3d6285cb7cdccd8d4c9a27` supersedes initial report commit `058dbe79d4374b2517b5a9330e9d0c58392fbc43`: five raw 7-digit codes are preserved exactly without leading-zero padding; no metric or acceptance status changed.


## Continuation 373 — Part 4 five-country raw HS8 exception audit (2026-12-03)
- Scope: CHN/IDN/THA/VNM/PHL FY25-26 raw Import/Export Value/Quantity four-file pairs. Re-read current Ledger, Queue, Registry, C372 and 63-row manifest. Reused all prior PASS work.
- Strict exact code-set QA: Quantity-only counts CHN 296/184, IDN 121/166, THA 361/322, VNM 321/326, PHL 3/141. Total 2,241. Zero duplicate keyed codes; no shared-code description mismatch in CHN/IDN/THA/VNM; one PHL Import mismatch HS 35069999; PHL Import quantity-only 84162000/12071090/33069000; one blank HS-code raw row in PHL Export Value. Further blank descriptions/units and country labels are in exception register.
- PHL validated import quantity workbook is byte-identical to original; duplicate file alias. No source receipt, extraction timestamp or mapping-vintage evidence captured.
- Exception register commit `4a2397adbb59091f7b61e4ad1f190a689f4d0902`; fixed-63 manifest update commit `f821c2322815b20ed9f35b56f96ba5774b130624`; report C373 commit `35e109681f833fb2be6f7da2e3db658c1821f159`.
- Pair gates remain FAIL/PARTIAL/NOT_ACCEPTED; this is an audit, not a PASS. Next unfinished tasks: source receipts/new official extracts, SAU/ZAF/NPL/LKA combined files, KAZ, MYS, remaining cohort. No cohort/production change; ₹0; UNKNOWN never PASS.


## Continuation 375 — Malaysia and Kazakhstan Library alias/duplicate audit (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| MYS Malaysia | Four FY25-26 Import/Export Value/Quantity workbooks found by semantic Library search; exact code joins and strict-HS8 filter | Import 3,224/3,224 matched, Export 5,475/5,475 matched; zero unmatched/duplicate/description/country mismatches; non-8-digit 24/283; pair PASS, HS8 PARTIAL; provenance/vintage UNKNOWN | CLOSED for current four-file pair QA; do not rerun unchanged workbook pair audit | New raw files, official TIA filter/export receipts, mapping-vintage proof, source mismatch, or issuer executed shipment evidence |
| KAZ Kazakhstan | Country folder contains two Import Quantity files and Export Value/Quantity; no Import Value located | Import Quantity files cell-content identical 113x17 but raw-byte hashes differ; Import Value remains missing | CLOSED for unchanged cell comparison; do not rerun; files are not independent content evidence | New distinct Import Value file/official source route or changed raw file |
- Malaysia report docs/GCR_CONTINUATION375_RESEARCH_VERIFICATION75_PART2_MALAYSIA_KAZAKHSTAN_TRADE_PAIR_AUDIT_20261203.md; commit bc23cadfefa72576a453005b027e3b624591b4fb. Fixed-63 manifest commit 9db3c830eba961c5ba2e47ad1365e6b3b8a20d1c.


## Continuation 376 — Poland Library four-file pairing gate (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| POL Poland | Four FY25-26 Import/Export Value/Quantity workbooks | Import 1,938/1,938; Export 3,451/3,451; zero unmatched/duplicate/description/country mismatches; non-8-digit 32/109; Quantity files each have one blank Unit Name; pair PASS, strict HS8 PARTIAL; provenance/vintage UNKNOWN | CLOSED for current unchanged four-file pair QA | New raw file version, source receipt/filter proof, mapping vintage, or discovered source mismatch |
- Report docs/GCR_CONTINUATION376_RESEARCH_VERIFICATION75_PART3_POLAND_FOUR_FILE_HS8_PAIR_AND_PRODUCT_AUDIT_20261203.md commit 3c4a84c47d08976c5a9ed2108db43a5e4d0bef40; manifest commit ff5a14b14209e5e86592d64f12fa57824e7f1108.


## Continuation 377 — ARG Argentina fixed-63 trade inventory gate (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| ARG Argentina | Four FY25-26 Import/Export Value/Quantity Library workbooks; exact HS string joins | Import 300/300; Export 2,482/2,482; zero unmatched/duplicates/description/country mismatches; non-8-digit 17/40; pair PASS, strict HS8 PARTIAL; source receipt/vintage UNKNOWN; issuer materiality NOT_ESTABLISHED | CLOSED for current unchanged four-file pair QA | New raw file version, official TIA filter/export receipt, mapping vintage proof, source mismatch or issuer executed shipment/contract evidence |
- Report `docs/GCR_CONTINUATION377_RESEARCH_VERIFICATION75_PART4_ARGENTINA_FOUR_FILE_HS8_PAIR_AND_PRODUCT_AUDIT_20261203.md`. Continue remaining NOT_INVENTORIED cohort rows; do not infer country absence from missing file hits.


## Continuation 378 — MEX Mexico fixed-63 trade inventory gate (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| MEX Mexico | Four FY25-26 Import/Export Value/Quantity Library Data workbooks; exact HS string joins | Import 1,283/1,283; Export 3,671/3,671; zero unmatched/duplicates/blank-HS/shared-description/country-label mismatches; non-8-digit 6/65; Export HS 29143950 blank description; Export Quantity HS 68021000 blank Unit Name; pair PASS, strict HS8 PARTIAL; source receipt/vintage UNKNOWN; issuer materiality NOT_ESTABLISHED | CLOSED for unchanged current four-file pair QA | New raw file version, official filter/export receipt, mapping-vintage proof, source mismatch or issuer executed shipment/contract evidence |
- Report `docs/GCR_CONTINUATION378_RESEARCH_VERIFICATION75_PART5_MEXICO_FOUR_FILE_HS8_PAIR_AND_PRODUCT_AUDIT_20261203.md`. Continue remaining NOT_INVENTORIED rows.


## Continuation 379 — HUN Hungary fixed-63 trade inventory gate (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| HUN Hungary | Four FY25-26 Import/Export Value/Quantity Library Data workbooks; exact HS string joins | Import 972/972; Export 1,614/1,614; zero unmatched/duplicates/blank-HS/shared-description/country-label mismatches; non-8-digit 5/17; one Import Quantity blank description; no blank units; pair PASS, strict HS8 PARTIAL; source receipt/vintage UNKNOWN; issuer materiality NOT_ESTABLISHED | CLOSED for unchanged current four-file pair QA | New raw file version, official filter/export receipt, mapping-vintage proof, source mismatch or issuer executed shipment/contract evidence |
- Report `docs/GCR_CONTINUATION379_RESEARCH_VERIFICATION75_PART6_HUNGARY_FOUR_FILE_HS8_PAIR_AND_PRODUCT_AUDIT_20261203.md`. Continue remaining NOT_INVENTORIED rows.


## Continuation 380 — ARM Armenia fixed-63 trade inventory gate (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| ARM Armenia | Four FY25-26 Library Data workbooks; exact HS string joins | Import 36/36; Export 939/939; zero unmatched/duplicates/description/country mismatches; non-8-digit 2/35; Export Quantity 2 blank Unit Name; pair PASS, strict HS8 PARTIAL; source receipt/vintage UNKNOWN; BEL country-level export link only, no HS8 issuer attribution | CLOSED for unchanged current four-file pair QA | New raw file version, official TIA/DGCIS filter/export receipt, extraction timestamp/effective mapping vintage, source mismatch, or issuer-specific executed shipment/contract/product allocation evidence |
- Report `docs/GCR_CONTINUATION380_RESEARCH_VERIFICATION76_PART2_ARMENIA_FOUR_FILE_HS8_PAIR_AND_PRODUCT_ISSUER_GATE_20261203.md`; manifest updated. Continue next NOT_INVENTORIED fixed-cohort row; no rank/composite/stock signal.


## Continuation 381 — AZE Azerbaijan fixed-63 trade inventory gate (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| AZE Azerbaijan | Four FY25-26 Library Data workbooks; exact HS string joins | Import 48/48; Export 842/842; zero unmatched/duplicates/description/country mismatches; non-8-digit 1/35; blank Unit Name 1/2; pair PASS, strict HS8 PARTIAL; workbook USD totals Import 1.844m / Export 67.705m; Embassy 2025 calendar-year imports USD 175m mostly crude oil / exports USD 226m, creating material coverage warning; ONGC country-level OVL asset exposure verified, HS8 issuer link not established | CLOSED for unchanged pair QA; COVERAGE_EXCEPTION_OPEN | New raw file version, official TIA/DGCIS filter/export receipt, extraction timestamp/effective mapping vintage, crude-oil/full-period reconciliation, or issuer-specific executed shipment/contract/product allocation evidence |
- Report `docs/GCR_CONTINUATION381_RESEARCH_VERIFICATION76_PART2_AZERBAIJAN_FOUR_FILE_HS8_PAIR_AND_COUNTRY_ISSUER_GATE_20261203.md`; manifest updated. Continue next NOT_INVENTORIED row; no rank/composite/stock signal.


## Continuation 382 — ECU Ecuador fixed-63 trade inventory gate (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| ECU Ecuador | Four FY25-26 Library Data workbooks; exact HS string joins | Import 108/108; Export 1,976/1,976; zero unmatched/duplicates/description/country mismatches; non-8-digit 6/21; blank Unit Name 0/2; pair PASS, strict HS8 PARTIAL; workbook USD totals Import 126.738m / Export 447.421m; MEA FY24-25 bilateral USD668.53m and crude oil >50% of trade in last two FYs, no crude leader in workbook; country-level company presence known, HS8 attribution not established | CLOSED for unchanged pair QA; COVERAGE_EXCEPTION_OPEN | New raw file version, official TIA/DGCIS filter/export receipt, extraction timestamp/effective mapping vintage, crude-oil/full-period reconciliation, or issuer-specific executed shipment/contract/product allocation evidence |
- Report `docs/GCR_CONTINUATION382_RESEARCH_VERIFICATION76_PART2_ECUADOR_FOUR_FILE_HS8_PAIR_AND_ISSUER_GATE_20261203.md`; manifest updated. Continue next NOT_INVENTORIED row; no rank/composite/stock signal.


## Continuation 383 — CRI Costa Rica fixed-63 trade inventory gate (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| CRI Costa Rica | Four FY25-26 Library Data workbooks; exact HS string joins | Import 136/136; Export 1,364/1,364; zero unmatched/duplicates/description/country mismatches; non-8-digit 1/23; blank Unit Name 0/2; pair PASS, strict HS8 PARTIAL; workbook totals USD391.496m, aligned with PIB rounded FY25-26 bilateral USD391m; MEA country-presence companies named, HS8 issuer link not established | CLOSED for unchanged pair QA | New raw file version, official TIA/DGCIS filter/export receipt, extraction timestamp/effective mapping vintage, source mismatch, or issuer-specific executed shipment/contract/product allocation evidence |
- Report `docs/GCR_CONTINUATION383_RESEARCH_VERIFICATION76_PART2_COSTA_RICA_FOUR_FILE_HS8_PAIR_AND_ISSUER_GATE_20261203.md`; manifest updated. Continue next NOT_INVENTORIED row; no rank/composite/stock signal.


## Continuation 384 — GEO Georgia fixed-63 trade inventory gate (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| GEO Georgia | Four FY25-26 Library Data workbooks; exact HS string joins | Import 92/92; Export 1,658/1,658; zero unmatched/duplicates/description/country mismatches; strict non8 2/85; blank descriptions/units 0/0; pair PASS, strict HS8 PARTIAL; workbook total USD432.200m close to MEA relayed FY25-26 USD432.21m; export non8 USD79.844m incl seven-digit frozen bovine meat USD70.224m; KEC country-level project verified, HS8 issuer mapping not established | CLOSED for unchanged pair QA | New raw version, official TIA/DGCIS filter/export receipt, extraction timestamp/effective mapping vintage, 7-digit HS official correction, or issuer-specific executed shipment/contract/product allocation evidence |
- Report `docs/GCR_CONTINUATION384_RESEARCH_VERIFICATION76_PART3_GEORGIA_FOUR_FILE_HS8_PAIR_PRODUCT_AND_ISSUER_GATE_20261203.md`; manifest updated. Continue next NOT_INVENTORIED row; no rank/composite/stock signal.


## Continuations 384–385 — GEO Georgia and BLR Belarus duplicate-prevention gates (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| GEO Georgia | Four FY25-26 Library workbooks | Import 92/92; Export 1,658/1,658; strict HS8 90/92 and 1,573/1,658; workbook total USD432.200m close to MEA 432.21m; non8 export USD79.844m incl 7-digit frozen meat USD70.224m; KEC country project only | CLOSED unchanged pair QA | New raw version, source filter receipt/vintage, official correction of 7-digit code, or issuer-specific shipment/contract/product disclosure |
| BLR Belarus | Four FY25-26 Library workbooks | Import 105/105; Export 765/765; strict HS8 105/105 and 750/765; workbook total USD124.017m matches Embassy/DoC 124.02m; non8 export USD12.461m incl 3049900 USD10.921m; BHEL historic Grodno project only | CLOSED unchanged pair QA | New raw version, source filter receipt/vintage, official classification correction, or issuer-specific shipment/contract/product disclosure |
- Reports C384 and C385; fixed-63 manifest updated. Continue next NOT_INVENTORIED row; no rank/composite/stock signal.


## Continuation 386 — GIN Guinea fixed-63 trade and issuer-product gate (2026-12-03)
| Country | Evidence | Result | Duplicate decision | Reopen only if |
|---|---|---|---|---|
| GIN Guinea | Four FY25-26 Library Data workbooks; exact HS string joins | Import 30/30; Export 2,675/2,675; strict HS8 29/30 and 2,563/2,675; no unmatched/duplicates/description/country mismatch; totals USD2,414.012m match Embassy/DoC 2,414.01m; non8 import 8013100 cashew USD138.529m, non8 export USD9.520m; Ashapura Minechem listed Guinea bauxite operations verified but India-bound shipment not established | CLOSED unchanged pair QA | New raw version, official filter/vintage receipt, official HS correction for cashew code, Ashapura destination/bill-of-entry/customer evidence, or gold importer identity evidence |
- Report C386 `docs/GCR_CONTINUATION386_RESEARCH_VERIFICATION76_PART3_GUINEA_FOUR_FILE_HS8_PAIR_AND_LISTED_ISSUER_PRODUCT_GATE_20261203.md`; manifest updated. Continue next NOT_INVENTORIED row; no country rank/composite/stock signal.


## Continuation 387 — MNG trade-overlay route fingerprint (2026-12-03)
| Country | Evidence / exact file set | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| MNG Mongolia | Four Library files: MONGOLIA_IMPORT_HS8_VALUE.xlsx + MONGOLIA_IMPORT_HS8_QUANTITY.xlsx; MONGOLIA_EXPORT_HS8_VALUE.xlsx + MONGOLIA_EXPORT_HS8_QUANTITY.xlsx; FY2025-26 label; raw SHA-256 recorded in C387 report | Pairing PASS (10/10 import; 476/476 export); strict HS8 import 10/10 PASS, export 464/476 PARTIAL; import monthly coverage PARTIAL (April absent, 10 rows); provenance/vintage UNKNOWN; exact listed issuer-HS8 link NOT_ESTABLISHED | Reuse accepted pair QA; do not repeat unchanged file matching. Reopen only on a new import workbook with missing April/full scope, official filter receipt/query parameters, extract timestamp, HS mapping vintage, or transaction-level exporter/consignee/contract evidence. Keep seven-digit strings unchanged. |
- Separate national BOP MNG route history C179–C235 remains PARTIAL/BLOCKED; no repeat of known inaccessible PxWeb/API URLs through the same reader. Trade overlay does not close BOP portfolio-flow validation.


## Continuations 388–389 — fixed-63 country trade route fingerprint (2026-12-03)
| Country | Evidence / file set | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| AGO Angola | Exact-name/semantic Library searches; recursive inspection of /DGCIS Trade Data, /Trade Data, /Trade_Data, /TradeData; no Angola country folder/file in inspected roots | PATH_CHECKED; not proof of absence/no trade | Reopen on new Angola country folder/files, official extract receipt or distinct Library path; do not use proxies |
| ALB Albania | Four CSVs under /Trade Data/ALBANIA: PAIR_B import value/volume (13 rows); PAIR_A export value/volume (701 rows) | Pair PASS 13/13 and 701/701; strict HS8 PASS both directions; 2 blank export units; export rounded-line USD26k residual; source filter/timestamp/HS vintage UNKNOWN; exact listed issuer-HS8 NOT_ESTABLISHED | Reuse unchanged pair QA. Reopen only on new raw file version, source receipt/filter, extract timestamp, mapping vintage, source-supported correction of blank units/rounding, or named issuer shipment/contract attribution |
- C388–C389 detail: docs/GCR_CONTINUATIONS388_389_RESEARCH_VERIFICATION76_PART5_ANGOLA_PATH_CHECK_ALBANIA_FOUR_FILE_HS8_ISSUER_GATE_20261203.md.


## Continuations 390–393 — fixed-63 duplicate-prevention fingerprints (2026-12-03)
| Country | Evidence / file set | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| BDI Burundi | Semantic search and recursive checks of four trade roots; no country folder/files surfaced | PATH_CHECKED; not proof of no trade | Reopen on new country folder/files or distinct official export/receipt |
| BIH Bosnia and Herzegovina | Semantic search and recursive checks of four trade roots; no country folder/files surfaced | PATH_CHECKED; not proof of no trade | Reopen on new country folder/files or distinct official export/receipt |
| BLZ Belize | Two workbooks under /Trade_Data/BELIZE, each VALUE and QUANTITY tabs; import 13 rows, export 484 rows | Pair PASS; strict HS8 import 13/13, export 478/484 PARTIAL; one blank export unit; source vintage UNKNOWN; calendar-year official comparison not FY reconciliation | Reuse unchanged pair QA. Reopen on new raw version, source filter/receipt, extract timestamp/mapping vintage, official HS correction or unit evidence |
| BOL Bolivia | Four FY25-26 workbooks under /Trade_Data/BOLIVIA; import 46 rows, export 812 rows | Pair PASS; strict HS8 import 46/46, export 798/812 PARTIAL; 14 non8 export strings, two blank units; aggregate totals match rounded country brief; exact issuer-HS8 NOT_ESTABLISHED | Reuse unchanged pair QA. Reopen on new raw version, source filter/receipt, extract timestamp/mapping vintage, source-supported HS/unit corrections or named issuer shipment/contract evidence |
- Detail report docs/GCR_CONTINUATIONS390_393_RESEARCH_VERIFICATION76_PART5_BURUNDI_BOSNIA_PATH_CHECK_BELIZE_BOLIVIA_TRADE_AUDIT_20261203.md.


## Continuation 394 — COL merchandise trade-overlay fingerprint (2026-12-03)
| Country | Evidence / file set | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| COL Colombia | Two files under /Trade Data/COLOMBIA; Import 230 rows, Export 2,852 rows; each has 12 monthly USD/INR and quantity columns merged per HS row; AUDIT tab records merged-row counts | In-row value/quantity alignment PASS; strict HS8 PASS both directions; blank units 1 import/3 export; rounded Embassy FY25-26 aggregate reconciliation PASS; source receipt/timestamp/mapping vintage UNKNOWN; Hero/Bajaj/TVS country-product links verified, exact HS8 shipment issuer allocation NOT_ESTABLISHED | Reuse unchanged row-alignment QA. Reopen only on new raw file version, source filter/receipt, extraction timestamp, mapping vintage, source-supported unit correction or named issuer shipment/contract attribution. Separate C248 BOP portfolio gate remains blocked; do not retry same 502/dashboard route. |
- Detail: docs/GCR_CONTINUATION394_RESEARCH_VERIFICATION76_PART5_COLOMBIA_TWO_WORKBOOK_HS8_TRADE_AND_ISSUER_GATE_20261203.md.

## Continuations 395–398 — fixed-63 duplicate-prevention fingerprints (2026-12-03)
| Country | Evidence | Result | Duplicate decision / reopen only if |
|---|---|---|---|
| CPV Cabo Verde | Exact-name/title and semantic searches; recursive inspection of four trade roots | PATH_CHECKED only; no country-specific files/folders surfaced | Reopen on new country files/folder/official receipt or distinct Library path |
| DOM Dominican Republic | Same bounded Library search/path check | PATH_CHECKED only; no country-specific files/folders surfaced | Reopen on new country files/folder/official receipt or distinct Library path |
| GMB Gambia | Same bounded Library search/path check | PATH_CHECKED only; no country-specific files/folders surfaced | Reopen on new country files/folder/official receipt or distinct Library path |
| HND Honduras | Same bounded Library search/path check | PATH_CHECKED only; no country-specific files/folders surfaced | Reopen on new country files/folder/official receipt or distinct Library path |
- Detail: docs/GCR_CONTINUATIONS395_398_RESEARCH_VERIFICATION76_PART5_CPV_DOM_GMB_HND_BOUNDED_LIBRARY_PATH_CHECKS_20261203.md. Do not infer zero trade or treat PATH_CHECKED as FULL_PASS.
## Continuations 399–402 — fixed-63 duplicate-prevention fingerprints (2026-12-03)
| Country | Evidence | Result | Reopen only if |
|---|---|---|---|
| IND India | Exact-name/title/semantic search; /India and /INDIA absent; /India-Afghanistan Trade Data empty | PATH_CHECKED only | New country-specific HS8 files/folder/official receipt |
| KOS Kosovo | Exact-name/title/semantic search and root/folder checks | PATH_CHECKED only | New country-specific HS8 files/folder/official receipt |
| LAO Lao PDR | Search; unrelated generic workbook inspected and Country Name rows were Kazakhstan | PATH_CHECKED only | New Lao PDR country-specific files/folder/official receipt |
| LSO Lesotho | Exact-name/title/semantic search and root/folder checks | PATH_CHECKED only | New country-specific HS8 files/folder/official receipt |
- Detail report docs/GCR_CONTINUATIONS399_402_RESEARCH_VERIFICATION76_PART5_IND_KOS_LAO_LSO_BOUNDED_LIBRARY_PATH_CHECKS_20261203.md; do not infer zero trade or use unrelated files.
## Continuation 403 — MAR Morocco duplicate-prevention fingerprint (2026-12-03)
| Country | Evidence | Result | Reopen only if |
|---|---|---|---|
| MAR Morocco | MOROCCO_IMPORT_HS8.xlsx (VALUE/QUANTITY/AUDIT) and MOROCCO_EXPORT_HS8.xlsx (VALUE/QUANTITY/AUDIT); raw SHA-256 in C403 report | Pair PASS (320/320; 2,566/2,566); strict HS8 partial (308/320; 2,513/2,566); unit blanks 1/2; provenance/vintage UNKNOWN; PPL product-country link verified but shipment allocation not established | Reopen on new workbook version, official source filter/receipt and mapping vintage, official code correction, or bill-of-entry/invoice/importer allocation |
- Detail docs/GCR_CONTINUATION403_RESEARCH_VERIFICATION76_PART5_MOROCCO_FOUR_TAB_HS8_AND_PARADEEP_ISSUER_GATE_20261203.md. Do not re-run unchanged pairing or allocate all Morocco phosphate imports to PPL.
## Continuations 404–406 — duplicate-prevention fingerprints (2026-12-03)
| Country | Evidence | Result | Reopen only if |
|---|---|---|---|
| MDA Moldova | Exact-name/title/semantic search; /MOLDOVA and /Moldova absent | PATH_CHECKED only | New country files/folder/official source receipt |
| MKD North Macedonia | Macedonia_IMPORT_HS8.xlsx and Macedonia_EXPORT_HS8.xlsx; VALUE/QUANTITY/AUDIT tabs | Pair PASS (79/79, 479/479); strict import 77/79 due two already-padded source codes; export 479/479; blank units 1/1; Mahindra product-country channel verified but shipment attribution not | New original unmodified import source rows, source filter receipt, HS vintage or bill-of-entry/exporter allocation |
| MNE Montenegro | Exact-name/title/semantic search; /MONTENEGRO and /Montenegro absent; unrelated Kazakhstan workbook rejected | PATH_CHECKED only | New country files/folder/official source receipt |
- Detail docs/GCR_CONTINUATIONS404_406_RESEARCH_VERIFICATION76_PART5_MOLDOVA_NORTH_MACEDONIA_MONTENEGRO_20261203.md. Do not rerun unchanged pair QA or accept padded import strings as source-native HS8.
## Continuation 407 — PAK Pakistan IR duplicate-prevention fingerprint (2026-12-03)
| Country | Evidence | Result | Reopen only if |
|---|---|---|---|
| PAK Pakistan IR | Four files IMPORT_VALUE_2025-26.xlsx, IMPORT_QUANTITY_2025-26.xlsx, EXPORT_VALUE_2025-26.xlsx, EXPORT_QUANTITY_2025-26.xlsx; hashes in C407 report | Import pair 4/4, export 460/460; strict import 4/4, export 455/460; legal import timing gate open; issuer shipment link not established | New source version, monthly import transaction dates, legal approval/exception evidence, source filter receipt, HS vintage or exporter/consignee identifiers |
- Detail docs/GCR_CONTINUATION407_RESEARCH_VERIFICATION76_PART5_PAKISTAN_IR_FOUR_FILE_HS8_POLICY_AND_ISSUER_GATE_20261203.md; no repeated unchanged QA and no inferred pharma issuer attribution.
## Continuation 408 — PAN Panama duplicate-prevention fingerprint (2026-12-03)
| Country | Evidence | Result | Reopen only if |
|---|---|---|---|
| PAN Panama Republic | Four generic-named workbooks; all rows country label PANAMA REPUBLIC; hashes in C408 report | Pair PASS (154/154; 1,900/1,900); strict HS8 import 154/154, export 1,825/1,900; unit blanks 1/2; source-vintage and shipment-origin/issuer link UNKNOWN | New source version, filter receipt, mapping vintage, shipment origin/consignee or exporter/invoice allocation |
- Detail docs/GCR_CONTINUATION408_RESEARCH_VERIFICATION76_PART5_PANAMA_FOUR_FILE_HS8_TRADE_AND_ISSUER_GATE_20261203.md; do not re-run unchanged pair QA or assign company flows without evidence.
## Continuation 409 — PRY Paraguay duplicate-prevention fingerprint (2026-12-03)
| Country | Evidence | Result | Reopen only if |
|---|---|---|---|
| PRY Paraguay | PARAGUAY_IMPORT_HS8.xlsx and PARAGUAY_EXPORT_HS8.xlsx; Value/Quantity/Combined/Validation tabs | Pair PASS 48/48 and 1,190/1,190; strict import 48/48, export 1,186/1,190; 4 non8; 2 blank export units; HS38089362 description conflict; UPL/M&M product-country channel only | New workbook/source correction for HS38089362, source receipt/HS vintage, exporter/invoice/consignee allocation |
- Detail docs/GCR_CONTINUATION409_RESEARCH_VERIFICATION76_PART5_PARAGUAY_TWO_WORKBOOK_FOUR_TAB_HS8_UPL_MAHINDRA_GATE_20261203.md. Do not rerun unchanged pairing or map HS38089362 to Pethidine/UPL without source correction.
## Continuation 410 — ROU Romania duplicate-prevention fingerprint (2026-12-03)
| Country | Evidence | Result | Reopen only if |
|---|---|---|---|
| ROU Romania | Four ROMANIA_IMPORT/EXPORT_HS8 value/quantity files; hashes in C410 report | Pair PASS 851/851 and 2,110/2,110; strict HS8 partial 848/851, 2,055/2,110; blank units 2/2; import total reconciles, export total conflict open; Gravita product-country lead only | New source version, DGCIS/TradeStat filter receipt and scope, official vintage, export reconciliation or importer/counterparty allocation |
- Detail docs/GCR_CONTINUATION410_RESEARCH_VERIFICATION76_PART5_ROMANIA_FOUR_FILE_HS8_AND_EXPORT_SCOPE_ISSUER_GATE_20261203.md; do not repeat unchanged pair QA or assign scrap imports to Gravita without transaction evidence.


## Continuation 411 — RWA Rwanda duplicate-prevention fingerprint (2026-12-03)
| Country | Evidence | Result | Reopen only if |
|---|---|---|---|
| RWA Rwanda | Exact-name/semantic Library search; one-level inspected roots /DGCIS Trade Data, /Trade Data, /Trade_Data, /TradeData; unrelated Kazakhstan/Uganda/Turks and Caicos sources rejected | PATH_CHECKED only; no Rwanda country-specific file set found in inspected paths; no inference of zero trade | New Rwanda-specific import/export HS8 files/folder, validated country-labelled generic workbook, official filter/export receipt, extract timestamp or HS mapping vintage |
- Report docs/GCR_CONTINUATION411_RESEARCH_VERIFICATION76_PART5_RWANDA_BOUNDED_LIBRARY_HS8_PATH_CHECK_20261203.md. Do not repeat unchanged bounded path search; next SLB.


## Continuation 412 — SLB trade-overlay route fingerprint (2026-12-03)
| Country | Evidence / route | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| SLB Solomon Islands | Exact-name/semantic Library searches for FY2025-26 HS8 import/export value/quantity; one-level inspected roots /DGCIS Trade Data, /Trade Data, /Trade_Data, /TradeData | PATH_CHECKED only; no country-specific trade file set in inspected roots; import/export pair and HS8 NOT_TESTED | Do not repeat unchanged searches/folder checks. Reopen only on a new Solomon Islands-specific file/folder, validated country-labelled generic extract, official source receipt, extract timestamp or HS mapping vintage. Prior BOP C99/C132/C232 is separate and not a trade-overlay pass. |
- Detail: docs/GCR_CONTINUATION412_RESEARCH_VERIFICATION76_PART5_SOLOMON_ISLANDS_BOUNDED_LIBRARY_HS8_TRADE_PATH_CHECK_20261203.md. Next: SLV.


## Continuation 390 — SLV El Salvador trade-overlay route fingerprint (2026-12-03)
| Country | Evidence / exact file set | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| SLV El Salvador | EL_SALVADOR_IMPORT_HS8_VALUE.xlsx + EL_SALVADOR_IMPORT_HS8_QUANTITY.xlsx (31 rows each); EL_SALVADOR_EXPORT_HS8_VALUE.xlsx + EL_SALVADOR_EXPORT_HS8_QUANTITY.xlsx (1,087 rows each); 12 monthly columns; raw SHA-256 recorded in C390 report | Pair PASS 31/31 and 1,087/1,087; strict HS8 Import 31/31 PASS, Export 1,077/1,087 PARTIAL; two whitespace-only export quantity units; workbook sums differ from Embassy FY25-26 DGCIS/DGFT totals; source vintage UNKNOWN; TVS country/product-sector presence verified but exact HS8 shipment NOT_ESTABLISHED | Reuse unchanged pair QA; reopen only for new raw version, official filter/query receipt, extract timestamp, effective HS vintage, source explanation for USD20.131m combined mismatch, official correction for 10 non8 strings, unit evidence, or named shipment/contract/customer attribution |
- Report C390: `docs/GCR_CONTINUATION390_RESEARCH_VERIFICATION76_PART5_EL_SALVADOR_FOUR_FILE_HS8_AND_LISTED_ISSUER_GATE_20261203.md`. Do not promote SLV to FULL_PASS or rank until open gates are resolved.


## Continuations 399–400 — duplicate-prevention fingerprints (2026-12-03)
| Country | Evidence / exact file set | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| SLB Solomon Islands | Semantic Library search plus recursive checks of /DGCIS Trade Data, /Trade Data, /Trade_Data, /TradeData | PATH_CHECKED only; not evidence of no trade | Reopen on a new Solomon Islands country file/folder, official source receipt or distinct Library path |
| SLV El Salvador | Four FY25-26 XLSX files: EL_SALVADOR_IMPORT_HS8_VALUE.xlsx, EL_SALVADOR_IMPORT_HS8_QUANTITY.xlsx, EL_SALVADOR_EXPORT_HS8_VALUE.xlsx, EL_SALVADOR_EXPORT_HS8_QUANTITY.xlsx | Import pair 31/31, Export 1,087/1,087; strict HS8 31/31 and 1,077/1,087; 2 blank export units; workbook vs Embassy aggregate mismatch; TVS/Bajaj country-product presence only; exact HS8 issuer attribution NOT_ESTABLISHED | Reuse unchanged pair QA. Reopen only on new raw file version, official filter/receipt, extraction timestamp/mapping vintage, reconciliation explaining the USD19.831m export and USD0.299m import differences, source-supported HS corrections/units, or named exporter/shipper contract evidence |
- Detail report: docs/GCR_CONTINUATIONS399_400_RESEARCH_VERIFICATION76_PART5_SOLOMON_ISLANDS_PATH_CHECK_EL_SALVADOR_FOUR_FILE_HS8_ISSUER_GATE_20261203.md.
## Continuation 413 — SLV El Salvador duplicate-prevention fingerprint (2026-12-03)
| Country | Evidence | Result | Reopen only if |
|---|---|---|---|
| SLV El Salvador | Four generic-root files verified all rows Country Name EL SALVADOR; hashes in C413 report | Import pair PASS 31/31; export pair PARTIAL 927 value/996 quantity (69 quantity-only); strict HS8 import 31/31, export 918/927; 9 non8; blank units 0/2; aggregate reconciliation open; TVS/Bajaj/Balaxi product-country channels only | New value file for 69 quantity-only codes, official DGCIS reconciliation, source receipt/HS vintage, exporter/invoice/consignee evidence |
- Detail docs/GCR_CONTINUATION413_RESEARCH_VERIFICATION76_PART5_EL_SALVADOR_FOUR_FILE_HS8_PAIR_COVERAGE_AND_ISSUER_GATE_20261203.md; do not impute values to 69 quantity-only codes or allocate to TVS/Bajaj/Balaxi without transaction evidence.


## Continuation 401 — TJK Tajikistan mixed-vintage route fingerprint (2026-12-03)
| Country | Evidence / exact file set | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| TJK Tajikistan | Four Library workbooks: TAJIKISTAN_IMPORT_HS8_Value_INR_USD.xlsx + TAJIKISTAN_IMPORT_HS8_Quantity.xlsx; TAJIKISTAN_EXPORT_HS8_Value_INR_USD.xlsx + TAJIKISTAN_EXPORT_HS8_Quantity.xlsx | Pair PASS 5/5 and 641/641; strict HS8 5/5 and 609/641; export 32 non8, 2 blank units; import period PARTIAL (only 4 FY25-26 month columns), export FY25-26 full 12 months; official rounded totals match only export aggregate with import coverage unresolved; exact listed issuer-HS8 NOT_ESTABLISHED | Reuse unchanged pair QA. Reopen only on complete 12-month FY25-26 import extract or official receipt proving omitted months, new raw file, source filter/timestamp/mapping vintage, official HS correction/unit source, or named exporter/consignee/contract evidence. |
- Detail report: docs/GCR_CONTINUATION401_RESEARCH_VERIFICATION76_PART5_TAJIKISTAN_FOUR_FILE_MIXED_VINTAGE_HS8_ISSUER_GATE_20261203.md.


## Continuation 414 — TJK Tajikistan trade-overlay duplicate-prevention fingerprint (2026-12-03)
| Country | Evidence / file set | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| TJK Tajikistan | TAJIKISTAN_IMPORT_HS8_Value_INR_USD.xlsx + TAJIKISTAN_IMPORT_HS8_Quantity.xlsx (5 rows each); TAJIKISTAN_EXPORT_HS8_Value_INR_USD.xlsx + TAJIKISTAN_EXPORT_HS8_Quantity.xlsx (641 rows each) | Pair PASS 5/5 and 641/641; strict HS8 import 5/5, export 609/641 PARTIAL; import period coverage only four FY25-26 months; export twelve FY25-26 months; 3 blank export descriptions, 2 whitespace-only export units; source vintage UNKNOWN; Ajanta Pharma historical sector link only, current HS8 shipment NOT_ESTABLISHED | Reuse unchanged pair QA. Reopen only on a complete FY25-26 import monthly extract, new raw file version, official source filter/receipt, extraction timestamp, mapping vintage, source-backed correction of 32 non8/3 blank descriptions/2 units, or named issuer shipment/contract attribution. Keep FY26-27 columns separate and do not pad non8 codes. |
- Detail report docs/GCR_CONTINUATION414_RESEARCH_VERIFICATION76_PART5_TAJIKISTAN_FOUR_FILE_HS8_PERIOD_AND_AJANTPHARM_GATE_20261203.md.


## C413-R1 — SLV raw-file row-coverage duplicate-prevention correction (2026-12-03)
| Country | Evidence / corrected status | Duplicate decision / reopen only if |
|---|---|---|
| SLV El Salvador | Exact same export value/quantity raw hashes; both 1,087 rows and exact ordered HS-string joins. Strict HS8 1,077/1,087 both; ten non8; two blank units. Export monthly sum USD184.421340m, import USD3.899354m; official FY25-26 benchmark mismatch remains OPEN. | Supersedes C413 927/996/69-quantity-only claim; do not rerun unchanged raw QA. Reopen only on new raw bytes, official DGCIS/TIA receipt/filter/extract timestamp/HS vintage, official correction of the aggregate mismatch, or transaction-level exporter/consignee shipment evidence. |
- C413-R1 correction report: docs/GCR_CONTINUATION413A_RESEARCH_VERIFICATION76_PART5_EL_SALVADOR_RAW_FILE_ROW_COVERAGE_CORRECTION_20261203.md.


## Continuation 415 — TZA Tanzania merchandise HS8 route fingerprint (2026-12-03)
| Country | Evidence / exact file set | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| TZA Tanzania | TANZANIA_REP_IMPORT_VALUE_INR_USD.xlsx + TANZANIA_REP_IMPORT_QUANTITY.xlsx (310 rows each); TANZANIA_REP_EXPORT_VALUE_INR_USD.xlsx + TANZANIA_REP_EXPORT_QUANTITY.xlsx (5,909 rows each); raw SHA-256 in C415 report; Country Name = TANZANIA REP | Pair PASS (310/310; 5,909/5,909); strict HS8 Import 270/310, Export 5,700/5,909 PARTIAL; 40/209 non8; 29 blank export descriptions; blank units 2 import / 3 export; FY25-26 12 months; combined USD9.022712bn matches HCI rounded USD9.02bn; source receipt/timestamp/HS vintage UNKNOWN; product-country channels TVS/Bajaj/M&M/Escorts/Hester verified but exact HS8 shipment NOT_ESTABLISHED | Reuse unchanged exact-pair QA. Reopen only on new raw file version, official filter/query receipt, extract timestamp, HS mapping vintage, source correction for non8/blank fields, or named importer/exporter/consignee shipment allocation. Do not repeat TZA C266 BOP net-only route. |
- Detail report: `docs/GCR_CONTINUATION415_RESEARCH_VERIFICATION76_PART5_TANZANIA_FOUR_FILE_HS8_COPPER_PETROLEUM_AND_ISSUER_GATE_20261203.md`.


## Continuation 418 — TZA Tanzania value-layer reopen fingerprint (2026-12-03)
| Country | New evidence / existing files | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| TZA Tanzania | C417 quantity files reused; new value files TANZANIA_REP_IMPORT_VALUE_INR_USD.xlsx (310 rows) and TANZANIA_REP_EXPORT_VALUE_INR_USD.xlsx (5,909 rows); all four raw hashes in C417/C418 reports | Pair PASS 310/310 import, 5,909/5,909 export; strict HS8 270/310 and 5,700/5,909; source annual totals align HCI rounded USD9.02bn; 29 blank export descriptions, blank units 2/3; provenance/vintage UNKNOWN; exact issuer-HS8 NOT_ESTABLISHED | Do not repeat C417 quantity-only audit or unchanged exact-pair QA. Reopen only on new raw version, official filter/receipt, extraction timestamp/mapping vintage, source-backed HS/unit/description correction, or named exporter/consignee/contract shipment evidence. National BOP C266/C119 remains separate PARTIAL. |
- Detail report docs/GCR_CONTINUATION418_RESEARCH_VERIFICATION76_PART5_TANZANIA_VALUE_LAYER_PAIRING_AND_HS8_ISSUER_GATE_20261203.md.
## Continuation 415 — TZA Tanzania duplicate-prevention fingerprint (2026-12-03)
| Country | Evidence | Result | Reopen only if |
|---|---|---|---|
| TZA Tanzania | Four generic-root files, all Country Name TANZANIA REP; hashes in C415 report | Pair PASS 310/310 and 5,909/5,909; strict HS8 partial 270/310, 5,700/5,909; non8 40/209; blank descriptions 29; blank units 2/3; aggregate FY25-26 reconciles; TVS/Bajaj/M&M channel only | New raw version, official filter receipt, HS vintage/correction, exporter/consignee/invoice or importer allocation |
- Detail docs/GCR_CONTINUATION415_RESEARCH_VERIFICATION76_PART5_TANZANIA_FOUR_FILE_HS8_AND_LISTED_ISSUER_CHANNEL_GATE_20261203.md. Do not rerun unchanged pair QA or assign petroleum/copper flows to a company without transaction evidence.

## Continuation 419 — UKR Ukraine partial trade-overlay fingerprint (2026-12-03)
| Country | Evidence / file set | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| UKR Ukraine | /Trade_Data/UKRAINE/IMPORT_HS8: UKRAINE_IMPORT_VALUE.xlsx only; /Trade_Data/UKRAINE/EXPORT_HS8: UKRAINE_EXPORT_VALUE.xlsx + UKRAINE_EXPORT_QUANTITY.xlsx. No import quantity companion. | Export exact pair PASS 1,474/1,474; import pair NOT_TESTED; strict HS8 import 354/364, export 1,393/1,474; FY25-26 value totals close HCI rounded figures; AWL Ukraine sunflower-oil source and Dr Reddy pharma country channel verified, exact shipment attribution NOT_ESTABLISHED | Reuse export pair QA; do not search/retest unchanged export pair. Reopen import pairing only on a country-specific import quantity file from the same FY2025-26 extraction; reopen other gates only on new raw version, official receipt/filter/timestamp/mapping vintage, source-backed corrections or named shipment/customer/contract evidence. |
- Detail report docs/GCR_CONTINUATION419_RESEARCH_VERIFICATION76_PART5_UKRAINE_THREE_FILE_PARTIAL_HS8_ISSUER_GATE_20261203.md.


## Continuation 419 — UKR issuer-product amendment / duplicate-prevention note (2026-12-03)
| Country | Additional official issuer evidence | Status / duplicate decision |
|---|---|---|
| UKR Ukraine | AWL Agri Business (NSE AWL) Investor Day 2026 explicitly lists Ukraine as a crude-sunflower-oil sourcing origin; Dr. Reddy's Laboratories (NSE DRREDDY) named by Embassy as a pharma representative-office channel. | Country/product sourcing relevance VERIFIED; AWL HS15121110 national USD780.094m line and Dr Reddy's HS30 export values are NOT attributed to either issuer. Reuse C419 pair QA; reopen only on import quantity file, new source receipt/vintage, or named importer/exporter shipment evidence. |
- C419 report amended at commit 4ca9ce861486bc8ebc6c0304dfc962d4a467fb8b. No unchanged QA rerun.


## Continuation 420 — UZB Uzbekistan duplicate-prevention fingerprint (2026-12-03)
| Country | Evidence / exact file set | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| UZB Uzbekistan | Four Library files: UZBEKISTAN_IMPORT_Value_INR_USD.xlsx, UZBEKISTAN_IMPORT_Quantity_QTY.xlsx, UZBEKISTAN_EXPORT_Value_INR_USD.xlsx, UZBEKISTAN_EXPORT_Quantity_QTY.xlsx; raw hashes and row counts in C420 report | Pair PASS 105/105 import, 2,154/2,154 export; strict HS8 94/105 and 2,095/2,154; non8 11/59; blank descriptions 1/12; blank units 1/2; rounded TradeStat cross-check; exact issuer-HS8 NOT_ESTABLISHED | Reuse unchanged pair QA. Reopen only on new raw version, source receipt/filter/timestamp/mapping vintage, source-backed HS/description/unit correction, or named exporter/consignee/contract shipment evidence |
- Detail report docs/GCR_CONTINUATION420_RESEARCH_VERIFICATION76_PART5_UZBEKISTAN_FOUR_FILE_HS8_ISSUER_GATE_20261203.md.


## Continuation 421 — WSM Samoa bounded Library trade path fingerprint (2026-12-03)
| Country | Evidence | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| WSM Samoa | Exact/semantic searches for Samoa/Western Samoa trade files; recursive checks of /DGCIS Trade Data, /Trade Data, /Trade_Data and /TradeData returned no country-specific trade workbook/folder | PATH_CHECKED only; no HS8 pairing or product/issuer gate possible | Do not rerun unchanged searches. Reopen only on a new Samoa/Western Samoa trade file/folder, official DGCIS receipt or source-vintage record. No proxy/mirror data. |
- Report docs/GCR_CONTINUATION421_RESEARCH_VERIFICATION76_PART5_SAMOA_PATH_CHECK_FIXED63_INVENTORY_CLOSEOUT_20261203.md.


## Continuation 421 — WSM Samoa final path-check fingerprint (2026-12-03)
| Country | Evidence / search scope | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| WSM Samoa | Country-specific semantic Library searches plus recursive inspection of /DGCIS Trade Data, /Trade Data, /Trade_Data, /TradeData; generic IMPORT_HS8.xlsx excluded as ZAMBIA | PATH_CHECKED only; no four-file pair, HS8 ranking or issuer attribution | Reopen only on a new Samoa-labelled country file/folder, distinct Library path or official source receipt. Do not use generic Zambia/other-country files. |
- Detail report docs/GCR_CONTINUATION421_RESEARCH_VERIFICATION76_PART5_SAMOA_PATH_CHECK_FIXED63_INVENTORY_CLOSEOUT_20261203.md.


## Continuation 421 — WSM Samoa trade-overlay route fingerprint / fixed-63 closeout (2026-12-03)
| Country | Evidence / route | Status | Duplicate decision / reopen only if |
|---|---|---|---|
| WSM Samoa | Samoa/Western Samoa semantic searches for import/export HS8 value/quantity; recursive inspection of /DGCIS Trade Data, /Trade Data, /Trade_Data and /TradeData. Generic IMPORT_HS8.xlsx rejected as Country Name ZAMBIA. | PATH_CHECKED only; no Samoa-specific file/folder in inspected scope; pair and HS8 NOT_TESTED; issuer link NOT_ESTABLISHED. | Do not repeat unchanged searches/root scans. Reopen only on new Samoa-labelled file/folder, validated country-labelled generic extract, official source receipt or new extraction. Existing Samoa BOP C295-C297 remains separate and is not a trade-overlay pass. |
- Detail: docs/GCR_CONTINUATION421_RESEARCH_VERIFICATION76_PART5_SAMOA_PATH_CHECK_FIXED63_INVENTORY_CLOSEOUT_20261203.md.
- Fixed-63 inventory closeout: 63 rows, NOT_INVENTORIED=0; full product/issuer comparison still has open gates.

## C419-R1 — Ukraine AWL crude-sunflower product-country source correction (2026-12-03)
- AWL Agri Business Limited (NSE: AWL) official Investor Day presentation filed with NSE identifies Ukraine, Russia and Argentina as crude-sunflower-oil sourcing origins. This verifies the company/product/country sourcing channel matching HS15121110, but does not allocate the national USD780.094m import line to AWL. Exact shipment allocation remains NOT_ESTABLISHED.
- C419 canonical report: docs/GCR_CONTINUATION419_RESEARCH_VERIFICATION76_PART5_UKRAINE_THREE_FILE_PARTIAL_HS8_ISSUER_GATE_20261203.md. Reuse prior QA; reopen only on transaction-level importer/bill-of-entry/purchase-order evidence or new raw data.


## Continuation 422 — fixed-63 cross-country issuer-product bridge duplicate-prevention fingerprint (2026-12-03)
| Scope | Evidence source | Result | Duplicate decision / reopen only if |
|---|---|---|---|
| Fixed-63 country × product × listed issuer evidence bridge | C372 initial 12-country product screen plus C386/C403/C409/C413/C415/C419/C420 and other country audits; current 63-row manifest | Stage 1 evidence matrix compiled; inventory selection closed (0 NOT_INVENTORIED) but full matrix NOT_CERTIFIED. Verified country/product channels include AWL-Ukraine sunflower oil, Ashapura-Guinea bauxite, Hindalco-Peru copper origin, PPL/Chambal/Tata Chemicals-Morocco phosphate, UPL/M&M-Paraguay, TVS/Bajaj/Balaxi-El Salvador, TVS/Bajaj/M&M/Escorts-Tanzania, Dr Reddy/Spark Minda-Uzbekistan, Bajaj/Sun Pharma-Brazil. | Reuse existing country QA and issuer evidence. Do not repeat unchanged product arithmetic. Reopen only on new source receipts/vintage, official HS correction, shipment-level counterparty/contract evidence, or new issuer financial materiality disclosure. No score/rank/stock signal until comparable 63-country evidence accepted. |
- C422 report docs/GCR_CONTINUATION422_RESEARCH_VERIFICATION76_PART5_FIXED63_CROSS_COUNTRY_PRODUCT_ISSUER_EVIDENCE_BRIDGE_STAGE1_20261203.md.


## Continuation 423 — MAR Morocco provenance fingerprint (2026-12-03)
| Country | New evidence | Status / duplicate decision |
|---|---|---|
| MAR Morocco | Raw hashes of combined Import/Export workbooks; AUDIT tabs list 320/320 and 2,566/2,566 row counts, unique-code counts, 12/53 non8 counts and source filename tokens dated 2026-12-01. XLSX core creator=openpyxl, created/modified 11:10:21/22 timezone-naive. | Reuse C403 pair QA/C422 issuer bridge. Filename tokens and core properties are not authenticated source receipts/extraction timestamps. Source URL/filter/query/timezone/effective HS vintage remain UNKNOWN; no vintage PASS. Reopen only on original DGCIS receipt, portal query/filter or mapping-vintage evidence. |
- C423 report docs/GCR_CONTINUATION423_RESEARCH_VERIFICATION76_PART5_MOROCCO_AUDIT_TAB_PROVENANCE_AND_WORKBOOK_METADATA_20261203.md. Do not repeat unchanged pair QA.


## Continuation 425 — CHL Chile current HS8 pair / Codelco–Kutch Copper issuer bridge fingerprint (2026-12-03)
| Scope | Evidence | Result / duplicate decision / reopen only if |
|---|---|---|
| Chile current FY2025-26 Library HS8 files | CHILE_IMPORT_HS8_VALUE.xlsx (282 rows; SHA-256 c3bd5f478066b509345a22c918926cd8b77f5edc36cd6d0f6ca24b05693f92d1); CHILE_IMPORT_HS8_QUANTITY.xlsx (282; 7b19fe69492883cbe3d37f40299b55d7203afcd7225822215a1c1cfec801352f); CHILE_EXPORT_HS8_VALUE.xlsx (2,713; 340fdc9d614172c066ea966722029da3e427327ae8f3e3def7413b0bb5167986); CHILE_EXPORT_HS8_QUANTITY.xlsx (2,713; 04e51f82df86ee03f56b2d8ba4207cd7b2265eaf436834c00e7b2b8f79bd0239) | Exact pair sequence PASS 282/282 import and 2,713/2,713 export; zero duplicates, unmatched, description or country mismatch. Strict HS8 259/282 import and 2,628/2,713 export; 23/85 non8; blank quantity units 1/2. Current export count 2,713 conflicts with old manifest count 996; prior raw hash unavailable, so cause unresolved. Reuse current pair QA; reopen only on new raw hashes, source receipts or corrected source data. |
| CHL issuer bridge | Codelco official 1-Apr-2025 copper concentrate supply to Kutch Copper; KCL wholly owned by NSE ADANIENT; Codelco/KCL Chile exploration MoUs 21-Nov-2025 and 12-Nov-2026; separate Codelco/HINDCOPPER exploratory cooperation MoU | Chile→copper concentrate→KCL→ADANIENT country-product channel VERIFIED; national HS8 customs allocation NOT_ESTABLISHED. HINDCOPPER current supply NOT_ESTABLISHED; exploratory only. Do not repeat issuer search unless new executed contract, shipment, procurement value/volume or financial materiality filing appears. |
- C425 detail: docs/GCR_CONTINUATION425_RESEARCH_VERIFICATION77_PART3_CHILE_COPPER_KUTCH_COPPER_ISSUER_BRIDGE_20261203.md.
- CHL source filter/query receipt, authenticated extraction timestamp/timezone, FY25-26 HS mapping vintage, KCL Chile-specific import allocation, issuer materiality and synchronized market response remain UNKNOWN / NOT_CAPTURED. No GCR score/rank/stock signal.
- Reopen only on a new current raw-file version, original DGCIS/TIA receipt or mapping vintage, importer/bill-of-entry/shipment evidence, KCL-specific procurement disclosure, or matured synchronized NSE outcome. Fixed 63 cohort unchanged; no BOP/BCCh/IMF rerun; ₹0; production invariants unchanged.


## Continuation 426 — GCR full-completion request / Peru evidence blocker (2026-12-03)
| Work item | Reopened evidence | Outcome | Duplicate-prevention / reopen trigger |
|---|---|---|---|
| GCR full-completion preflight | Master Ledger, Priority Queue, Historical Task Registry, fixed-63 manifest, /Peru Library and prior C422–C425 / C353-series reports | PER remains active highest-priority blocker; no new official mapping-vintage proof, TIA receipt, FY25-26 March Export or complete monthly Import files. Full 63-country comparable matrix remains NOT_CERTIFIED. | Reuse C353/C355/C363/C365/C366/C367/C368/C369/C370/C371 and C422–C425. Do not rerun pair QA or switch countries absent a newly ranked independent higher-priority task. Reopen only on official source receipts/raw monthly payloads/mapping-vintage evidence or a changed queue. |
| Library delta scan | Existing FY25-26 annual files/mapping/V3 and FY26-27 Apr-Sep four-file set | No qualifying new source bytes or receipts; existing pair QA closed. | New raw hashes/receipt or source revision only. |
| Issuer materiality | Hindalco Peru copper-origin disclosure; Adani/Kutch Peru reported plans | Country-origin only; Peru-specific volume, spend, shipment allocation and earnings materiality UNKNOWN; reported plans are not execution. | New official executed contract/shipment and quantified issuer disclosure. |
Detail report: docs/GCR_CONTINUATION426_RESEARCH_VERIFICATION77_PART5_GCR_COMPLETION_PREFLIGHT_AND_PERU_SOURCE_BLOCKER_20261203.md. No rank/signal; ₹0; production invariants unchanged.


## Continuation 427 — PER Peru no-new-source delta fingerprint (2026-12-03)
| Scope | Evidence / result | Duplicate decision / reopen trigger |
|---|---|---|
| Peru source-vintage and monthly coverage gate | Repeated targeted Library searches returned previously inventoried FY25-26 annual files/mapping/V3 audit and same FY26-27 Apr-Sep files; no new official mapping/effective-vintage proof, TIA receipt/filter, FY25-26 March Export or complete monthly Import Value/Quantity payloads. | Reuse C426 and prior Peru QA; do not repeat pair QA or treat duplicate indexed workbook copies as new bytes. Reopen only on new official source receipt/mapping/monthly payload or issuer shipment evidence. Current queue still ranks PER highest; no country switch authorized. |
- C427 report: docs/GCR_CONTINUATION427_RESEARCH_VERIFICATION77_PART6_PERU_NO_NEW_SOURCE_DELTA_AND_FIXED63_STOP_RULE_20261203.md. GCR remains NOT_COMPLETE / NOT_CERTIFIED.


## Continuation 428 — PER Peru Library delta fingerprint (2026-12-03)
| Scope | Evidence / result | Duplicate decision / reopen trigger |
|---|---|---|
| Peru Library and source-vintage gate | Targeted searches returned the same FY25-26 annual mapping/V3 workbook and FY26-27 Apr-Sep files; no new official mapping-vintage proof, TIA/TRADESTAT receipt/filter, FY25-26 March Export or complete monthly Import Value/Quantity payloads. | Reuse C426-C427 and earlier Peru QA. Do not rerun accepted pairs or treat duplicate index hits as new source bytes. Reopen only on official receipt/mapping/monthly payload or issuer shipment evidence. Queue still ranks PER highest; no country switch authorized. |
- C428 report: docs/GCR_CONTINUATION428_RESEARCH_VERIFICATION77_PART7_PERU_LIBRARY_DELTA_AND_QUEUE_STOP_20261203.md. GCR remains NOT_COMPLETE / NOT_CERTIFIED.


## Continuation 429 — duplicate-prevention registry entry (2026-12-03)
| Continuation | Country / scope | Work performed | Acceptance | Reuse / do not repeat | Open dependency |
|---|---|---|---|---|---|
| C429 | PER — FY25-26 HS8 market-impact matrix read-back | Reconciled existing V3 Import/Export QA totals and top commodity lines against the existing Peru India Stock Market Impact Matrix; inspected Library inventory and issuer bridge. | Bounded read-back COMPLETED; parent Peru task BLOCKED / NOT_ACCEPTED; GCR NOT_COMPLETE. | Reuse existing pair QA (Import 154/154; Export 2,646/2,646), mapping workbook, raw file hashes, C337/C353/C355/C422-C428 reports. Do not rerun unchanged pair QA or repeat prior source probes. | Official TIA filter/export receipt and timestamp; FY26-27 mapping effective-vintage; missing FY25-26 March Export and complete monthly Import Value/Quantity; issuer shipment/counterparty materiality; synchronized NSE response. |
- Report path: `docs/GCR_CONTINUATION429_RESEARCH_VERIFICATION78_PART2_PERU_MARKET_IMPACT_MATRIX_READBACK_AND_ISSUER_GATE_20261203.md`; commit `43bc4622fa7282c6cd7ec9d7c58a7132d7554d58`.


## Continuation 430 — duplicate-prevention registry entry (2026-12-03)
| Continuation | Country / scope | Work performed | Acceptance | Reuse / do not repeat | Open dependency |
|---|---|---|---|---|---|
| C430 | PER — official TIA mapping-vintage context + Library delta | Rechecked live official TIA portal/FAQ, Hindalco country-origin disclosure, current Peru Library tree and targeted searches for missing monthly payloads and receipts. | Bounded audit COMPLETED; parent Peru task BLOCKED / NOT_ACCEPTED; GCR NOT_COMPLETE. | Reuse C426-C429, existing FY25-26 annual files/mapping/V3 pair QA, FY26-27 Apr-Sep four files, C429 market-impact matrix. No pair QA rerun; duplicate search hits not new bytes. | Peru-specific TIA/TRADESTAT receipt; FY25-26 March Export and complete monthly Import Value/Quantity; official FY26-27 mapping file/effective date; issuer shipment/procurement materiality; later synchronized market panel. |
- C430 report: `docs/GCR_CONTINUATION430_RESEARCH_VERIFICATION78_PART3_PERU_TIA_OFFICIAL_VINTAGE_AND_LIBRARY_DELTA_20261203.md` (commit `b76df0c306d29990e3863d60bbee93d97ac75fa5`).


## Continuation 431 — duplicate-prevention registry entry (2026-12-03)
| Continuation | Country / scope | Work performed | Acceptance | Reuse / do not repeat | Open dependency |
|---|---|---|---|---|---|
| C431 | PER — official TIA Data Extraction filter contract | Inspected official live TIA form and user manual; recorded exact query dimensions and data caveats. | Bounded UI-contract audit COMPLETED; no query submission/download; parent PER BLOCKED / NOT_ACCEPTED. | Reuse C426-C430 and all existing Peru annual/V3 pair QA, mapping, matrix and FY26-27 Apr–Sep files. Do not rerun PASS QA or treat UI controls as source receipt. | Submit Peru FY25-26 monthly HS8 Import/Export Value/Volume queries; preserve filter receipt, timestamp, original CSV/XLSX and hashes; obtain FY26-27 mapping file/effective date; issuer shipment materiality. |
- C431 report: `docs/GCR_CONTINUATION431_RESEARCH_VERIFICATION78_PART4_PERU_TIA_FILTER_CONTRACT_AND_EXECUTION_BOUNDARY_20261203.md`.


## Continuation 432 — duplicate-prevention registry entry (2026-12-03)
| Continuation | Country / scope | Work performed | Acceptance | Reuse / do not repeat | Open dependency |
|---|---|---|---|---|---|
| C432 | PER — user-supplied Import HS8 Value receipt metadata | Checked current attachments/Library for exact CSV and re-fetched ledger/queue/registry; evaluated reporter/flow/partner scope and integrity fields. | Metadata only; exact CSV NOT_FOUND; SHA placeholder invalid; no bytes/data admitted; parent PER BLOCKED / NOT_ACCEPTED. | Do not overwrite or merge with existing Peru Import Value XLSX/V3 workbook. Reuse C431 and existing QA; no PASS reruns. | Upload original CSV; exact SHA-256; exact SUNAT or UN Comtrade endpoint/dataset/vintage; NANDINA→HS8 crosswalk; validate 12 months/keys/CIF-FOB. Separately obtain India↔Peru bilateral reporter/partner data for issuer exposure. |
- C432 report: `docs/GCR_CONTINUATION432_RESEARCH_VERIFICATION78_PART5_PERU_IMPORT_HS8_VALUE_PROVISIONAL_RECEIPT_GATE_20261203.md`.


## Continuation 433 — duplicate-prevention registry entry (2026-12-03)
| Continuation | Country / scope | Work performed | Acceptance | Reuse / do not repeat | Open dependency |
|---|---|---|---|---|---|
| C433 | PER — Peru Arancel 2022 10D→NANDINA8 and FY25-26 four-measure audit | Built 8,017-row parent-child crosswalk; retained original descriptions and ad valorem; checked official tariff vintage/amendment evidence; audited Value/Volume in existing Import/Export V2 workbooks. | Crosswalk PASS; multi-child and source-field retention PASS; FY amendment PARTIAL_PASS; direct four-measure India ITCHS↔Peru NANDINA mapping NOT_CERTIFIED; parent PER BLOCKED / NOT_ACCEPTED. | Reuse C429–C432, existing Peru V2/V3 mapping/QA and this new crosswalk. Do not repeat tariff structural QA or overwrite source workbooks. | Obtain official India ITCHS↔NANDINA concordance and precise raw source/vintage receipts; finish dated FY25-26 code amendment concordance and issuer materiality. |
- C433 report: `docs/GCR_CONTINUATION433_RESEARCH_VERIFICATION78_PART6_PERU_NANDINA_CROSSWALK_AND_FY25_26_MAPPING_QA_20261203.md`.


## Continuation 434 — Research Verification 79 Part 1: Peru FY2026-27 ITC(HS) amendment and source-vintage gate (2026-12-03)
- Report: `docs/GCR_CONTINUATION434_RESEARCH_VERIFICATION79_PART1_PERU_FY26_27_ITC_HS_AMENDMENT_AND_VINTAGE_GATE_20261203.md`; commit `ac44de96fd78c5e9cc584178c2686bcff3a9e0f2`.
- Reused C429-C433, existing crosswalk/V2/V3 QA and four FY2026-27 Apr-Sep India-side bilateral HS8 Library files (Import Value/Quantity; Export Value/Quantity). No PASS QA rerun; no duplicate source bytes admitted.
- Official TIA states current DGCIS classification uses FY2026-27 mapping, but public downloadable mapping list ends at FY2025-26. FY2026-27 mapping file/version/effective date and code-change concordance remain NOT_CAPTURED.
- New official DGFT evidence: Notification 24/2026-27 (22-Jul-2026) amends ITC(HS) Schedule-I Import Policy; Notification 26/2026-27 (27-Jul-2026) amends Schedule-II Export Policy. Both are immediate-effect amendments with inserted/deleted/amended/split/merged codes and/or descriptions. Code-by-code impact against Peru HS8 file keys not yet audited.
- No Peru-specific TIA extraction submitted; no filter receipt/query ID/authenticated export timestamp/raw-download hash. FY25-26 missing March Export and complete 12-month monthly Import Value/Quantity remain open.
- C434 bounded audit COMPLETED; parent PER BLOCKED / NOT_ACCEPTED; India ITCHS↔Peru NANDINA concordance NOT_CERTIFIED; GCR NOT_COMPLETE. Fixed-63 comparable matrix, score/rank, issuer materiality and synchronized NSE response remain NOT_COMPUTED/UNKNOWN; no stock signal.
- Next: inspect DGFT annexures against bilateral Peru HS8 code keys, then obtain official FY26-27 DGCIS mapping/effective date and genuine TIA receipt. ₹0; fixed cohort and production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 435 — Research Verification 79 Part 2: Peru FY2026-27 Code-Level Exception Matrix (2026-12-03)
- Report: `docs/GCR_CONTINUATION435_RESEARCH_VERIFICATION79_PART2_PERU_FY26_27_CODE_LEVEL_EXCEPTION_MATRIX_20261203.md`; commit `1bead07bc00bc279a59fbe3330be8d5eff5415c7`.
- Reused the four existing FY26-27 Apr-Sep India-side Peru bilateral HS8 workbooks and C433 NANDINA crosswalk; no PASS work rerun. Import Value/Quantity: 136 unique keys each, exact key-set match, zero duplicates (PASS). Export Value/Quantity: 2,240 unique keys each, exact key-set match, zero duplicates (PASS).
- Exact direction-specific DGFT overlap: 5 Import Schedule-I code matches (08104020, 08119092, 08119099, 13021939, 84219990); 9 Export Schedule-II matches (13021921, 13021925, 13021939, 29242999, 29333999, 39232999, 84159090, 84219910, 84219990). 14 directional rows / 12 distinct HS8 codes.
- Matched six-month values: India imports from Peru USD5,541,173; India exports to Peru USD1,369,170. These are source-file USD sums, not issuer materiality or stock returns. Quantities retained by native unit; KGS and NOS not combined.
- All 14 matched bilateral source rows have blank HS Description cells; notification descriptions are used only as labels. Six Import Notification 24 Annexure-II description-revision codes (29171970, 29333700, 73051119, 73051219, 73051919, 73061919) had zero exact matches in the four files.
- Critical limitation: India-side ITC(HS) bilateral HS8 keys are not Peru-reporter national 10-digit codes. Official India ITCHS↔Peru NANDINA concordance, FY26-27 DGCIS mapping version/effective date and Peru-specific TIA receipt remain missing. Therefore overlap is DIAGNOSTIC ONLY; no old-parent values redistributed; no mapping PASS.
- C435 bounded exception audit COMPLETED; parent PER BLOCKED / NOT_ACCEPTED; GCR NOT_COMPLETE / NOT_CERTIFIED; no issuer-level materiality, market-response panel, country rank or stock signal.
- Workbook: `PERU_C435_FY2026-27_CODE_LEVEL_EXCEPTION_MATRIX.xlsx`; SHA-256 `564b1dcc89d84f652313e3006d26d7ba3431b3d7ab0efc4cf4294b0c1778355f`.
- Next: obtain official FY26-27 DGCIS mapping/version and India ITCHS↔Peru NANDINA concordance; then re-open only the affected HS8 code rows and issuer evidence. ₹0; fixed-63 cohort and all V11.3 production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 436 — Research Verification 79 Part 3: Official India ITC(HS) ↔ Peru NANDINA Affected-Code Reconciliation (2026-12-03)
- Report: `docs/GCR_CONTINUATION436_RESEARCH_VERIFICATION79_PART3_PERU_INDIA_ITCHS_NANDINA_AFFECTED_CODE_RECONCILIATION_20261203.md`; commit `881fa52d0273e7035f039284f497c8556fdeb221`.
- Reviewed official SUNAT Arancel 2022 portal/PDF, SUNAT structure/correlations pages, Peru MEF tariff policy, India DGCIS ITC-HS 2022, and DGFT Notifications 24/2026-27 and 26/2026-27. Official bilateral India ITC(HS)8↔Peru NANDINA8/10 concordance was NOT LOCATED in reviewed official public sources.
- Used shared HS6 prefix only to enumerate Peru-side candidate NANDINA8 lines from the saved Peru 10D→NANDINA8 crosswalk. 14 directional rows / 12 distinct India HS8 codes; 55 candidate tariff rows. 0 mappings accepted/certified; HS6 is candidate-generation only.
- Critical collisions: 08119092 numeric match has India description Blueberries vs Peru 0811.90.92.00 Camu Camu (Myrciaria dubia), A/V 11%; reject. 84219910 numeric match has India Notification 26 description household RO membrane element vs Peru 8421.99.10.00 engine-filter element, A/V 0%; reject.
- Other key candidate findings: 08104020→single broader Peru 08104000 Vaccinium line; 13021921/25/39 map only to multi-candidate Peru 130219 family with no species-level proof; 29242999, 29333999, 39232999 each have multiple Peru splits; 84159090→single broad Peru 84159000 Parts line; 84219990→Peru 84219910/90 candidates, no one-to-one proof.
- No same-number code assumed equivalent; no trade values redistributed; no company exposure or stock impact inferred. C435 source rows have blank descriptions, so product-level resolution remains pending.
- Workbook: `PERU_C436_OFFICIAL_ITCHS_NANDINA_AFFECTED_CODE_RECONCILIATION.xlsx`; SHA-256 `8a9f050c0bccce3ddde8d7f3f7fa7114497161d3f13446cada39289b5052076f`.
- Acceptance: official source discovery PASS; candidate enumeration/reconciliation COMPLETED; bilateral concordance NOT_LOCATED/BLOCKED; certified mappings 0; Peru parent PER BLOCKED / NOT_ACCEPTED; GCR NOT_COMPLETE / NOT_CERTIFIED; no country rank or stock signal.
- Next: obtain official SUNAT item-level classification/correlation response and DGCIS FY26-27 directory/version/effective date; recover product-level descriptions for all 14 rows; promote only supported code pairs with relation type and version evidence. ₹0; fixed-63 cohort and all V11.3 production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 437 — Research Verification 79 Part 4: Peru Official Classification & Unresolved Code Resolution (2026-12-03)
- Report: `docs/GCR_CONTINUATION437_RESEARCH_VERIFICATION79_PART4_PERU_OFFICIAL_CLASSIFICATION_AND_UNRESOLVED_CODE_RESOLUTION_20261203.md`; commit `947fd6ddf28deb2022676c39088ce0165427d864`.
- Re-reviewed official SUNAT Arancel 2022, tariff structure and theoretical correlation index; India DGFT Notifications 24/2026-27 (Import Schedule-I) and 26/2026-27 (Export Schedule-II); DGCIS ITCHS directory/8-digit lookup pages; and Department of Commerce TradeStat directory note.
- Peru rule confirmed: NANDINA is 8 digits; Peru national tariff identification is 10 digits. SUNAT public correlation index has no India-specific bilateral concordance. No official bilateral India ITC(HS)↔Peru NANDINA file was located.
- DGCIS master directory gate remains open: public edition list surfaced through 2017; 8-digit lookup page currently says “New Website Coming Soon”; TradeStat Help says its latest DGCIS directory is April 2024. Thus separate DGCIS FY2026-27 master directory/version/effective date is NOT_VERIFIED. DGFT 2026 notifications are schedule amendments, not proof of obtaining that master directory.
- Confirmed 08119092 collision: India DGFT description = Blueberries; Peru 0811.90.92.00 = Camu Camu (Myrciaria dubia), A/V 11%; reject numeric equivalence.
- Confirmed 84219910 collision: India DGFT description = household-type RO membrane element; Peru 8421.99.10.00 = filter elements used in engine filters; reject numeric equivalence.
- Botanical audit: India 13021921 = Withania somnifera; 13021925 = Emblica officinalis; 13021939 = Other. Peru Arancel 2022 lists Uncaria tomentosa retail extract, soy extract and residual “Other” lines under 1302.19; no Withania- or Emblica-specific Peru tariff line found. No species-level pair certified.
- Remaining directional rows (08104020, 08119099, 13021939, 29242999, 29333999, 39232999, 84159090, 84219990) remain broad/multi-candidate/unresolved due absent item-level description or non-unique Peru national splits.
- C437 public-source classification audit COMPLETED; 14 directional rows retained; 0/14 one-to-one mappings certified; SUNAT written clarification NOT_REQUESTED; no external contact made. C435 source descriptions remain blank, so item-level resolution cannot be inferred.
- Workbook: `PERU_C437_OFFICIAL_CLASSIFICATION_AND_UNRESOLVED_CODE_RESOLUTION.xlsx`; SHA-256 `08e610c7c95068236423dd469396953e70404d4fc02163fe1d832dd61dfa018f`.
- Acceptance: public-source review COMPLETED; official bilateral concordance NOT_LOCATED; DGCIS FY26-27 directory/version NOT_VERIFIED; SUNAT product-specific clarification PENDING USER APPROVAL; Peru parent BLOCKED / NOT_ACCEPTED; GCR Peru NOT_COMPLETE / NOT_CERTIFIED; no issuer exposure or stock signal.
- Next: obtain DGCIS FY26-27 master directory/version/effective date; recover item-level product descriptions for all 14 rows; ask SUNAT for written product-specific clarification only after explicit approval. ₹0; fixed-63 cohort and V11.3 production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 438 — Research Verification 79 Part 5: Peru Official Evidence Gap & Product-Level Recovery Audit (2026-12-03)
- Report: `docs/GCR_CONTINUATION438_RESEARCH_VERIFICATION79_PART5_PERU_OFFICIAL_EVIDENCE_GAP_AND_PRODUCT_LEVEL_RECOVERY_20261203.md`.
- Inspected the four saved C435 India↔Peru bilateral source workbooks directly (Import Value, Import Quantity, Export Value, Export Quantity; FY2026-27 Apr–Sep). Pair key counts remain Import 136 and Export 2,240; all 14 directional exception source rows were found exactly once in both the relevant value and quantity files.
- Critical correction to the interpretation: the source rows contain **0/14 populated HS Description fields**. This confirms product identity cannot be recovered from those row descriptions. No descriptions were imputed from nearby codes or tariff labels.
- Recomputed six-month directional values from source files: Import exceptions USD 5,541,173; Export exceptions USD 1,369,170; total directional source value USD 6,910,343. Quantities retained in native units, not added across KGS/NOS. Values remain India-reported bilateral trade observations, not issuer materiality.
- Official DGCIS evidence: full ITC-HS 2022 PDF found (effective 1-Apr-2022); official DGCIS ITC-HS page exposes 2003/2007/2012/2017/2022 editions; legacy 8-digit lookup UI has year selector and code search. DGCIS 2024-25 report mentions 99-chapter ITCHS Revision 2024 with insertions/deletions/modifications, but no complete downloadable FY2026-27 row-level master directory/version/effective date was obtained. DGFT Notifications 24/2026-27 and 26/2026-27 remain schedule-specific amendments, not a substitute for a full master directory.
- The official DGCIS ITC-HS 2022 PDF does not include the newly observed codes 08119092, 13021921, 84219910, 29333999 in searchable text; those code descriptions must be sourced from the applicable later official amendment/version, not backfilled from the 2022 base PDF.
- SUNAT official guidance confirms tariff classification is product-specific and depends on commercial/technical name, identifying characteristics, components, use, graphics and presentation. SUNAT provides a searchable classification-resolution database by description; however its linked query backend was inaccessible to the current web retrieval, so no claim is made that no matching resolutions exist.
- C438 created a reproducible query protocol for SUNAT resolution search terms covering blueberries/Vaccinium, Camu Camu, Withania, Emblica, plant extracts, RO membranes, engine-filter elements, filtration parts, chemical compounds, plastic bags and AC parts. Exact chemical classification still requires molecule/CAS/specification; broad HS residual labels cannot identify products.
- Workbook: `PERU_C438_OFFICIAL_EVIDENCE_GAP_AND_PRODUCT_LEVEL_RECOVERY_AUDIT.xlsx`; SHA-256 `4fd203bf77ac3765176b23a801ac3a5c324650a0e45a6baa41deddbbdf85975e`.
- Acceptance: four source workbooks inspected; 14/14 exception rows paired; source-description completeness 0/14; official SUNAT resolution search facility identified but result-level search pending; DGCIS FY26-27 master directory/version NOT_VERIFIED; bilateral concordance NOT_LOCATED; certified mappings 0/14; Peru parent BLOCKED / NOT_ACCEPTED; GCR Peru NOT_COMPLETE / NOT_CERTIFIED.
- Next: obtain item-level commercial invoice/packing-list/technical descriptions for the 14 affected lines, or equivalent official customs line data; search SUNAT resolution portal against those actual descriptions; independently obtain the DGCIS 2024/2026 current 8-digit schedule and effective-date evidence. Only then escalate the irreducible product-specific cases for SUNAT clarification. No external contact made.
- Controls: ₹0 research spend; fixed 63-country cohort; V11.3 production selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged; UNKNOWN neither PASS nor FAIL; no trade value redistribution, issuer exposure, country rank or stock signal.


## Research Verification 81 — Part 2 / GCR Continuation 445 — Mexico issuer-materiality bridge (2026-12-04)
- Report: `docs/GCR_CONTINUATION445_RESEARCH_VERIFICATION81_PART2_MEXICO_ISSUER_MATERIALITY_BRIDGE_20261204.md`; commit `25dc9731ab8894822b0309c37e63e3942a0ccb74`.
- Preflight: current Master Ledger, GCR Priority Queue, India Trade Exposure Overlay, fixed-63 inventory and C378/C422/C444 reused. Mexico Import 1,283/1,283 and Export 3,671/3,671 pair PASS retained; no repeat.
- Issuer channels: UPL Mexico manufacturing/R&D; UFlex Flex Americas and UFlex Woven Bags subsidiaries; Hero MotoCorp historic Grupo Salinas distribution agreement; Embassy-reported Indian pharma presence including Dr Reddy's and Sun Pharma.
- Exact HS8 shipment/counterparty, company-country revenue/cost share, source extraction receipt/timestamp/mapping vintage and synchronized market panel remain UNKNOWN. No issuer allocation, score, country rank or stock signal.
- Fixed-63 inventory MEX row updated to `FILES_FOUND_PAIRING_PASS_MATERIALITY_PARTIAL`; no cohort membership/denominator change.
- Next: bounded public issuer filing search for Mexico-specific revenue/volume/registration only; if absent retain UNKNOWN and proceed to the next highest-priority unfinished fixed-cohort bridge. Closed CHN C264 SAFE/IMF routes remain closed absent new official raw evidence.
- ₹0; official/free sources only; no confidential/legal-restricted data or external contact; production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Research Verification 81 — Part 3 / GCR Continuation 446 — Nigeria correction and issuer bridge (2026-12-04)
- Report: `docs/GCR_CONTINUATION446_RESEARCH_VERIFICATION81_PART3_NIGERIA_EXPORT_VALUE_CORRECTION_AND_ISSUER_BRIDGE_20261204.md` (report amended blob SHA `3b220976811efb012055ad5dc08b36e542b547ce`).
- Mandatory preflight completed; C362 Import pair PASS reused. C362 export 996-row / USD541.144m count is superseded after full raw Library file inspection.
- Export Value/Quantity raw files both 4,965 rows, 4,965 unique keys, 4,965/4,965 exact pair; 4,788 strict HS8, 177 non8. Import remains 373/373, 357 strict HS8, 16 non8.
- Corrected all-file totals: import USD5,895.839771m; export USD3,131.822070m; combined USD9,027.661841m. HCI aggregate is near match; USD0.517930m export residual and TIA FY25-26 YTD period/vintage ambiguity retained.
- Product leaders: crude HS27090010 USD4.089bn; LNG HS27111100 USD1.191bn; export retail medicines HS30049099 USD224.696m; motorcycles HS87112029 USD186.994m; three-wheelers HS87032120 USD128.947m.
- Issuer channels: Bajaj Nigeria 2W/3W; TVS Nigeria products with historical dispatch-pause caveat; IOCL–NNPC historical term contract only; UFlex Flex Films Africa Nigeria 100%-owned step-down subsidiary with FY26 turnover INR60,863.91 lakh and PAT INR8,142.78 lakh. No HS8 shipment attribution.
- NGA fixed-63 row updated. No GCR composite/rank/stock signal; exact issuer shipment and synchronized market panel UNKNOWN. ₹0; invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Research Verification 81 — Part 4 / C447 — Nigeria DGCIS provenance and issuer evidence (2026-12-04)
- Report: `docs/GCR_CONTINUATION447_RESEARCH_VERIFICATION81_PART4_NIGERIA_DGCIS_PROVENANCE_AND_ISSUER_EVIDENCE_20261204.md`; commit `9bee0e04573c31a517b9ba919914e91c079259eb`.
- C446 Import pair PASS 373/373 and corrected Export pair PASS 4,965/4,965 reused; no repeat pairing QA.
- Official TIA extraction workflow, required filters, CAPTCHA/download steps, YTD definition, 2026-27 current mapping note, and EIDB/MEIDB period-state distinctions documented. Nigeria-specific raw extraction receipt, filter snapshot, download timestamp and applicable FY25-26 mapping vintage NOT_CAPTURED / UNKNOWN.
- HCI FY25-26 exports USD3,132.34m vs Library USD3,131.822070m; unexplained residual USD0.517930m (0.0165%). Imports differ USD0.000229m. No forced reconciliation.
- UFlex Nigeria packaging-film capacity 45,000 MTPA; Flex Films Africa Nigeria 100% step-down; audited FY26 turnover INR60,863.91 lakh / NGN89,112.60m and PAT INR8,142.78 lakh / NGN11,922.08m. This is operating-country evidence, not national HS8 shipment allocation.
- Bajaj distributor/product channel; TVS current catalogue/service but historic dispatch-pause caveat; IOC-NNPC historical contract only. Exact FY26 dispatch values and issuer-to-HS8 allocation remain UNKNOWN.
- Nigeria status remains PARTIAL / FULL_PASS=NO; no rank/score/market panel/stock signal. Do not repeat generic issuer searches absent new official filing.
- Provisional next issuer-materiality lane candidate: Tanzania (TZA), using existing C415 evidence and pair-QA PASS; task limited to public petroleum exporter/issuer attribution, not repeat pair QA. No weighted score assigned.
- Controls: ₹0; fixed 63-country denominator and production invariants unchanged; UNKNOWN neither PASS nor FAIL; no external contact or restricted records.


## Continuation 449 — Research Verification 82 Part 1: China current Library raw snapshot and issuer bridge (2026-12-05)
- Re-read current China four raw Library workbooks. Current Import exact pair PASS 7,912/7,912; Export PASS 5,104/5,104; zero unmatched/duplicates/shared-code description/country mismatches. Current hashes and row QA are recorded in C449 report. C373 historical pair counts conflict with present bytes; cause UNKNOWN; preserve historical C373 and use C449 for current snapshot.
- Current FY25-26 value sums: imports USD131.620bn; exports USD19.471bn; combined USD151.091bn. Strict HS8 Import 7,809/7,912; Export 4,947/5,104. Source filter receipt, extraction timestamp and mapping vintage UNKNOWN.
- Direct company-country evidence: WAAREEENER solar-cell/component China sourcing; MEIL raw-material/CRGO China import and supply disruption; APEX shrimp China market channel. Exact issuer-HS8 shipment allocation UNKNOWN. Do not assign semiconductor/telecom/lithium-ion lines to listed electronics/battery companies absent company source evidence.
- Reopen only on new raw-file version, official source receipt/vintage, or shipment/counterparty evidence. Pair QA need not be repeated for unchanged current files.
- Report: docs/GCR_CONTINUATION449_RESEARCH_VERIFICATION82_PART1_CHINA_VALUE_RECONCILIATION_AND_ISSUER_MATERIALITY_20261205.md; commit d2899831c2f6557ffbdebfaf85a019ea3bdd5963. ₹0; fixed 63; V11.3 production invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 450 — Research Verification 82 Part 1: Saudi Arabia product and listed-issuer materiality (2026-12-05)
- Saudi current Library multi-tab workbooks and C374 audit inspected. Reuse existing Pair-QA PASS: Import 1,067/1,067, Export 5,808/5,808; no rerun. Strict HS8 remains partial (1,050/1,067 Import; 5,540/5,808 Export); provenance/vintage UNKNOWN.
- FY25-26 Library totals: import USD30.790bn; export USD10.281bn; combined USD41.071bn. Top import lines include crude, DAP, LPG and copper scrap; top export lines include passenger cars, copper wire and Basmati rice.
- Company/product channels: IOC–Saudi Aramco crude/LPG; Coromandel–Ma'aden DAP; SUNLITE copper scrap from Saudi; LT Foods Saudi Basmati sales; Maruti Saudi passenger-vehicle exports. Exact issuer-to-HS8 shipment values UNKNOWN.
- Report: docs/GCR_CONTINUATION450_RESEARCH_VERIFICATION82_PART1_SAUDI_ARABIA_PRODUCT_ISSUER_MATERIALITY_20261205.md; commit 0aa2db0e53317ee13ca34c8882c79c63e428394e. Reopen only on new raw version, official source receipt/vintage, or issuer shipment/counterparty evidence.
- Next: Indonesia value-side product materiality and issuer bridge; reuse C373 exception audit and do not rerun unchanged pair QA. ₹0; fixed 63; V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 451 — Research Verification 82 Part 1: Indonesia provisional value and issuer screen (2026-12-05)
- Reused C373 exception audit; no pair QA rerun. Existing C373 pair status: Import 876/997 with 121 quantity-only; Export 831/997 with 166 quantity-only and export country-label variant. Current Library Value rows are Import 2,381 and Export 4,434, conflicting with C373; cause UNKNOWN. Keep pair status open and do not infer PASS.
- Current Value totals USD20.292bn imports and USD4.491bn exports. Strict HS8 current Value rows: 2,310/2,381 Import; 4,339/4,434 Export. Exact source filter/receipt, timestamp and FY25-26 mapping vintage UNKNOWN.
- Issuer channels: Tata Power Indonesian coal imports/assets; Adani Enterprises coal sourcing; AWL crude palm oil sourced from Indonesia; TVS Motor Indonesia manufacturing base. Exact bilateral issuer-HS8 shipment/value allocation UNKNOWN.
- Report: docs/GCR_CONTINUATION451_RESEARCH_VERIFICATION82_PART1_INDONESIA_VALUE_SCREEN_AND_ISSUER_MATERIALITY_20261205.md; commit 3c2c879ac87304cd4e71bb22daf25a8055ba89ab. Reopen row discrepancy only with raw version/hash evidence or a justified new audit; no repeated generic pairing.
- Next: South Africa product/issuer bridge; reuse C374 paired workbook audit; ₹0; fixed 63; V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 452 — Research Verification 82 Part 1: South Africa product and issuer bridge (2026-12-05)
- Reused C374 combined-workbook audit; no pair QA rerun. Import 1,216/1,216, Export 5,335/5,335, zero unmatched. Strict HS8 Import 1,176/1,216; Export 5,141/5,335. Source provenance/vintage UNKNOWN.
- FY25-26 Library totals: imports USD8.560bn; exports USD7.008bn; combined USD15.569bn. Main import lines gold, steam coal, diamonds, dissolving wood pulp, manganese ore. Main export lines passenger cars, diesel, gasoline, medicines.
- Company-country channels: Adani Enterprises South Africa coal sourcing; Maruti South Africa passenger-vehicle exports; MOIL manganese price/import-parity transmission. Exact HS8 shipment/value allocation UNKNOWN.
- Report: docs/GCR_CONTINUATION452_RESEARCH_VERIFICATION82_PART1_SOUTH_AFRICA_PRODUCT_ISSUER_MATERIALITY_20261205.md; commit eea529001040f9e900c860366c13a9d0813b1d10. Reopen only on new source/version or company shipment evidence.
- Next: Thailand value-side product/issuer bridge; reuse C373 exception audit, do not rerun unchanged pair QA. ₹0; fixed 63; V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 453 — Research Verification 82 Part 1: Thailand value screen and issuer bridge (2026-12-05)
- C327 macro/policy audit reused. C373 pair exceptions retained; no pair QA rerun: 361 Import quantity-only, 322 Export quantity-only, blank descriptions 5/4. Current Value row counts 3,833/5,509 conflict with C373 matched/value-side counts; cause UNKNOWN. No pair PASS.
- Current Value totals imports USD16.427bn, exports USD5.059bn, combined USD21.485bn; aggregate falls between C327 PIB and IBEF rounded summaries. Current Value strict HS8 Import 3,746/3,833; Export 5,284/5,509.
- Issuer channels: KIRLOSBROS Thailand pump assembly/orderbook; SHYAM Thailand spice market; TVSMOTOR Thailand market presence; BAJAJ-AUTO Thailand engineering centre. Exact issuer-HS8 allocation UNKNOWN.
- Report: docs/GCR_CONTINUATION453_RESEARCH_VERIFICATION82_PART1_THAILAND_VALUE_SCREEN_AND_ISSUER_BRIDGE_20261205.md; commit 9530ee4a0d36eb49f5a3863386ab269c124e4085. Reopen only on new source/version or company shipment evidence.
- Next: Vietnam value-side product/issuer bridge after preflight; reuse existing pair/issuer work. ₹0; fixed 63; V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 454 — Research Verification 82 Part 1: Vietnam value screen and issuer competition bridge (2026-12-05)
- Reused C373 exception audit; no pair QA rerun. Import 676/997 matched, 321 quantity-only, 6 blank descriptions, one blank unit; Export 670/996 matched, 326 quantity-only, 8 blank descriptions. Current Value rows 3,055/4,788 conflict with prior matched/value-side counts; cause UNKNOWN. No pair PASS.
- Current Library Value totals imports USD11.614bn, exports USD6.666bn, combined USD18.280bn. DGCIS Annual Report Apr-Dec 2025 provisional values imports USD8.59610bn, exports USD4.76038bn; nine-month check only.
- Competitive/sector links: Apex shrimp management discussion cites Vietnam's EU tariff/testing advantage; Scoda Tubes annual report reports Vietnam ~41% of Indian welded-pipe import volume FY24; CRISIL-based industry data shows Vietnam ~11% of solar cell/module import basket FY25. Exact company HS8 allocation UNKNOWN.
- Report: docs/GCR_CONTINUATION454_RESEARCH_VERIFICATION82_PART1_VIETNAM_VALUE_SCREEN_AND_ISSUER_COMPETITION_BRIDGE_20261205.md; commit 5572c08972c6b24ef1711236dae7a517567bc5e9.
- Reopen only on new source/version, receipt/vintage or company shipment/counterparty evidence. Next fixed-63 country selected after fresh priority/duplicate preflight. ₹0; fixed 63; V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 455 — Research Verification 82 Part 1: Bangladesh exact pair QA and issuer bridge (2026-12-05)
- Prior inventory was CODESET_MATCH_PRELIM, not accepted PASS. Current exact raw pair QA: Import 1,077/1,077 and Export 5,804/5,804; zero unmatched, duplicates, shared-code description mismatch or country-label mismatch. Strict HS8 Import 1,063/1,077; Export 5,651/5,804. Raw hashes in C455.
- FY25-26 Library values imports USD1.780bn, exports USD10.587bn, total USD12.368bn. Product leaders include electricity, HSD, parboiled rice, cotton yarn, raw cotton and motorcycle parts.
- Issuer channels: NTPC/NVVN cross-border electricity; BPCL subsidiary NRL HSD through IBFPL; Marico Bangladesh FY26 revenue ₹1,470cr; Dabur Bangladesh subsidiary. Exact company-HS8 allocation UNKNOWN.
- Report: docs/GCR_CONTINUATION455_RESEARCH_VERIFICATION82_PART1_BANGLADESH_HS8_AND_ISSUER_BRIDGE_20261205.md; commit b298fab4d9e5b3d4d5c207307b32e3757b51d4eb.
- Reopen only on new raw version, official receipt/vintage or company shipment evidence. ₹0; fixed 63; V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Continuation 456 — Research Verification 82 Part 1: Malaysia product-value and issuer materiality (2026-12-05)
- Reused C375 Malaysia pair PASS; no rerun: Import 3,224/3,224, Export 5,475/5,475; strict HS8 partial 24/283 non8. Current Value file hashes and row QA in C456. Semantic Library search finds all four exact files while /MALAYSIA folder alias remains unresolved.
- FY25-26 Library values import USD14.174bn, export USD6.826bn, total USD21.000bn. Product leaders and current Value hashes are in C456 and fixed-63 inventory.
- AWL official FY24-25 annual report confirms Malaysia/Indonesia crude palm-oil sourcing; >70% palm oil procured through Wilmar International. Malaysia HS15111000 is USD2.948bn nationally; AWL Malaysia-only share and company-HS8 value UNKNOWN. Other issuer-specific allocation UNKNOWN.
- Report docs/GCR_CONTINUATION456_RESEARCH_VERIFICATION82_PART1_MALAYSIA_VALUE_SCREEN_AND_ISSUER_MATERIALITY_20261205.md; commit 9032ade4011dbd3ad262233caae8ff3eee86a3f0. Reopen only on new source receipt/vintage, raw version or issuer shipment/origin share evidence.
- C326/C375 and C299 BOP/FX routes remain closed for unchanged work. MYS asset/liability PASS; vintage PENDING; FULL_PASS NO. ₹0; fixed 63; V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.


## Registry correction — BRA fixed-63 inventory state reconciled (2026-12-05)
- Inventory BRA row was stale (CODESET_MATCH_PRELIM) despite accepted C333 Part-2 exact pair QA. Reused accepted report only; no pair rerun.
- Import 1,630/1,630 and Export 3,750/3,750 exact sequence PASS; zero unmatched/duplicates/description/country mismatch; one blank Export Quantity Unit Name. Strict HS8 all rows. C333 Part-2 raw hashes and totals remain controlling.
- Inventory now records pair PASS with provenance/materiality partial; Brazil national BOP/BCB remains separately BLOCKED. Reopen only on new raw version/source receipt/vintage or issuer shipment/materiality evidence.


## Continuation 457 — CHL Chile issuer financial-materiality update (2026-12-05)
- Reused C335 and C425; no duplicate Chile trade overlay, four-file Pair-QA or BOP/BCCh/IMF task.
- New official AEL Q2/H1 FY27 disclosures quantify Copper segment: Q2 revenue ₹14,843cr; EBITDA ₹1,283cr; sales 80.6KT; utilisation 64%; H1 Copper EBITDA ₹2,033cr versus consolidated H1 EBITDA ₹11,958cr (~17.0%).
- Evidence grade: AEL Copper segment financial materiality VERIFIED; Chile/Codelco-specific financial materiality UNKNOWN. Direct Codelco→KCL supply relationship VERIFIED (C425); 2025/2026 exploration MoUs are non-binding; KCL Chile-origin procurement tonnes/value/share and national HS8 importer allocation NOT_ESTABLISHED.
- CHL filter receipt, extraction timestamp/timezone and FY25-26 HS mapping vintage UNKNOWN. No country score/rank, stock signal or market response.
- C457 report docs/GCR_CONTINUATION457_RESEARCH_VERIFICATION83_PART1_CHILE_COPPER_ISSUER_FINANCIAL_MATERIALITY_20261205.md; commit 1d3324eb0c2a2afddef58d04f1fc2daadff359bc; blob b4a24443516a271c467d03be345ed924def5ff9f. Reopen only on new official source-specific contract/procurement or TIA receipt/vintage evidence.


## Continuation 458 — CHL procurement coverage / KCL exposure (2026-12-05)
- C425/C457 accepted Chile pair QA, trade overlay and issuer financial materiality reused; no duplicate pair QA or BOP route.
- Codelco official 21-Nov-2025 confirms an earlier 2025 agreement to supply copper concentrates for Mundra. Contract volume/value/term/pricing/delivery and Chile-origin feedstock share remain undisclosed.
- ET 06-Nov-2026 management-call report: KCL had ~50–60% long-term concentrate procurement and another ~20% short-term contracted (~70–80% reported total cover). NSE filing confirms Q2 call audio was submitted; audio not independently transcribed. Not attributable to Codelco or Chile.
- Kaburkaala exploration MoU remains non-binding exploration; no production/output/offtake evidence.
- CHL issuer gate: overall KCL procurement cover REPORTED; Chile-specific volume/value/share UNKNOWN; national HS8 importer allocation NOT_ESTABLISHED; Chile-specific earnings attribution UNKNOWN. No market response or stock signal.
- Report docs/GCR_CONTINUATION458_RESEARCH_VERIFICATION83_PART2_CHILE_COPPER_PROCUREMENT_COVER_AND_KCL_EXPOSURE_20261205.md; commit 87730267c96b6e14dc8b7afb674346fea470505c. PER remains upstream active highest-priority queue blocker; C458 is bounded CHL continuation, not country switch.


## Continuation 459 — PER standardized product/issuer bridge and copper cluster (2026-12-06)
- Reused accepted Peru FY25-26 raw pair QA and existing mapping/classification exception audits. No PASS rerun.
- FY25-26 Import USD8,870.465m / Export USD1,149.132m. Gold 89.30% of Peru import basket; copper concentrate 8.12%. Export leaders: cars, motorcycles, cotton yarn, three-wheelers, coir pith, medicines.
- Hindalco's official copper due-diligence report explicitly includes Peru as sourcing country; no Peru-specific quantity/value disclosed. Adani/KCL Peru sourcing is reported as planned/early-stage, not verified actual shipments. No Peru-specific gold-jeweller issuer exposure.
- CY2025 WITS/UN Comtrade common HS6 copper cluster added; Peru ranks third among listed origins for India at USD668.599m, 12.70% of India total value, behind Chile and Australia. Keep CY2025 HS6 distinct from FY25-26 HS8.
- PER parent remains BLOCKED / NOT_ACCEPTED; receipt/vintage, classification exceptions, source-specific issuer materiality and market panel unresolved. No score/rank/signal.
- Fixed-63 inventory PER status corrected to FILES_FOUND_PAIRING_PASS_MATERIALITY_PARTIAL_PROVENANCE_OPEN.
- C459 report docs/GCR_CONTINUATION459_RESEARCH_VERIFICATION83_PART3_PERU_STANDARDIZED_COUNTRY_PRODUCT_ISSUER_BRIDGE_AND_COPPER_CLUSTER_20261206.md; commit b2c316e82e4045b78fde3e7ada9663ced1c3c07f. PER remains highest-priority queue task.

## Continuation 460 — PER provenance gate / DGCIS mapping version reference (2026-12-06)
- Reused C363 annual pair QA and C459 issuer/product work; no duplicate pairing audit.
- TIA official page links FY25-26 DGCIS mapping to QE_PC_HS_Mapping_2025-26_Final_Sent.xlsx, matching Library filename and existing SHA-256. Link/filename vintage verified; official binary equivalence UNKNOWN. Current TIA live classification uses 2026-27 mapping, so never retrospectively apply it to FY25-26.
- TIA public Data Extraction supports FY25-26, PERU, Import/Export, HS8, Value/Volume and downloadable CSV/XLSX. No historic receipt, query filters, extraction timestamp/timezone or file metadata in Library. TIA disclaimer warns that public portal is analytics, raw data remain DGCI&S and may not be redistributed; figures are provisional, exports FOB/imports CIF.
- Embassy of India Lima independently confirms rounded FY25-26 trade USD10.02bn total / USD1.15bn exports / USD8.87bn imports, matching Library annual values at rounded precision.
- Monthly file has Apr-Feb 11 months; March missing; annual pairs remain PASS, monthly coverage PARTIAL. Parent PER remains BLOCKED/NOT_ACCEPTED pending receipt, complete monthly coverage, mapping exceptions and issuer materiality.
- C460 report `docs/GCR_CONTINUATION460_RESEARCH_VERIFICATION83_PART4_PERU_OFFICIAL_MAPPING_VINTAGE_AND_PROVENANCE_GATE_20261206.md`, commit `f8991c1ba1e3a80a8ca6c73c6f704986caab6f3a`. Next action: user-side public TIA receipt + original exports/metadata; no paid data, contact, CAPTCHA bypass or inference.

## Research Verification 83 — Part 4 / GCR Continuation 461 — Peru HS8 exception materiality and official tariff triage (2026-12-06)
- Mandatory preflight re-read Master Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 inventory, C460 report and Peru Library V3/mapping workbooks. Reused accepted C363 Import 154/154 and Export 2,646/2,646 Value–Quantity sequence QA; no rerun.
- Inspected actual V3 exception tabs. Import: 17 generic OTHER/OTHERS description rows USD3,382,223 and one unit mismatch HS90319000 USD72; total flagged USD3,382,295 (0.0381% of annual imports). Export: 262 description rows USD62,052,843 (248 generic OTHER/OTHERS = USD61,335,624; 14 non-generic = USD717,219), 28 unit mismatches USD7,816,669, one unresolved original 7-digit code 3049900 USD303,465, one missing mapping unit HS90278930 USD563; total flagged USD70,173,540 (6.1067% of annual exports). These are exception exposures, not extra trade.
- Official DGFT schedules independently confirm 3 source-description conflicts: 29309014 source herbicide label vs official L-cystine (USD12); 38089349 source tropical-wood label vs official plant-growth-regulator category (USD1,747); 95030010 source “DOLLS OF WOOD” vs official “Electronic” (USD8,741). Total USD10,500. Original source descriptions retained; no corrections. Remaining 11 non-generic export description mismatches remain REVIEW_REQUIRED; generic OTHER/OTHERS labels remain a separate limitation, not false PASS.
- Unit conflicts remain unresolved; largest is 73082011 towers source KGS vs mapping NOS, USD5,400,719. No unit conversion or replacement. Unresolved 7-digit code not padded; missing mapping unit not imputed.
- Annual pair QA remains PASS; mapping QA remains PARTIAL. Peru parent remains BLOCKED/NOT_ACCEPTED pending source-description/unit/7-digit exceptions, TIA receipt/vintage, missing March and monthly import legs, and issuer materiality. No rank/score/stock signal or 63-country completion claim.
- C461 report `docs/GCR_CONTINUATION461_RESEARCH_VERIFICATION83_PART4_PERU_HS8_MAPPING_EXCEPTION_MATERIALITY_AND_OFFICIAL_TARIFF_TRIAGE_20261206.md`; commit `7f2bfc26b438b069ed8e2578c175058d6b7ea495`. Official references: DGFT Trade Notice 04, Appendix 4RE (2025), Appendix 4R and Trade Notice 11; TIA public extraction. ₹0; fixed 63 and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.

## Research Verification 83 — Part 4 / GCR Continuation 462 — Peru remaining non-generic description tariff review (2026-12-06)
- Reused C363 annual pair QA and C461 exception audit; no PASS rerun. Reviewed all 11 remaining non-generic export description mismatches against official DGFT tariff schedules.
- Three additional confirmed source-description conflicts: HS62045919 source “other fibres” vs official silk-other (USD2,770); HS62149049 source “other textile fibres” vs official cotton scarves-other (USD33,667); HS29336960 source jewellery wording vs Chapter 29 chemical tariff line / Supplementary Note 16 (USD74,368). Combined USD110,805. Together with C461's 29309014, 38089349 and 95030010, six confirmed conflicts total USD121,305. Preserve all original source descriptions; no recoding.
- Seven of the 11 reviewed rows are official-description compatible or generic-compatible (95030020 broad non-electronic toys; 63042000 bed nets; 52085230 shirting; 52085190 generic other; 73082019 OCR O/0 variant; 84439951 cartridges/toners; 72104990 zinc-coated other). HS62043999 USD1,276 remains REVIEW_REQUIRED. Do not convert generic labels to false PASS.
- Peru annual pair QA PASS reused; mapping remains PARTIAL and parent PER remains BLOCKED/NOT_ACCEPTED due six confirmed source-description conflicts, one review row, generic source labels, unit mismatches, unresolved 7-digit code, missing mapping unit, monthly/provenance gaps and issuer attribution. No score/rank/signal or matrix completion claim.
- C462 report `docs/GCR_CONTINUATION462_RESEARCH_VERIFICATION83_PART4_PERU_REMAINING_NON_GENERIC_DESCRIPTION_TARIFF_REVIEW_20261206.md`; commit `79f487b9e2af1a18a41125d510173276e6a124d7`. Official DGFT Notification_ITCHS, Notification 09, Trade Notice 11 and Annexure 39 used. ₹0; fixed 63 and V11.3 invariants unchanged.

## Research Verification 84 — Part 3 / GCR Continuation 467 — Indonesia C373 historical snapshot and current file identity audit (2026-12-07)
- User instruction: pause Peru; no Peru source, file or task was accessed/modified in C467.
- Preflight: re-read current Master Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 inventory, Master Historical Audit 1–84, Library Mother Archive 1–81, C373 and C451. Reused C373; no pair QA rerun.
- C373 baseline retained: IDN Import Value/Quantity 876/997 with 121 quantity-only; Export 831/997 with 166 quantity-only and export country-label variant. C373 report blob SHA 0c0b9adff7994b76b68d7eb7544c24178de169df; exception register blob SHA 71a9471d306cb15274f2612ff74d5a2374ac48bf. Neither records historical four-file raw SHA-256.
- Current Library /INDONESIA exposes one current copy of each of the four files. Current workbook rows (header excluded): Import Value 2,381; Import Quantity 2,381; Export Value 4,434; Export Quantity 4,434. This establishes current row-count parity only; no current Value/Quantity key join or pair QA was run.
- Current raw hashes: Import Value d2a193f83635b6635a661b2c0a4febb63f7841690675985e99f063a81c1d9a78; Import Quantity 3d9c24ff7e0913784f48b9b60500f145b446b0ba8220a9d43f7d1d09ae939bcd; Export Value 8b6dda8e711dd0df2651dfa5e9951bd0bfb05d08abde78a406a9bc9fdaeb8033; Export Quantity 28e86449953491a5fb538cfa65c28431579d917879191baac9eb55740055b1c7. File sizes: 379,022; 229,424; 696,617; 415,617 bytes respectively.
- Library listing metadata dates the four current files to 2026-12-01 04:37 UTC; no previous version ID/current-version history surfaced. Exact C373 raw workbook bytes were not found in bounded Library/GitHub search. Therefore the historical-to-current version change and cause remain UNKNOWN / NOT_RESOLVED. A different snapshot/extraction version is a plausible explanation, not a proven cause.
- Do not erase C373 121/166 exceptions or infer current pair PASS from equal row counts. Historical C373 pair status remains FAIL/PARTIAL; current pair status NOT_RETESTED / NOT_CERTIFIED; provenance/receipt/timestamp/mapping vintage remain UNKNOWN.
- C467 report docs/GCR_CONTINUATION467_RESEARCH_VERIFICATION84_PART3_INDONESIA_C373_HISTORICAL_SNAPSHOT_AND_CURRENT_FILE_IDENTITY_AUDIT_20261207.md; report commit 199115181b130498d226238f28f00a780d1365cd.
- Fixed-63 inventory IDN row updated to preserve old C373 exception counts and add current four-file row counts/hashes; inventory commit 8753acda2b16d9b5707ae936d65e9ab6dfef2649.
- Next: if C373 exact raw bytes/hash manifest or official TIA/DGCIS receipt becomes available, compare versions before any new pair QA. Otherwise preserve C373/current snapshots separately and proceed to the next highest-priority non-Peru unfinished fixed-63 task after fresh preflight.
- ₹0; free official/public sources only; no synthetic rows, inferred correction, country switch, pair QA rerun, score/rank/stock signal or production change; fixed 63 and all V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.

## Research Verification 84 — Part 3 / GCR Continuation 468 — Indonesia current snapshot exact Value–Quantity QA (2026-12-07)
- C468 is a new current-snapshot audit justified by the hash-identified four-file snapshot captured in C467; it is not a rerun of C373. Peru remains paused and was not accessed.
- Current snapshot exact literal HS Code joins: Import 2,381/2,381 PASS; Export 4,434/4,434 PASS. Zero unmatched codes, duplicate keyed rows, shared-code description mismatches, blank HS codes, blank descriptions or country-label mismatches.
- One blank Import Quantity Unit Name remains REVIEW; Export Quantity blank units 0. Strict numeric HS8: Import 2,310/2,381 (71 non8); Export 4,339/4,434 (95 non8). No padding, truncation, fuzzy match, parent substitution, source mutation or unit conversion.
- Raw SHA-256 manifest: Import Value d2a193f83635b6635a661b2c0a4febb63f7841690675985e99f063a81c1d9a78; Import Quantity 3d9c24ff7e0913784f48b9b60500f145b446b0ba8220a9d43f7d1d09ae939bcd; Export Value 8b6dda8e711dd0df2651dfa5e9951bd0bfb05d08abde78a406a9bc9fdaeb8033; Export Quantity 28e86449953491a5fb538cfa65c28431579d917879191baac9eb55740055b1c7.
- C373 historical snapshot remains separate: Import 876/997 with 121 quantity-only; Export 831/997 with 166 quantity-only and country-label variant. Historical raw hashes/bytes not recovered; root cause of historical/current snapshot change UNKNOWN. Do not retroactively promote C373 to PASS or erase its exceptions.
- Current Indonesia pair gate: PASS for this hash-identified current snapshot only; strict HS8 PARTIAL; provenance/receipt/extraction timestamp/effective FY25-26 mapping vintage UNKNOWN; Indonesia FULL_PASS and GCR score/rank NOT_AUTHORIZED.
- C468 report docs/GCR_CONTINUATION468_RESEARCH_VERIFICATION84_PART3_INDONESIA_CURRENT_SNAPSHOT_EXACT_PAIR_QA_20261207.md; report commit 8e4bff9a86b1349227e153638fcf13e6fec2cbfc. C467 report commit 199115181b130498d226238f28f00a780d1365cd.
- Fixed-63 IDN row updated to distinguish C468 current pair PASS from C373 historical FAIL/PARTIAL; inventory commit 249938bb6c5a7c73e7eb95e6ba23f4511cd74c22.
- Next: preserve both snapshots separately; no pair QA rerun unless raw bytes/source version changes. Select next highest-priority non-Peru unfinished task after fresh preflight. ₹0; free official sources; fixed 63 and V11.3 invariants unchanged; UNKNOWN neither PASS nor FAIL.

## Continuation 469 — Research Verification 84 Part 4: CHN SAFE financial-account sign crosswalk (2026-12-07)
C469 (2026-12-07): SAFE official SDDS Metadata §2.4.3 (https://www.safe.gov.cn/en/file/file/20250103/c70d7033b716450f93f2991973d1cc2f.pdf) explicitly states China’s financial account uses BPM5 sign convention despite BPM6 framework: net increase in financial assets / net decrease in liabilities negative; net decrease in assets / net increase in liabilities positive. Reused IMF Q2 exact rows A_NFA_T +48,794.459104 USDm and L_NIL_T +43,286.600714 USDm; SAFE Q2 published assets -48,800 USDm, liabilities +43,300 USDm (USD100m increments). Apply SAFE asset = -IMF asset; liability = +IMF liability. Residuals 5.540896 and 13.399286 USDm, both within ±50 USDm rounding. Asset sign crosswalk and both rounded dual-leg comparisons PASS. Same-vintage/revision remains PENDING; detailed SAFE XLSX bytes/hash/unrounded rows remain NOT_CAPTURED; CHN FULL_PASS=NO; aggregate NOT_AUTHORIZED. Q3 release contains no distinct revised Q2 pair; no IIP stock substitution. C469 report commit 5029339ca88c221e8caa1c0e9c2c0f37eb2b9897; report blob e400a6a6ac68501d570de69c83b894486247d6c1. Peru remains paused; no IMF re-query or cohort rebuild; ₹0; all production invariants unchanged.
Duplicate prevention: do not repeat IMF exact-key retrieval, SAFE Q2 abridged table extraction, Q3 aggregate recheck, same SAFE XLSX endpoint, or CHN product/issuer overlay. Reopen only on a genuinely new official source/version, raw workbook bytes, or observation-specific revision/vintage metadata. Peru is paused by user instruction.


## Research Verification 85 — Part 1 / GCR Continuation 470 (2026-12-08)
- C470 re-read the current Master Ledger, GCR Priority Queue, Historical Task Registry, fixed-63 cohort, current national matrix, India Trade Exposure Priority Overlay and C467/C468/C469 controlling reports. No IMF re-query, cohort rebuild, repeated pair QA, workflow dispatch or production change.
- SAFE Data and Statistics index lists the 29-Sep-2026 “time-series data of Balance of Payments of China” entry, but following it resolves to the same already-known XLSX locator. No distinct transfer route, raw bytes, workbook contents or hash captured. SAFE Q3-2026 preliminary release (13-Nov-2026) has Q3 and first-three-quarter totals, not a distinct revised Q2 portfolio A/L pair. SAFE SDDS metadata §4.1.1 gives general quarterly revision timing as next year's Q4 BOP; this is not observation-specific revision evidence.
- CHN sign crosswalk and rounded dual-leg comparisons remain PASS (residuals USD5.540896m / USD13.399286m within ±USD50m); same-vintage PENDING/UNKNOWN; detailed XLSX bytes/hash/unrounded rows NOT_CAPTURED; FULL_PASS NO; aggregate NOT_AUTHORIZED. Do not retry the same SAFE XLSX endpoint, re-query IMF, back-solve Q3 or substitute IIP stocks.
- Priority preflight: IDN is Tier 1/in-cohort but C193 closed the same-vintage route after no later IMF vintage was found; C186 BI Q2 revision remains mismatched to the 19-Nov IMF archive. C467/C468 trade snapshot work does not change the BOP gate. MYS is Tier 2; C299's general DOSM revision policy and Q2 net corroboration do not establish observation-specific vintage. Other reviewed countries retain their recorded limitations; out-of-cohort Tier 1 names stay outside the denominator.
- Bounded result: no new distinct official route found for checked IDN/MYS candidates; this is not a claim that all 63 routes are exhausted. Next-country selection remains OPEN pending a full remaining-cohort matrix/registry/queue route-history scan. No forced country selection.
- Report: docs/GCR_CONTINUATION470_RESEARCH_VERIFICATION85_PART1_CHINA_SAFE_REVISION_ROUTE_AND_NEXT_COUNTRY_PREFLIGHT_20261208.md; report commit 45dc23ffd36d3528f7db9cd38ae508a46e20d8dc; report blob dff8863f91913cd675a255852040b3cc86d1f5f8.
- ₹0; fixed 63 cohort and all production invariants unchanged; UNKNOWN neither PASS nor FAIL; no PR merge or production integration.


## C497 duplicate-prevention / task registry entry (2026-12-08)
- Completed bounded UAE crude trade-to-issuer-market bridge using exact four Library FY25-26 workbooks, C492 accepted pair QA, C485/C490 existing event study and C495 9-row market-adjusted returns.
- Do NOT rerun: UAE Import Value/Quantity 12/12 pair QA; C492 strict-HS8 audit; C485/C490 event-study/H0 reconciliation; C495 RBI turnover/confounder audit; C497 arithmetic totals and existing 9-row return aggregation.
- New C497 evidence: HS27090010 India imports from UAE USD15.11732008bn / 27.316298328bn KGS. HPCL Murban, IOC Abu Dhabi Murban/Upper Zakum/ADNOC and BPCL Upper Zakum procurement-channel evidence. Issuer-level share/tonnage of national trade remains UNKNOWN. Event response heterogeneous and descriptive only.
- TIA UAE receipt remains NOT_CAPTURED; do not claim workbook bytes/hash are a TIA extraction receipt.
- Next unique task: audit public issuer disclosures for UAE/Middle East sourcing share/volume, refinery throughput, crude costs/inventory and product cracks; match disclosure period to event windows. No pro-rata attribution from national HS8 totals. If disclosures do not identify UAE exposure, retain UNKNOWN and close that avenue without inference.
- Report commit 82b2acaec6f3566d0d3583dcda718bff2ed74a45; data commit 4e9361121dbfb0514475fa18b406521dfd224d72.
- UAE remains outside fixed-63 denominator. ₹0; official/free only; no synthetic values, paid source, external contact, CAPTCHA bypass or production change.


## C498 duplicate-prevention / task registry entry (2026-12-08)
- Completed bounded HPCL/IOC/BPCL issuer financial materiality audit for UAE crude lane.
- Do NOT repeat: HPCL FY26 throughput/GRM/grade diversification extraction; IOC Q2 FY27 24% Middle East / 87% spot sourcing and 18.1 MMT throughput / $18.52 net SAED GRM extraction; BPCL Q2 FY27 Abu Dhabi 17% procurement mix / inventory / throughput / GRM extraction; C498 cross-issuer comparison and event-exposure matching gate.
- Preserve distinctions: HPCL UAE annual share UNKNOWN; IOC 24% is Middle East, not UAE; BPCL 17% is Abu Dhabi-origin Q2 crude procurement mix, not annual share and not tonnage. No pro-rata HS8 allocation.
- No matched issuer × event-date UAE exposure panel; causal stock attribution NOT_AUTHORIZED. Do not repeat C497 event-study or C495 RBI turnover audit.
- Remaining dependencies: TIA UAE extraction receipt + exact query payload + timestamp/timezone + download receipt/official response manifest; new issuer-published UAE grade/cargo volumes and matched dates; only then reopen event linkage.
- C498 report commit b40efde576abdd03d2213ed5fe99700bb107b1a4; dataset commit 0def57d5cfd244503ab1372c632a8820f78c6f0c.
- ₹0; official/free only; no production integration, no fixed-63 denominator changes, no invariant changes.


## C499 duplicate-prevention / task registry entry (2026-12-08)
- Bounded UAE provenance and issuer equity-cargo reconciliation complete; acceptance PARTIAL.
- New source evidence: BPRL FY26 Lower Zakum equity-oil entitlement 4.30m barrels (BPCL wholly owned subsidiary); BPRL FY25 report records BPCL Group refineries accessed 2.77m barrels Das Blend equity oil in FY25; IOC-linked 50:50 Urja Bharat JV has UAE Ruwais PCA equity-oil rights, but no attributable production/lifted volume disclosed.
- Do NOT repeat C497 HS8 totals/pair QA, C492 strict-HS8 audit, C485/C490 event study, C495 return audit, C498 issuer financial materiality audit, or the C499 bounded Library TIA search unless new files/version/paths become available.
- TIA receipt/filter payload/timestamp-timezone/download receipt/official response manifest NOT_LOCATED in bounded search; do not equate source workbook hashes with TIA receipt. HPCL annual UAE quantity UNKNOWN; BPCL 4.30m barrels is entitlement not actual event-date cargo; IOC JV rights not quantified production.
- No matched issuer × event-date cargo panel; causal attribution NOT_AUTHORIZED. Next gates: original TIA receipt, cargo lifting/destination/date evidence, HPCL issuer volume; reopen event linkage only after matched exposure.
- Report commit 4418893dbb140ceb5ddcd01a2c5a2ee17bd4cdc5; dataset commit d32d0d8e48c0ad3db74507d9321f7427f51ee913. UAE outside fixed-63; ₹0; all production invariants unchanged.


## C500 duplicate-prevention / task registry entry (2026-12-09)
- C500 bounded Library/source audit completed; acceptance PARTIAL.
- New checked evidence: UAE Library folder `/GCR Trade Data/United Arab Emirates` has four FY25-26 import/export Value/Quantity workbooks but no separate TIA receipt/manifest/payload/timestamp/download receipt in that inspected folder. BPRL FY26 Lower Zakum entitlement 4.30m barrels is not actual lifting or refinery delivery. IOC UBPL FY26 discoveries and Ruwais development do not prove IOC-attributable production/cargo. HPCL FY26 throughput 26.04 MMT does not identify UAE sourcing share.
- Do NOT repeat C497/C498/C499 issuer audits, C492 UAE HS8 pair QA, C485/C490 event study or C495 9-row event-return panel. Reopen only on new source/version or exact cargo/TIA receipt evidence.
- TIA NOT_CAPTURED; BPCL actual lift/delivery UNKNOWN; IOC attributable production/cargo UNKNOWN; HPCL annual UAE quantity UNKNOWN; issuer×event-date cargo panel NOT_AVAILABLE; causal attribution NOT_AUTHORIZED.
- Report commit `3824878d3844bdd1c3724bdd87ed88a827697c4f`; dataset commit `cdb9ee8b9fde1444c5013a2b6760d31a25e9f04b`. GCR remains PARTIAL / NOT_ACCEPTED. ₹0; UAE outside fixed-63; invariants unchanged.


## C502 duplicate-prevention / task registry entry (2026-12-09)
- Completed bounded IOC/Urja Bharat actual-production/lifting/UAE-to-India cargo reconciliation.
- New checked evidence: BPCL FY26 annual report reports Ruwais FDP approval, FEED completion 27-Mar-2026, ADNOC Early Production approval, Early Production System procurement ongoing and first oil forecast Q3 2026. Current BPRL page still says development underway/pilot production expected shortly. Treat Q3 forecast as elapsed but actual status unconfirmed.
- IOC discovery well flows at Shilaif/Habshan are not commercial production. IOC NSE RPT records USD11m transfer to UBPL as equity contribution (funding only). EIL report's Ruwais FEED/PMC assignment proves engineering activity only. Q2 FY27 IOC transcript searched with no Ruwais/Urja/Abu Dhabi matches.
- Do NOT repeat C499/C500 JV/PCA/discovery audit, C501 BPCL cargo audit, UAE HS8 pair QA, C485/C490 event study or C495 return panel absent new evidence.
- Actual UBPL production and IOC attributable volume UNKNOWN; actual lift UNKNOWN; UAE-to-India cargo/BOL NOT_AVAILABLE; India port/refinery receipt UNKNOWN; event-date exposure NOT_AVAILABLE; causal attribution NOT_AUTHORIZED.
- Report commit `4c674e6ab6300d9f33f8cf3ec874a3193ab6aedc`; dataset commit `d064d85b4e60b6ae0266aaa679112300ed551ff9`. GCR remains PARTIAL / NOT_ACCEPTED. ₹0; UAE outside fixed-63; invariants unchanged.


## C503 duplicate-prevention / task registry entry (2026-12-09)
- Completed bounded public-source check for Ruwais EPS commissioning, first oil and UAE-to-India cargo traceability.
- New/current check: BPRL official Operations page still says Ruwais development underway and pilot production expected shortly. BPCL FY26 report says ADNOC approved Early Production request, EPS procurement ongoing, first oil anticipated Q3 2026. The forecast window has elapsed; no achieved commissioning or first-oil record confirmed. Lower Zakum production must not be used as Ruwais proxy; IOC discovery-well test flows are not commercial production.
- Do NOT repeat C499–C502 ownership/PCA/discovery/FDP/FEED/issuer/cargo work, UAE HS8 pair QA, C485/C490 event study or C495 return panel absent a new source/version.
- Nomination/lifting UNKNOWN; cargo grade/quantity/loading terminal/date NOT_AVAILABLE; vessel/BOL NOT_AVAILABLE; UAE export NOT_LOCATED in bounded review; India discharge UNKNOWN; refinery receipt UNKNOWN; issuer×event-date exposure NOT_AVAILABLE; causal attribution NOT_AUTHORIZED.
- Report commit 32c763bc49660ad7eac6b74085143830dfdbea54; dataset commit 5878c1315d9c95df51aa613a751a031574d788bf. C503 acceptance PARTIAL; GCR remains PARTIAL / NOT_ACCEPTED.
- Reopen only on new official commissioning/production/cargo/port/refinery evidence with traceable dates, grade, quantity, cargo ID, vessel/BOL and issuer attribution. ₹0; official/free only; UAE outside fixed-63; invariants unchanged.


## C504 duplicate-prevention / task registry entry (2026-12-09)
- Completed bounded recheck of new official issuer evidence for Ruwais EPS and UBPL first oil/cargo status.
- New IndianOil FY2025-26 Annual Report evidence confirms two discoveries in Abu Dhabi Onshore Block 1 through UBPL (Shilaif unconventional; Habshan conventional) only; it does not confirm Ruwais EPS commissioning, Ruwais first oil or cargo.
- Current BPRL Operations page still states development underway/pilot production expected shortly. No dated commissioning/start-up, measured first-oil volume, nomination/lifting, cargo grade/quantity/loading, vessel/BOL, UAE export, India discharge or refinery receipt was located in this bounded recheck.
- Do NOT repeat C499–C503 ownership/PCA/discovery/FDP/FEED/cargo work, UAE HS8 pair QA, C485/C490 event study or C495 event-return panel absent a new source/version.
- C504 status: bounded recheck COMPLETE; acceptance PARTIAL; EPS commissioning NOT_VERIFIED; Ruwais first oil UNKNOWN/NOT_CONFIRMED; cargo chain NOT_LINKED; issuer×event-date exposure NOT_AVAILABLE; causal attribution NOT_AUTHORIZED. C495 remains DESCRIPTIVE_ONLY.
- Report commit 3841feea86ec7081b991a4e4a78c4af190e0e87b; dataset commit 57d721c55c608a642347644afb72caf63c09437b. Next trigger: new dated official commissioning/production or traceable cargo/terminal/customs/port/refinery record with issuer attribution.
- ₹0; official/free only; UAE outside fixed-63; no BOP/FX queue reorder; all production invariants unchanged. UNKNOWN neither PASS nor FAIL.


## C505 duplicate-prevention / task registry entry (2026-12-09)
- Completed project-identity disambiguation for the two similarly named UAE Ruwais developments.
- UBPL/BPRL/IndianOil Onshore Block 1 Ruwais is the crude-oil/equity-oil project. ADNOC Ruwais Diyab is a separate unconventional natural-gas development announced with FID on 2-Nov-2026 and gas output forecast from 2029. Ruwais Diyab is NOT eligible evidence for UBPL crude EPS commissioning, first oil or cargo.
- BPRL current official page still says Ruwais development underway/pilot production expected shortly; actual first-oil date/volume remains UNKNOWN. Cargo chain remains NOT_LINKED.
- Do NOT repeat C499–C504 ownership/PCA/FDP/FEED, discovery, cargo or event-return work absent a new source/version. New task scope was identity collision prevention only.
- C505 identity QA COMPLETE / PASS for this narrow control; GCR remains PARTIAL / NOT_ACCEPTED. Report commit 01c65c13d4f9325972f0eb44b9d81e43c8e0f400; dataset commit 946ef27e5c33a8ccde448cf1f9c4a9fa828d2186.
- Next valid trigger: a dated official record explicitly identifying UBPL / Onshore Block 1 / Ruwais Field and achieved crude-oil production or cargo chain. ₹0; fixed-63 and all invariants unchanged.


## C506 duplicate-prevention / task registry entry (2026-12-09)
- Completed bounded official catalyst and preliminary market-response audit for Chile copper → Codelco → Kutch Copper → Adani Enterprises (NSE ADANIENT).
- Official event: Codelco release dated 11-Nov-2026; Adani NSE filing 12-Nov-2026 08:22:23 IST; Kaburkaala MoU is strategic exploration only, not a producing mine or contracted supply volume.
- Reused C425 Chile HS8/supply-chain bridge and C457 AEL Copper segment materiality. Do NOT repeat four-file pair QA, copper basket sums, Codelco/KCL relationship audit or AEL Q2/H1 FY27 segment extraction absent a new source/version.
- Preliminary secondary ADANIENT OHLCV observations show event/H+1/H+3/H+5 cumulative returns from 11-Nov close of +0.995%/-0.976%/+1.127%/-0.420%; event-day volume lower by 30.46% vs prior session. Secondary data are diagnostic only and not accepted as raw NSE.
- Exact Codelco publication time/timezone unknown; alternative pre-event baselines 10-Nov and 11-Nov required. Official NSE raw OHLCV, Nifty Metal/Nifty50, copper benchmark, RBI/FBIL and FPI/DII raw event panel NOT_CAPTURED; market-adjusted/abnormal return NOT_TESTED; causal impact NOT_AUTHORIZED.
- C506 bounded audit COMPLETE / acceptance PARTIAL. Report commit 493745081936acdd5b05ac288f9c346b86a26d44; dataset commit d6b2adf8a117b29c45c07d7caa715058f0d0a3b4.
- Reopen only on new official raw market/commodity/FX data or new binding development/offtake/production milestone. ₹0; fixed-63 and frozen invariants unchanged; UNKNOWN neither PASS nor FAIL.


## C507 duplicate-prevention / task registry entry (2026-12-09)
- Completed bounded cross-market confounder and relative-return reconciliation for Chile copper / Codelco–KCL Kaburkaala exploration MoU / ADANIENT.
- New: Westmetall LME cash diagnostic 12→19 Nov -8.328% (secondary); NSE FBIL USD/INR display 93.7650 (12-Nov) → 94.1997 (13-Nov), +0.464% (reference fixing, not interbank OHLC); DIPAM official Market Monitor 13-Nov and 19-Nov NIFTY50/NIFTY METAL closes; DIPAM 19-Nov FII/DII summary for 12–18 Nov.
- From 12-Nov ADANIENT close anchor ₹2,741.50: H+1 -1.951%, H+3 +0.131%, H+5 -1.401%. Simple excess vs NIFTY50/NIFTY METAL: H+1 -1.339pp/-0.975pp; H+3 -0.217pp/+2.028pp (secondary benchmark values); H+5 -2.250pp/+2.301pp (DIPAM index summaries; ADANIENT secondary). No beta-adjustment, abnormal-volume test or causal estimate.
- Do NOT repeat C425 HS8 pair/supply chain, C457 issuer financial materiality, C506 catalyst identity/price window, or C507 commodity/FX/benchmark/flow reconciliation absent a new source version or raw-file payload.
- Official NSE CM-UDiFF and Nifty Indices CSV bytes/hashes, FBIL CSV payload/hash and official LME raw data NOT_CAPTURED. Causal impact NOT_AUTHORIZED; C507 acceptance PARTIAL.
- Report commit a3540a83ad9bd8f1fc6eadc4d017ec9a17976c43; dataset commit 5d67715026ad17e35a106f55896bc957bb6ae35b. Next valid action C508: raw official data retrieval/read-back, SHA-256, schema/row QA, then adjusted event study.
- ₹0; Chile fixed-63; all frozen invariants unchanged; UNKNOWN neither PASS nor FAIL.


## C508 duplicate-prevention / registry entry (2026-12-09)
- Completed official source route discovery and acquisition-gap audit for the Chile copper/ADANIENT event window. No official NSE CM-UDiFF or Nifty CSV bytes, no FBIL CSV payload/hash, and no official LME dated payload were captured.
- FBIL page-visible values 11–13 Nov retained as display-only reference-rate evidence; no raw CSV admission. Westmetall remains secondary only.
- Do NOT repeat C425/C457/C506/C507. Next valid task is payload retrieval plus byte-preserving SHA-256/schema/row QA, followed by beta-adjusted event study and 20-session abnormal-volume test.
- C508 execution PARTIAL; raw-data acceptance NOT_ACCEPTED; causal attribution NOT_AUTHORIZED. Report docs/GCR_CONTINUATION508_CHILE_COPPER_OFFICIAL_RAW_MARKET_DATA_ACQUISITION_GAP_AUDIT_20261209.md commit a879a4089d688b35f26b741c30839d382e88ec55; dataset data/gcr/GCR_C508_CHILE_COPPER_OFFICIAL_RAW_DATA_ACQUISITION_STATUS_20261209.csv commit 949bc6f3e3b56906976e7519590b42a0fb21bec9. ₹0; fixed-63 and frozen invariants unchanged.



## C511–C515 GCR five-run validation sprint — duplicate-prevention registry (2026-12-10)
- User-approved scope: exactly five bounded phases. C511 existing-evidence triage/single-chain selection; C512 issuer-specific trade/commodity exposure; C513 actual transaction/cargo/production linkage; C514 official raw event-window market validation (only after upstream gates); C515 end-to-end verdict and continue/pause/redesign.
- Reuse C425/C457/C489/C506–C508. Do not repeat HS8, issuer financial extraction, source-route checks or preliminary event calculations absent new source version/raw payload or explicit discrepancy.
- Candidate chain must be selected by evidence gates; do not preselect Chile or UAE solely by narrative. If no candidate meets minimum gate, record NO_QUALIFIED_CHAIN.
- Historical 62.5% and country capture 46.03% are distinct non-overall measures; overall GCR completion NOT_COMPUTABLE / NOT_CERTIFIED. Latest fixed-63 matrix 29 DATA_CAPTURED, 14 SOURCE_FOUND, 20 BLOCKED; 0 vintage PASS, 0 FULL_PASS.
- Conversation-level RBI/NIFTY file QA is not GitHub evidence acceptance; source provenance, exact calendar audit artifact and independent OHLC reconciliation remain pending.
- Each phase <=10-minute target, ₹0/free official only, no synthetic data, UNKNOWN neither PASS nor FAIL, fixed cohort and production invariants unchanged. No dispatch/merge/production integration without explicit approval.
- Plan report: docs/GCR_FIVE_RUN_VALIDATION_SPRINT_DECISION_AND_CONTINUITY_20261210.md; commit 61d9c65830f56cd42439fddf2abc4b85da6c5fde.
- Next admissible task: C511 evidence triage and chain selection.


## C511 duplicate-prevention registry entry (2026-12-10)
- Reused C425/C457/C458/C489/C506–C508; no HS8 pair QA, issuer segment extraction, UAE trade extraction, or preliminary event calculation repeated.
- Comparative outcome: NO_QUALIFIED_CHAIN. Chile remains strongest official issuer-linkage lead but lacks verified shipment/cargo and accepted raw event-window panel. UAE reported cargo purchases remain secondary; issuer-primary procurement and cargo-to-refinery linkage absent.
- Do not start C512 until a new admissible evidence item closes the issuer-specific transaction/shipment gap; C514 additionally requires accepted official raw market/index data and timestamps.
- Report: docs/GCR_CONTINUATION511_EVIDENCE_TRIAGE_AND_CHAIN_SELECTION_20261210.md; commit 4c42e1f4d811fb997a4034437fb405e3902f18a6. ₹0; UNKNOWN neither PASS nor FAIL; fixed-63 and production invariants unchanged.


## C512 precondition recheck registry entry (2026-12-10)
- Reused C511/C489 and Library GCR_UAE_EVENT_MARKET_ADJUSTED_RETURNS_20261208.csv; no duplicate market calculations. The 9-row CSV is descriptive stock/index-relative return data, not procurement evidence.
- Official-source recheck: Adani/Codelco Kaburkaala MoU remains exploration-only; KCL global supplier agreements have no Chile-specific allocation; HPCL/IOC public pages do not identify the specific UAE cargoes or receipt chain. No new qualifying issuer-primary transaction evidence located.
- C512 NOT_STARTED / HOLD; C511 NO_QUALIFIED_CHAIN unchanged. Do not proceed to C513/C514 until new primary transaction/shipment evidence closes the gate.
- Report docs/GCR_CONTINUATION512_ISSUER_EXPOSURE_GATE_RECHECK_HOLD_20261210.md; commit 6b5735553711e22a8a6fb285ced5482e456eba75. No PASS work repeated; ₹0; fixed-63/production invariants unchanged.


## C512-B duplicate-prevention registry entry (2026-12-10)
- Reused C511/C512-A/C489/C457/C506–C508 and existing Library event panel; no HS8, financial extraction or event-return recalculation repeated.
- New primary counterparty source: Codelco official 1-Apr-2025 release confirms agreed copper-concentrate supply to Kutch Copper from 2025; official 21-Nov-2025 Codelco release identifies its later exploration MoU as continuation of that earlier supply announcement.
- Qualitative supplier–buyer–commodity–destination/timing subtest PASS. Quantitative issuer exposure, executed terms and shipment/cargo identifiers UNKNOWN; C512 phase NOT_ACCEPTED. C511 NO_QUALIFIED_CHAIN remains unchanged; C513/C514 HOLD.
- Report docs/GCR_CONTINUATION512B_CODELCO_KCL_OFFICIAL_SUPPLY_CONFIRMATION_20261210.md; commit 63dd6847bced6e66ce9a91ca48e0742dcdf1b2e4. Next task C512-C: search primary sources for tonnes/grade/period or first shipment IDs; stop at 10 minutes. No duplicate calculations; ₹0; fixed-63/frozen production invariants unchanged.
