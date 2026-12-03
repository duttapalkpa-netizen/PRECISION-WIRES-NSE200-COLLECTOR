# GCR Continuation 442 — Research Verification 80 Part 1: Philippines Commercial Materiality First Pass
Date: 2026-12-03 (Asia/Kolkata)

## 1. Continuity and reuse
- Continued the immutable fixed-63 country cohort after Peru's C441 first-pass.
- Reused C440 Commercial Materiality First policy and existing Philippines FY2025-26 HS8 validation report.
- Library validation workbook `Philippines_FY2025-26_HS8_Validation_Report.xlsx` dated 2026-12-02 records exact Value/Quantity HS8 key-set match and description match: Export 3,782/3,782; Import 908/908; duplicate codes 0; blank HS codes 0; country validation PHILIPPINES. Numeric seven-digit HS codes were already left-padded once in the validation output; original files not overwritten. Do not rerun this PASS QA or repad.
- Inspected the four validated FY2025-26 monthly workbooks directly for value and quantity totals / leaders:
  * `Philippines_IMPORT_VALUE_FY2025-26_HS8_VALIDATED.xlsx`
  * `Philippines_IMPORT_QTY_FY2025-26_HS8_VALIDATED.xlsx`
  * `Philippines_EXPORT_VALUE_FY2025-26_HS8_VALIDATED.xlsx`
  * `Philippines_EXPORT_QTY_FY2025-26_HS8_VALIDATED.xlsx`
- Existing legacy manifest C373 exception rows are not silently overwritten; this validated dataset/report is a separate accepted four-file set and the earlier exception audit remains historical evidence.

## 2. FY2025-26 bilateral trade totals
Monthly USD values were summed across the 12 source months:
- India imports from Philippines: USD 1,568,381,702.
- India exports to Philippines: USD 2,332,312,711.
- Total: USD 3,900,694,413.
- India trade surplus: USD 763,931,009.
- Values are India-side bilateral trade records; quantity units remain native and are not aggregated across KGS/NOS/SQM/LTR.
- Official Department of Commerce TIA dashboard independently reports FY2025-26 YTD exports USD2.33bn and imports USD1.57bn; the rounded figures agree with the Library workbook sums. PIB's 5-Jun-2026 press release reports bilateral trade USD3.9bn. This is a useful independent aggregate cross-check, not a replacement for source workbooks.

## 3. Import basket — India imports from Philippines
Largest product lines:
| Product | HS8 | USD | Native quantity |
|---|---:|---:|---:|
| Unwrought gold | 71081290 | 218,247,564 | 2,583 KGS |
| Copper ores and concentrates | 26030000 | 109,982,087 | 21,852,940 KGS |
| Other unrefined copper / copper anodes | 74020090 | 95,442,514 | 6,053,460 KGS |
| Phosphoric acid | 28092010 | 70,233,993 | 55,040,529 KGS |
| Digital integrated circuits | 85423100 | 68,058,563 | 110,316,786 NOS |
| Parts of office machinery | 84734090 | 61,192,341 | 7,858,448 NOS |
| Blister copper | 74020010 | 55,215,275 | 2,647,802 KGS |
| Crude palm oil | 15111000 | 49,110,266 | 44,148,953 KGS |
| Printing/copying/fax machines | 84433100 | 47,971,161 | 398,669 NOS |
| Cut tobacco | 24039970 | 42,475,346 | 5,977,290 KGS |

Largest import chapters:
- HS85 electrical machinery/electronics: USD315.812m (20.14%).
- HS71 precious metals: USD218.622m (13.94%).
- HS84 machinery: USD216.917m (13.83%).
- HS74 copper and articles: USD151.043m (9.63%).
- HS26 ores: USD111.838m (7.13%).

Issuer transmission:
- Copper ores, blister copper and anodes are material to India's copper-smelting/refining value chain. Hindalco, Hindustan Copper and Vedanta may be sector-watch candidates only; this pass did not establish that any named issuer received the Philippines-origin HS8 imports. Do not assign country sourcing to an issuer.
- Digital ICs and office-machine parts are electronics/IT hardware inputs; no named listed Indian importer or revenue exposure verified.
- Gold, phosphoric acid and palm oil likewise have no issuer-specific Philippines sourcing allocation in this pass. Keep issuer mapping UNKNOWN.

## 4. Export basket — India exports to Philippines
Largest product lines:
| Product | HS8 | USD | Native quantity |
|---|---:|---:|---:|
| Frozen boneless bovine meat | 02023000* | 176,597,074 | 51,182,840 KGS |
| Other retail medicaments | 30049099 | 175,805,571 | 8,371,691 KGS |
| Motorcycles, >75–250cc | 87112029 | 98,651,472 | 158,283 NOS |
| Special-purpose motor vehicles | 87059090 | 76,989,843 | 10 NOS |
| Frozen potatoes | 20041000 | 62,254,937 | 61,667,233 KGS |
| Passenger cars <=1000cc | 87032191 | 57,113,143 | 10,835 NOS |
| Other munitions / explosive articles | 93069000 | 52,552,191 | 7,402 NOS |
| Chassis for 3-wheeled vehicles | 87060031 | 47,117,586 | 29,944 NOS |
| Scooters >75–250cc | 87112019 | 44,748,589 | 60,988 NOS |
| Groundnuts, kernels | 12024210 | 44,282,714 | 41,425,909 KGS |

*The raw source code was numerically stored as seven digits; the validated workbook's documented one-leading-zero normalization is reused. This is not a new mapping decision.

Largest export chapters:
- HS30 pharmaceuticals: USD425.899m (18.26%).
- HS87 vehicles: USD400.499m (17.17%).
- HS20 prepared food: USD243.414m (10.44%).
- HS40 rubber: USD124.873m (5.35%).
- HS84 machinery: USD122.672m (5.26%).

Issuer transmission:
- Sun Pharmaceutical Industries: official subsidiary financial statements identify Sun Pharma Philippines, Inc. as a wholly owned subsidiary of Sun Pharma (Netherlands) B.V.; it markets and distributes pharmaceuticals, cosmetics and chemicals, and its parent trades products mainly manufactured by Sun Pharmaceutical Industries Limited, India. FY ended 31-Mar-2025 subsidiary revenue was PHP652.634m. This is a verified company-country pharmaceutical channel, but the financial statements do not attribute the HS30049099 customs value or its full revenue to Sun Pharma. Grade: DIRECT SUBSIDIARY / PRODUCT-CHANNEL; exact HS8 trade allocation UNKNOWN.
- Bajaj Auto: official Philippines contact/distributor page identifies Kawasaki Industries Ltd and TriMotors Technology Corporation as distributors. Bajaj motorcycles/scooters in HS87112029/87112019 and vehicle parts are a relevant company-product-country channel; no customs line allocation or sales share established.
- TVS Motor: official Philippines market page provides TVS Philippines headquarters and business contact. This verifies a company-country market channel, not the HS8 export attribution.
- Other vehicle, food and machinery exporters remain unassigned unless an issuer-specific official disclosure is found. The munitions line is not linked to any issuer and is not a commercial equity opportunity inference.

## 5. Official-source cross-checks
- Department of Commerce TIA portal, source DGCIS: FY2025-26 YTD Philippines export USD2.33bn / import USD1.57bn; dashboard figures match rounded Library totals. Data notes state imports/exports include re-imports/re-exports and current mapping is latest DGCIS 2026-27.
- PIB, 5-Jun-2026: India–Philippines Joint Working Group states bilateral trade reached USD3.9bn in FY2025-26.
- Sun Pharma Philippines, Inc. FY2024-25 audited statements: subsidiary relationship, activities, India manufacturing supply channel and PHP652.634m revenue.
- Bajaj Auto official Philippines distributor page and TVS Motor official Philippines page.
URLs:
  - https://trade-analytics.commerce.gov.in/public
  - https://www.pib.gov.in/PressReleasePage.aspx?PRID=2269320&lang=2&reg=48
  - https://sunpharma.com/wp-content/uploads/2025/06/Sun-Pharma-Philippines-Inc.pdf
  - https://www.bajajauto.com/en-ph/contact-us
  - https://www.tvsmotor.com/en/ph

## 6. Acceptance / remaining gaps
- Existing four-file HS8 validation and pair QA: PASS; reused, not repeated.
- FY2025-26 country totals and product leaders: COMPUTED.
- Independent official aggregate cross-check: PASS (rounded).
- Sun Pharma pharmaceutical country channel: VERIFIED; exact HS8 allocation UNKNOWN.
- Bajaj / TVS vehicle-market channels: VERIFIED; exact HS8 allocation UNKNOWN.
- Copper/electronics/gold issuer-specific importer allocation: UNKNOWN.
- Synchronized market-response panel: UNKNOWN_NOT_CAPTURED.
- Philippines first-pass commercial materiality: PARTIAL / NOT_FULLY_ACCEPTED; no country rank or stock signal.

## 7. Next priority and controls
- Continue the next unfinished fixed-63 country after Philippines using existing Library files and prior reports; skip all accepted PASS work.
- Maintain one comparable country × direction × HS8 product × issuer schema with USD value, basket share, native quantity/unit, source period/vintage, issuer channel, evidence tier, confidence and limitations.
- No composite GCR score, country ranking, stock signal or production integration until comparable coverage, issuer materiality and synchronized market-panel gates pass.
- ₹0; free official/public sources only; no paid services, private data access, external contact or access-control bypass; fixed 63-country cohort unchanged; CORE-672, V11.3 engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged; UNKNOWN neither PASS nor FAIL.
