# GCR Continuation 360 — Uruguay Library HS8 trade-pair audit and fixed-63 inventory delta
Date: 2026-12-02 (Asia/Kolkata)
Scope: Research-only India–Uruguay merchandise HS8 data QA; fixed 63-country cohort unchanged.
Decision: Uruguay Library trade pair partially accepted; export Value–Quantity pair FAIL; issuer transmission NOT_ESTABLISHED; no ranking or stock signal.

## 1. Mandatory continuity preflight and selection
- Re-fetched current main-branch Master Continuity Ledger, GCR Master Priority Queue, 63-country Historical Task Registry, fixed 63-country Q2-2026 cohort and India Trade Exposure / Indian Equity Market Country Priority Overlay.
- Re-read C356–C359. Existing accepted Peru import/export pairing (C353), mapping raw-hash/code-presence audit (C355) and Peru mapping-vintage boundary (C359) are reused; no accepted PASS work was repeated.
- Immutable cohort CSV `docs/evidence/imf_bop_emde_20261119/coverage_qa/2026Q2_both_legs_candidate_cohort.csv` remains 63 rows / 63 unique country codes, SHA-1 `31f5bfe5adb59f4c1a139b6d8c54b5ad9fb672c8`. URY (Uruguay) is a cohort member. No membership or denominator change.
- The Library has new 02-Dec country-named uploads beyond the prior C359 bounded Peru review. Uruguay was selected for a bounded fresh-data audit because all four country-specific files are now present. This is a Library evidence delta, not a claim that the active Peru mapping-vintage blocker has been resolved or that the research-priority tier has changed.
- Current repository research-only priority policy remains 40/25/20/10/5. No normalized 63-country score is calculated before comparable cohort coverage is certified.

## 2. Exact Library inputs inspected
All four files are under the country-specific `/URUGUAY` folders:
- `/URUGUAY/IMPORT_HS8/URUGUAY_IMPORT_HS8_VALUE_INR_USD_2026-12-02.xlsx`
- `/URUGUAY/IMPORT_HS8/URUGUAY_IMPORT_HS8_QUANTITY_2026-12-02.xlsx`
- `/URUGUAY/EXPORT_HS8/URUGUAY_EXPORT_HS8_VALUE_INR_USD_2026-12-02.xlsx`
- `/URUGUAY/EXPORT_HS8/URUGUAY_EXPORT_HS8_QUANTITY_2026-12-02.xlsx`
- Workbook fields identify Country Name = URUGUAY and provide HS Code, description, monthly FY2025-26 INR/USD values, plus selected FY2026-27 fields; quantity workbooks include Unit Name and monthly quantities.
- No original source URL, portal filter/extraction receipt, download timestamp inside the workbooks, or mapping-vintage evidence was found in the country folder. Therefore provenance/vintage acceptance remains PARTIAL even where the pair itself passes.

## 3. Pair QA — import and export remain separate
### IMPORT
- Value rows: 81; Quantity rows: 81.
- Country identity: all rows in both files = URUGUAY.
- HS-code + description + country sequence: exact match; 81 common codes; zero duplicates on either side; zero value-only/quantity-only codes; zero description mismatches.
- Strict 8-digit HS: 80/81 in both files. One 7-digit source code `4041020` is retained unchanged in both files; no padding or guessed correction.
- Pair result: **PASS for Value–Quantity key/description alignment**; HS8 structure **PARTIAL** due to the retained 7-digit code; source provenance/vintage **NOT_ACCEPTED**.

### EXPORT
- Value rows: 802; Quantity rows: 996.
- Country identity: all rows in both files = URUGUAY.
- Common HS codes: 802; zero duplicates in either file; zero value-only codes; **194 quantity-only HS codes**; zero description mismatches among the 802 common codes.
- Strict 8-digit HS: Value 781/802; Quantity 970/996. The same 21 seven-digit codes appear in Value and Quantity, with five additional 7-digit codes in Quantity; source codes are retained unchanged.
- Pair result: **FAIL / NOT_ACCEPTED** because the Quantity file contains 194 HS codes without a corresponding Value row. Do not use this export pair for a comparable country product ranking until reconciled against the original source/filter and the correct Value extract.

## 4. FY2025-26 value-file profile — provisional, not an accepted country ranking
The following totals are computed from the twelve FY2025-26 monthly USD columns in the Library Value workbooks. They are not independently reconciled to a portal receipt or bilateral official aggregate and must remain provisional.

| Direction (India perspective) | FY2025-26 value-file total |
|---|---:|
| India imports from Uruguay | USD 289.547124m |
| India exports to Uruguay | USD 143.641618m |
| Combined | USD 433.188742m |
| Derived merchandise balance | -USD 145.905506m |

### India imports from Uruguay — largest FY2025-26 Value-file lines
| HS8 | Description (source wording) | USD m | Share of import Value-file total |
|---|---|---:|---:|
| 27090010 | PETROLEUM CRUDE | 137.130 | 47.36% |
| 44032110 | SAW LOGS AND VENEER LOGS | 72.438 | 25.02% |
| 44032190 | OTHER | 38.630 | 13.34% |
| 23012019 | OTHER FISH, MEAL, UNFT FOR HUMAN CONSUMPTION | 10.913 | 3.77% |
| 44039800 | OF EUCALYPTUS (EUCALYPTUS SPP.) | 7.599 | 2.62% |
- Import top-10 concentration: 97.13%. Crude petroleum and the two leading wood-log lines together are highly concentrated in the raw Value-file profile. This is a product exposure observation, not proof of named Indian-company sourcing.

### India exports to Uruguay — largest FY2025-26 Value-file lines
| HS8 | Description (source wording) | USD m | Share of export Value-file total |
|---|---|---:|---:|
| 87032291 | MOTOR CAR 1000cc–1500cc, spark-ignition | 41.611 | 28.97% |
| 15159091 | OTHER FIXED VEGETABLE OILS OF EDIBLE GRADE | 28.294 | 19.70% |
| 87032191 | MOTOR CAR <=1000cc, spark-ignition | 10.580 | 7.37% |
| 63053200 | FLEXIBLE INTERMEDIATE BULK CONTAINERS | 6.252 | 4.35% |
| 38089362 | PETHIDINE(INN) INTERMEDIATE AND ITS SALT | 4.258 | 2.96% |
- Export top-10 concentration: 70.13%. The export Value–Quantity pair remains failed; these Value-only lines are descriptive leads and are not accepted for the 63-country comparable product matrix.

## 5. India listed-company transmission gate
- Plausible sector channels for further issuer-level testing: crude/petroleum refining and marketing; paper/wood products; animal-feed/fishmeal; auto exports; edible oils; pharma/chemicals; industrial equipment and packaging.
- No issuer is assigned to a country HS8 line from commodity similarity alone. No reviewed evidence in this bounded audit proves an Indian listed issuer's Uruguay-specific shipment/counterparty, sourcing share, subsidiary revenue, order book, margin materiality or dated catalyst.
- Company/sector transmission: **NOT_ESTABLISHED**. Synchronized NSE price-volume, sector relative strength, USD/INR, crude/wood/edible-oil/commodity, India VIX and final FPI/DII confirmation: **NOT_CAPTURED**.
- 1–5 trading-session market edge: **UNKNOWN / NOT_RANKED**. No buy/sell call, no GCR normalized score, no production factor admission.

## 6. Fixed-63 inventory and queue impact
- This audit proves that a new Uruguay country folder has four files, but only the IMPORT Value–Quantity pair passes key alignment; EXPORT Value–Quantity fails due to 194 quantity-only codes.
- It does not prove all-63 Library completeness. The recent Library contains overlapping aliases, duplicate root uploads, country folders outside the fixed cohort and combined workbooks. Folder presence or four filenames alone is not a four-file acceptance.
- For each fixed-cohort country, continue to require: exact country/direction, Value and Quantity pair, period/vintage, currency and units, source/filter receipt, strict HS8 treatment, code/description alignment, duplicate/blanks review and original-byte hashes.
- Peru remains an active separate blocker under C359: FY2026-27 effective mapping proof absent; FY2025-26 March monthly Export and full 12-month monthly Import Value/Quantity plus receipt absent. Reuse C353/C355 accepted work; do not rerun it.
- Uruguay status: IMPORT_PAIR_PASS; EXPORT_PAIR_FAIL; HS8_PARTIAL; PROVENANCE_PARTIAL; ISSUER_LINK_NOT_ESTABLISHED; MARKET_EDGE_UNKNOWN; country FULL_PASS = NO; comparable 63-country rank = NOT_AUTHORIZED.

## 7. Next unfinished actions
1. Reconcile Uruguay's 194 export quantity-only codes against the source-side Value extraction and filter receipt; do not drop rows or fabricate values.
2. Obtain source URL, official filter/extraction receipt and applicable DGCIS mapping-vintage evidence for the four files.
3. Complete the fixed-63 Library manifest using immutable cohort codes, deduplicating country aliases and duplicate uploads; report exact four-file pair-QA counts, not folder counts.
4. Continue country overlays in the registered research-priority order, reusing prior PASS work; link HS8 to Indian issuers only with official filings, counterparty/shipment/order or subsidiary evidence.
5. Only after country/product/issuer evidence is comparable, build the separate synchronized NSE/sector/FX/commodity/VIX/FPI-DII transmission panel and test matured outcomes.

## 8. Controls
₹0; free official sources only; no paid API, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, inferred counterparty, fabricated timestamp, look-ahead or forced ranking. Fixed cohort remains 63; BOP status is not modified. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
