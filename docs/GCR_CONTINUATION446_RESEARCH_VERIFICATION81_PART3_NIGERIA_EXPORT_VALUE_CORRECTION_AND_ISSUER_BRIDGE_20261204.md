# Research Verification 81 — Part 3 / GCR Continuation 446
## Nigeria FY2025-26 export-value correction, product materiality and listed-issuer bridge
Date: 2026-12-04 (Asia/Kolkata)
Country: Nigeria (NGA) | Fixed cohort: 63 | Research priority: Tier 0 / high bilateral trade and energy concentration
Status: PARTIAL / NOT_FULLY_ACCEPTED | Budget: ₹0

## 1. Continuity preflight and duplicate prevention
- Re-fetched the current Master Continuity Ledger, GCR Master Priority Queue, Historical Task Registry, fixed-63 HS8 inventory and the prior C362 Nigeria trade-pair report, C422 cross-country issuer bridge and C445 Mexico report.
- Reused existing accepted Nigeria Import Value/Quantity QA from C362: 373/373 exact key match; 16 source codes non-8-digit; no need to repeat that gate.
- A material discrepancy in C362's Export Value count and total required a bounded raw-file correction. This is not a routine repeat of accepted work: the current Library raw XLSX export Value and Quantity files were both materialized and independently inspected because C362 had recorded only 996 rows and USD541.144m.
- Fixed 63-country membership and denominator unchanged. No BOP/IMF re-query, no cohort rebuild, no production workflow, no selector/ranking/weight change.

## 2. C362 export discrepancy — corrected from raw Library bytes
C362 reported Export Value 996 rows, Export Quantity 996 rows, USD541.144m. The current raw Library files are materially larger:
- Export Value workbook: 4,965 data rows; 4,965 unique HS strings; all Country Name = NIGERIA; USD total = **3,131,822,070**; INR total = 277,138,257,395.
- Export Quantity workbook: 4,965 data rows; 4,965 unique HS strings; all Country Name = NIGERIA.
- Exact HS-string intersection: 4,965/4,965; Value-only 0; Quantity-only 0; duplicate HS codes 0 in either workbook; shared-code description mismatches 0; country mismatches 0; blank Unit Name 0.
- Strict numeric HS8: **4,788/4,965**; 177 source representations are non-8-digit and remain literal/unmodified. No padding, fuzzy join, parent-code substitution or unit conversion.
- Result: Export Value/Quantity exact-pair alignment **PASS at 4,965/4,965**; strict-HS8 coverage PARTIAL; source provenance/vintage still NOT_ACCEPTED.
- C362's 996-row count and USD541.144m export total are superseded as erroneous for the currently inspected Library file version 1. Preserve C362 as the historical report; this C446 erratum is the current correction.
- Raw Library file SHA-256:
  - Export Value: `08c804448d2ac9bd7373bec95288392a5bb3c213861f71857aee2e306929a282`
  - Export Quantity: `7e9b67abec3014411e8ded0dc73fed62d9a12ac027e3c351e59ec332be0f9a7b`
  - Import Value: `383877b2051344aaba1975a1a66781cbfec68a4c83aced7f25eab3cb790d8c1b`
  - Import Quantity: `82d620a84255be5c272aedc0fb8d4805ecafd205c0bfb67a97cdc59f3aa15f5c`

## 3. Corrected FY2025-26 bilateral Value-file totals
| India perspective | Library Value-file total |
|---|---:|
| Imports from Nigeria | USD 5,895.839771m |
| Exports to Nigeria | USD 3,131.822070m |
| Combined trade | USD 9,027.661841m |
| Derived merchandise balance | -USD 2,764.017701m |

- Import workbook count/QA remains inherited from C362: 373/373; 357 strict HS8; 16 non8. Import Value total matches the raw workbook sum above.
- Export workbook is now corrected to 4,965 rows / 4,965 matched keys; 4,788 strict HS8 and 177 non8.
- High Commission of India Abuja publishes 2025-26 bilateral figures: exports USD3,132.34m, imports USD5,895.84m, total USD9,028.18m. Compared with Library workbooks: import residual only USD0.000229m (USD229); export residual USD0.517930m; combined residual USD0.518159m. Do not force the small residual to zero or invent its cause.
- Department of Commerce TIA public dashboard labels the partner-country cards as FY2025-26 YTD and shows Nigeria exports about USD3.13bn and imports about USD5.9bn. The High Commission page shows the year label but not an observation-specific extraction receipt. Therefore the official aggregate is a strong cross-check, but the precise YTD/full-year period and source vintage are not certified by a raw portal receipt in this audit.
- C362's prior USD541.144m export total is inconsistent with both the full raw Library workbook and the official aggregate; it must not be used in GCR calculations.

## 4. Product materiality — strict numeric HS8 only
### India imports from Nigeria
All-file total is USD5,895.840m. Strict-HS8 value subtotal is USD5,613.167m; the 16 non8 rows account for USD282.673m and are excluded from strict-HS8 rankings without losing the original records.
- HS27090010 — crude petroleum: USD4,089.135m (72.85% of strict-HS8 import subtotal; 69.36% of all import value).
- HS27111100 — liquefied natural gas: USD1,190.607m (21.21% of strict-HS8 subtotal; 20.19% of all import value).
- HS31021010 — fertilizer-grade urea: USD163.796m.
- HS31021090 — other urea: USD41.656m.
- HS12019000 — soybeans: USD30.174m.
- HS12074090 — sesame seeds: USD27.537m.
- Crude petroleum + LNG total USD5,279.742m, about **89.55% of all Nigeria import Value-file total**. This makes Nigeria a Tier-0 strategic energy-input country for India.

### India exports to Nigeria
All-file total is USD3,131.822m. Strict-HS8 subtotal is USD3,096.869m; 177 non8 rows account for USD34.953m and are retained unchanged but excluded from strict-HS8 ranking.
Top strict-HS8 lines:
- HS30049099 — other retail medicines: USD224.696m (7.26% of strict-HS8 export subtotal).
- HS87112029 — motorcycles >75cc and <=250cc: USD186.994m (6.04%).
- HS52085290 — woven cotton fabric, other: USD134.599m (4.35%).
- HS87032120 — three-wheeled vehicles <=1,000cc: USD128.947m (4.16%).
- HS30024129 — other vaccines: USD102.016m (3.29%).
- HS30024119 — other vaccines: USD39.310m.
- HS30046000 — specified antimalarial medicines: USD32.749m.
- HS87089900 — other motor-vehicle parts: USD29.037m.
- HS85446020 — plastic-insulated conductors >1,000V: USD28.366m.
- HS61091000 — cotton T-shirts: USD28.099m.
- HS3004/3002/3004/3004 pharmaceutical HS30 strict-HS8 rows in this workbook together total USD656.869m across 157 rows; this is a product-family subtotal, not a single issuer's sales.
- Top-10 strict-HS8 export concentration is 30.19%; product mix is broader than the energy-concentrated import basket.

## 5. Listed-issuer and sector transmission evidence
### A. Three-wheelers / motorcycles
- **Bajaj Auto (NSE: BAJAJ-AUTO):** official Nigeria product site lists RE Maxima / Maxima Cargo three-wheelers and Boxer/Dominar motorcycle products. Its FY2025-26 annual report says a Nigeria distributor qualified for the company's BAL TPM Excellence Award. This verifies an active distributor/product-country channel, but not that Bajaj supplied the full HS87032120 or HS87112029 national values.
- **TVS Motor (NSE: TVSMOTOR):** official Nigeria website lists HLX motorcycles and King/Kargo three-wheelers and maintains Nigeria service/parts pages. However, a 13-Sep-2022 TVS management discussion said dispatches to Nigeria had practically been stopped while the distributor liquidated stock. Current website product listings do not prove that exports resumed or quantify FY2025-26 dispatches. Classify as product/distribution channel visible; current shipment volume UNKNOWN.
- No company-specific exporter name, bill of entry, consignee, shipment value, market share or Nigeria revenue allocation was found for either issuer in this bounded audit.

### B. Crude oil
- High Commission of India states that NNPC had signed a Government-to-Government term supply contract with Indian Oil Corporation Limited (NSE: IOC), and that non-nomination of cargo contributed to the decline in Indian oil purchases in 2024-25.
- IndianOil's own 22-Jan-2016 release confirms a historical Nigerian crude term contract. These records establish a historical contract channel, not current FY2025-26 IOC cargo nominations or IOC's share of the USD4.089bn national HS27090010 line.
- Do not assign Nigeria crude imports to IOC, BPCL, HPCL, Reliance or any other refiner absent current shipment/counterparty evidence.

### C. LNG, urea, pharmaceuticals and other goods
- LNG: national import value is material, but a named Indian LNG importer / Nigerian supplier / cargo counterparty is not established here.
- Urea: product lines are present, but no listed Indian fertilizer company's Nigeria-specific importer or shipment share is established.
- Pharmaceuticals: India export HS30 lines are material; country-level Indian pharma presence is reported by the High Commission, but no company-specific HS8 export allocation is accepted.
- UFlex's FY2025-26 Annual Report lists Flex Films Africa Private Limited, Nigeria, as a 100%-owned step-down subsidiary. Its subsidiary financial statement reports turnover INR60,863.91 lakh (₹608.64 crore) and profit after tax INR8,142.78 lakh (₹81.43 crore), with the reporting currency shown as Nigerian Naira and the statement's INR equivalent. This is direct company-country revenue/profit evidence and upgrades UFlex from presence-only to financial-materiality channel verified; it still does not prove allocation to any national HS8 export/import line.

## 6. GCR priority decision
- Nigeria is a high-priority fixed-cohort country because bilateral trade is about USD9.03bn on the High Commission's published FY2025-26 table and the observed import basket is exceptionally concentrated in crude petroleum and LNG.
- Product-country channels with evidence: Bajaj Auto Nigeria 2W/3W product/distributor presence; TVS Nigeria product/service presence with a historic dispatch pause caveat; IndianOil–NNPC historical term-contract channel; UFlex Nigeria subsidiary presence.
- Exact HS8-to-issuer shipment/revenue allocation remains UNKNOWN for all named issuers. No issuer materiality PASS, no normalized 40/25/20/10/5 country score, no GCR rank, no synchronized NSE/sector/FX/crude/LNG/INR/VIX/final FPI-DII panel, no 1–5 session edge and no stock signal.
- Nigeria status: IMPORT_PAIR_PASS inherited; EXPORT_PAIR_PASS corrected at 4,965/4,965; STRICT_HS8_PARTIAL (Import 357/373; Export 4,788/4,965); AGGREGATE_NEAR_MATCH_WITH_PERIOD/VINTAGE_BOUNDARY; BAJAJ_PRODUCT/DISTRIBUTOR_CHANNEL_VERIFIED; TVS_PRODUCT_CHANNEL_WITH_HISTORIC_DISPATCH_PAUSE; IOCL_NNPC_HISTORICAL_CONTRACT; UFLEX_NIGERIA_SUBSIDIARY_FINANCIALS_VERIFIED; EXACT_HS8_SHIPMENT_ATTRIBUTION_UNKNOWN; MARKET_PANEL_UNKNOWN; FULL_PASS=NO.
- Next Nigeria gate: recover official DGCIS export/import query receipt, filter scope, period definition and HS mapping vintage; reconcile the USD0.518m export residual without forcing it; obtain public company-specific country revenue/dispatch/product registration evidence; otherwise retain UNKNOWN and proceed to the next unfinished country.
- Do not repeat accepted import pair QA. Do not reuse C362's erroneous export row count or USD541.144m total.

## 7. Protected invariants
₹0; official/free sources only; no paid APIs/subscriptions, no external contact, no confidential customs records, no synthetic data, fabricated timestamps, HS padding, fuzzy mapping, unit conversion or forced issuer attribution. Fixed 63-country denominator unchanged. Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL. No workflow dispatch, merge or production integration.

## Sources
- High Commission of India, Abuja — India–Nigeria Bilateral Economic & Commercial Relations: https://www.hciabuja.gov.in/page/india-nigeria-bilateral-economic-commercial-relations/
- Department of Commerce, Trade Intelligence & Analytics public dashboard (Nigeria partner card; dashboard note says FY2025-26 YTD): https://trade-analytics.commerce.gov.in/public
- Bajaj Auto official Nigeria three-wheeler products: https://www.bajajauto.com/en-ng/three-wheelers
- Bajaj Auto FY2025-26 Annual Report / Management Discussion & Analysis: https://investors.bajajauto.com/ar26/management-discussion-analysis/
- TVS Motor official Nigeria product catalogue: https://www.tvsmotor.com/en/ng
- TVS Motor management discussion (13-Sep-2022) on Nigeria dispatch pause: https://www.tvsmotor.com/-/media/89eede0275954900b9f7e2ebc129c354.ashx
- IndianOil historical Nigerian crude term contract (22-Jan-2016): https://iocl.com/MediaDetails/38196
- UFlex FY2025-26 Annual Report: https://beta.uflexltd.com/media/pdf/financials/annual-reports/UFLEX-AR-2025-26.pdf
