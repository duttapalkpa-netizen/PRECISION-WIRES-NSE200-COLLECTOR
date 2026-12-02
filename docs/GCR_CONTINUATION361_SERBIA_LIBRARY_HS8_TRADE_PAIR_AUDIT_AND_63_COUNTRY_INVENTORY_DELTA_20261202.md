# GCR Continuation 361 — Serbia Library HS8 trade-pair audit and fixed-63 inventory delta
Date: 2026-12-02 (Asia/Kolkata)
Scope: Research-only India–Serbia FY2025-26 merchandise HS8 QA and product profile; fixed 63-country cohort unchanged.
Decision: Serbia IMPORT pair aligned; EXPORT pair partial/fail due to 7 quantity-only codes; issuer transmission NOT_ESTABLISHED; no ranking or stock signal.

## 1. Continuity preflight and selection
- Reused the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, immutable 63-country Q2-2026 cohort and India Trade Exposure / Indian Equity Market Country Priority Overlay.
- Reused C233 Serbia national-BOP source-boundary record; this task is the distinct bilateral merchandise HS8 overlay. No BOP route, IMF query, country matrix or cohort work was reopened.
- SRB (Serbia) is one of the 63 immutable cohort members. No cohort membership or denominator change.
- Library folder `/Serbia` contains exactly four distinct FY2025-26 Value/Quantity source files under IMPORT_HS8 and EXPORT_HS8. Repository search found no prior Serbia India trade-to-equity overlay acceptance; existing Serbia BOP work is not treated as a trade overlay.

## 2. Library inputs
- `/Serbia/IMPORT_HS8/SERBIA_IMPORT_VALUE_INR_USD_FY2025-26.xlsx`
- `/Serbia/IMPORT_HS8/SERBIA_IMPORT_QUANTITY_FY2025-26.xlsx`
- `/Serbia/EXPORT_HS8/SERBIA_EXPORT_VALUE_INR_USD_FY2025-26.xlsx`
- `/Serbia/EXPORT_HS8/SERBIA_EXPORT_QUANTITY_FY2025-26.xlsx`
- Country Name fields in all four files = SERBIA. Value files contain FY2025-26 monthly INR/USD columns; quantity files contain monthly quantity columns and Unit Name.
- No original portal source URL, filter/extraction receipt, in-workbook download timestamp, or applicable mapping-vintage evidence was found in the bounded country folder. Provenance/vintage acceptance remains PARTIAL.

## 3. Pair QA
### IMPORT
- Value rows 217; Quantity rows 217; 217 common HS codes; zero value-only or quantity-only codes.
- All rows in both files identify SERBIA; zero duplicate codes in either file; zero description mismatches.
- Strict HS8: 212/217 in both files. Five 7-digit source codes are retained unchanged in both files: 8081000, 6029090, 7129090, 6022010, 6022090.
- Result: **Value–Quantity pair alignment PASS**; HS8 structure PARTIAL; provenance/vintage NOT_ACCEPTED.

### EXPORT
- Value rows 990; Quantity rows 997; 990 common codes; zero value-only codes; **7 quantity-only codes**; zero duplicates; zero description mismatches among common codes.
- Strict HS8: Value 981/990; Quantity 988/997. The same nine 7-digit source codes appear in both sides and are retained unchanged: 9021090, 4021090, 7122000, 9061910, 7119010, 8062010, 9011141, 9011139, 7114000.
- Result: **PARTIAL / NOT_ACCEPTED** because seven quantity-only codes have no corresponding Value rows. Do not drop those records or use the export pair for final comparable ranking until the source/filter discrepancy is reconciled.

## 4. FY2025-26 Value-file profile — provisional
The following totals are calculated from the twelve FY2025-26 monthly USD columns in the Value files. They are not reconciled to a portal receipt or official bilateral aggregate and remain provisional.

| Direction (India perspective) | FY2025-26 Value-file total |
|---|---:|
| India imports from Serbia | USD 47.067600m |
| India exports to Serbia | USD 103.293240m |
| Combined trade | USD 150.360840m |
| Derived merchandise balance | +USD 56.225640m |

### India imports from Serbia — largest Value-file lines
| HS8 | Description (source wording) | USD m | Share |
|---|---|---:|---:|
| 85030090 | PARTS OF OTHR ROTATING ELECTRC PLANTS | 28.669 | 60.91% |
| 6022090 | OTHER TREES, SHRBS AND BUSH GRFTD/NOT | 2.405 | 5.11% |
| 93062100 | SHOTGUN CARTRIDGES | 2.246 | 4.77% |
| 8081000 | APPLES FRSH | 1.579 | 3.35% |
| 38249900 | OTHER | 1.330 | 2.83% |
- Import top-10 concentration: 87.04%.

### India exports to Serbia — largest Value-file lines
| HS8 | Description (source wording) | USD m | Share |
|---|---|---:|---:|
| 84149090 | OTHERS | 12.872 | 12.46% |
| 84119100 | PARTS OF TURBO-JETS/TURBO PROPELLERS | 9.153 | 8.86% |
| 93069000 | OTHER (BOMBS, GRENADES ETC) | 9.071 | 8.78% |
| 29339990 | OTHER | 4.464 | 4.32% |
| 30049099 | OTHER MEDICINE PUT UP FOR RETAIL SALE N.E.S. | 3.887 | 3.76% |
- Export top-10 concentration: 48.81%. The export Value–Quantity pair is not accepted because of seven quantity-only codes; Value-file lines are descriptive leads only.

## 5. Indian listed-company transmission gate
- Potential sector channels to test include electrical rotating machinery and components; industrial machinery / compressor parts; aerospace engine components; pharmaceuticals; automotive components; horticulture/food imports; and regulated defence-related trade lines.
- HS8 descriptions do not identify an Indian exporter/importer, contract party, shipment, listed issuer or revenue share. No issuer-specific materiality, order-book, subsidiary revenue, procurement share or dated catalyst is established in this bounded audit.
- No company attribution from product similarity alone. Synchronized NSE price-volume, sector relative strength, FX, relevant commodity, India VIX and final FPI/DII evidence NOT_CAPTURED.
- 1–5 session market edge UNKNOWN / NOT_RANKED. No stock call, normalized GCR score or production factor admission.

## 6. Fixed-63 inventory impact and next steps
- Serbia: IMPORT_PAIR_PASS; EXPORT_PAIR_PARTIAL (7 quantity-only codes); HS8_PARTIAL; PROVENANCE_PARTIAL; ISSUER_LINK_NOT_ESTABLISHED; MARKET_EDGE_UNKNOWN; FULL_PASS=NO; comparable country rank NOT_AUTHORIZED.
- This is a new Library evidence delta. It does not resolve the separate Peru mapping/monthly-source blocker (C359). C353/C355 Peru accepted work remains reused, not repeated.
- Reconcile the seven export quantity-only codes against original Value extraction/filter receipt; preserve raw rows.
- Obtain source/filter receipt and applicable DGCIS mapping-vintage evidence; retain raw bytes/hashes when available.
- Continue fixed-63 manifest by immutable country codes; distinguish four separate files from combined Value/Quantity workbooks; deduplicate aliases and duplicate root uploads.
- Link HS8 to Indian listed issuers only with official annual reports, exchange disclosures, shipment/counterparty/order or subsidiary evidence. Add synchronized market confirmation only after issuer materiality is established.

## 7. Controls
₹0; free official sources only; no paid API, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, inferred counterparty, fabricated timestamp, look-ahead or forced ranking. Fixed cohort remains 63; BOP status is not modified. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
