# GCR Continuation 362 — Nigeria Library HS8 trade-pair audit and 63-country product-priority evidence
Date: 2026-12-02 (Asia/Kolkata)
Scope: Research-only India–Nigeria FY2025-26 HS8 trade-pair QA and product profile; fixed 63-country cohort unchanged.
Decision: Both Nigeria Value–Quantity pairs pass key/description alignment; HS8 structure remains PARTIAL; issuer-specific transmission not yet established.

## 1. Continuity preflight and selection
- Reused current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, fixed 63-country Q2-2026 cohort and India Trade Exposure / Indian Equity Market Country Priority Overlay.
- NGA (Nigeria) is a member of the immutable 63-country cohort. Existing C202 national BOP comparison is reused; no BOP/IMF/cohort work was repeated.
- Repository search found no prior Nigeria India trade-to-equity HS8 overlay acceptance. This is distinct from C202 national BOP evidence.
- New country-specific Library folder contains four separate FY2025-26 Value/Quantity files.

## 2. Library inputs
- `/NIGERIA/IMPORT_HS8/NIGERIA_IMPORT_HS8_VALUE_2025-26.xlsx`
- `/NIGERIA/IMPORT_HS8/NIGERIA_IMPORT_HS8_QUANTITY_2025-26.xlsx`
- `/NIGERIA/EXPORT_HS8/NIGERIA_EXPORT_HS8_VALUE_2025-26.xlsx`
- `/NIGERIA/EXPORT_HS8/NIGERIA_EXPORT_HS8_QUANTITY_2025-26.xlsx`
- All four files identify Country Name = NIGERIA. Value files contain FY2025-26 INR/USD values; quantity files contain Unit Name and quantity.
- Original portal source URL, extraction/filter receipt, in-workbook download timestamp and applicable mapping-vintage proof were not found in the bounded country folder. Provenance/vintage remains PARTIAL.

## 3. Pair QA
### IMPORT
- Value rows 373; Quantity rows 373; 373 common HS codes; no value-only or quantity-only codes.
- All rows identify NIGERIA; zero duplicate codes in either file; zero description mismatches.
- Strict HS8: 357/373 in both files; 16 non-8-digit source codes retained unchanged and matching across both files.
- Result: **Value–Quantity pair alignment PASS**; HS8 PARTIAL; provenance/vintage NOT_ACCEPTED.

### EXPORT
- Value rows 996; Quantity rows 996; 996 common HS codes; no value-only or quantity-only codes.
- All rows identify NIGERIA; zero duplicate codes in either file; zero description mismatches.
- Strict HS8: 954/996 in both files; 42 non-8-digit source codes retained unchanged and matching across both files.
- Result: **Value–Quantity pair alignment PASS**; HS8 PARTIAL; provenance/vintage NOT_ACCEPTED.

## 4. FY2025-26 Value-file profile — provisional
Totals are calculated from the USD fields in the two Value files. They are not independently reconciled to an official portal receipt or aggregate, so they remain provisional.

| Direction (India perspective) | FY2025-26 Value-file total |
|---|---:|
| India imports from Nigeria | USD 5,895.840m |
| India exports to Nigeria | USD 541.144m |
| Combined trade | USD 6,436.984m |
| Derived merchandise balance | -USD 5,354.696m |

### India imports from Nigeria — largest Value-file lines
| HS8 | Description (source wording) | USD m | Share |
|---|---|---:|---:|
| 27090010 | PETROLEUM CRUDE | 4,089.135 | 69.36% |
| 27111100 | LIQUIFIED NATURAL GAS | 1,190.607 | 20.19% |
| 8013100 | CASHEN NUTS FRESH/DRIED IN SHELL | 261.065 | 4.43% |
| 31021010 | Fertilizer grade, conforming to Standard IS 5406 | 163.796 | 2.78% |
| 31021090 | Other: Urea, whether or not in aqueous solution | 41.656 | 0.71% |
- Import top-10 concentration: 98.97%. Crude petroleum and LNG together account for approximately 89.55% of the import Value-file total. The two energy lines are the dominant observed Nigeria-to-India product channels in this dataset.

### India exports to Nigeria — largest Value-file lines
| HS8 | Description (source wording) | USD m | Share |
|---|---|---:|---:|
| 87032120 | THREE-WHEELED VEHICLES, <=1000cc, spark ignition | 128.947 | 23.83% |
| 30046000 | Other, containing specified antimalarial active principles | 32.749 | 6.05% |
| 62044390 | Other dresses of synthetic fibres | 17.473 | 3.23% |
| 72023000 | Ferro-silico-manganese | 15.555 | 2.87% |
| 63079020 | Made-up articles of cotton | 14.635 | 2.70% |
- Export top-10 concentration: 47.67%. The Value–Quantity export pair aligns, so these lines pass pair-level comparison, subject to HS8 and provenance limits.

## 5. India listed-company / sector transmission gate
- Product-derived sector channels for further evidence review:
  1. Crude petroleum and LNG → upstream oil & gas, refiners/OMCs, gas/LNG import and distribution, petrochemicals, shipping and energy logistics.
  2. Cashew nuts → food processing, edible-nut importers and packaged-food channels.
  3. Urea → fertilizers and agricultural-input distribution.
  4. Three-wheelers → Indian auto OEMs, component suppliers and export logistics.
  5. Antimalarial medicines → pharma formulations and API suppliers.
  6. Ferro-silico-manganese → steel and ferro-alloy producers.
- These are product/sector transmission hypotheses only. No named Indian listed issuer has yet been linked to a verified Nigeria-specific shipment/counterparty, sourcing share, subsidiary revenue, contract, order book, margin materiality or dated catalyst in this bounded audit.
- Synchronized NSE price-volume, sector relative strength, crude/LNG, USD/INR, freight, India VIX and final FPI/DII confirmation NOT_CAPTURED.
- 1–5 session market edge UNKNOWN / NOT_RANKED. No stock call, normalized GCR score or production factor admission.

## 6. Fixed-63 decision and next steps
- Nigeria: IMPORT_PAIR_PASS; EXPORT_PAIR_PASS; HS8_PARTIAL; PROVENANCE_PARTIAL; ISSUER_LINK_NOT_ESTABLISHED; MARKET_EDGE_UNKNOWN; FULL_PASS=NO; comparable 63-country rank NOT_AUTHORIZED.
- Continue with official source/filter receipt and mapping-vintage capture; preserve all 16 import and 42 export non-8-digit codes unchanged until an applicable official mapping is evidenced.
- Obtain official company filings, exchange disclosures, counterparty/shipment/order evidence and issuer materiality before assigning a named company to a product line.
- Build the synchronized market panel only after country/product/issuer evidence is established.
- Complete the fixed-63 manifest with immutable cohort codes; do not treat all Library country folders as cohort members. Reuse prior PASS work and distinguish combined workbooks from four separate files.
- Peru remains a separate active blocker under C359; this Nigeria Library evidence does not resolve Peru's mapping-vintage/monthly-source gap.

## 7. Controls
₹0; free official sources only; no paid API, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, inferred counterparty, fabricated timestamp, look-ahead or forced ranking. Fixed cohort remains 63; BOP status is not modified. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.
