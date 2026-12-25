# GCR Continuation 443 — Research Verification 80 Part 3: Poland Commercial Materiality First Pass
Date: 2026-12-03 (Asia/Kolkata)

## 1. Preflight and reuse
- Re-fetched current Master Continuity & Acceptance Ledger, GCR Master Priority Queue, fixed-63 inventory and prior C441/C442 reports before selecting the next country.
- Fixed 63-country cohort unchanged. Current Poland inventory row and prior acceptance record retained.
- Reused existing Poland FY2025-26 HS8 pair QA; no repeated QA or remapping. Existing QA: Import 1,938/1,938; Export 3,451/3,451 exact HS-key pair matches; zero unmatched, duplicate, description or country mismatches. Existing unresolved structural exceptions: 32 Import and 109 Export non-8-digit code representations; one blank Unit Name in each quantity workbook. These are not silently padded or fixed in this continuation.
- Four existing Library workbooks inspected directly:
  1. `POLAND_IMPORT_HS8_VALUE_INR_USD_FY2025-26.xlsx` SHA-256 `790efd2b53fd8b67a216eef60632daab38fe68a935bae7f2e67ed7a61c734e94`
  2. `POLAND_IMPORT_HS8_QUANTITY_FY2025-26.xlsx` SHA-256 `da235dea4c8fd47e908c9f2973924a01ce5be71152220e681034890e016ac76f`
  3. `POLAND_EXPORT_HS8_VALUE_INR_USD_FY2025-26.xlsx` SHA-256 `e1100a4547c817652e64bec2de5a7b1bd568e91429e861c5c5cfcc8151c9288b`
  4. `POLAND_EXPORT_HS8_QUANTITY_FY2025-26.xlsx` SHA-256 `b4a293850107b494207daf33c922cb981ce69a8458bd6902edf9ab1b36cc8407`
- Method: sum the 12 FY2025-26 monthly USD columns for each HS row; sum corresponding monthly quantity columns; preserve each source Unit Name. USD totals are not INR conversions. No quantity totals are added across units.

## 2. FY2025-26 trade totals
- India imports from Poland: USD 1,250,164,792 (1,938 rows; 1,936 non-zero).
- India exports to Poland: USD 2,796,273,922 (3,451 rows; 3,442 non-zero).
- Total bilateral merchandise trade: USD 4,046,438,714.
- India trade surplus: USD 1,546,109,130.
- DGCIS Department of Commerce TIA country dashboard independently displays Poland FY2025-26 YTD exports approximately USD 2.8bn and imports approximately USD 1.25bn; this agrees with the workbook totals at dashboard rounding. Embassy of India Warsaw's calendar-year 2025 figures are not substituted for FY2025-26; they are a different period and reporter basis.

## 3. India imports from Poland — leading products
| HS code as held in source | Product description | USD | Import basket share | Quantity | Unit |
|---|---|---:|---:|---:|---|
| 27040090 | Other cokes of coal | 239,988,386 | 19.20% | 743,076,000 | KGS |
| 35022000 | Milk albumin / whey-protein concentrates | 62,600,315 | 5.01% | 4,579,050 | KGS |
| 84111200 | Turbo-jets, thrust >25 kN | 56,994,689 | 4.56% | 5 | NOS |
| 76061200 | Rectangular aluminium alloy plates/sheets | 52,455,329 | 4.20% | 13,694,523 | KGS |
| 72044900 | Other waste and scrap of iron/steel | 48,576,941 | 3.89% | 132,274,460 | KGS |
| 40021990 | Other synthetic rubber | 37,440,095 | 2.99% | 21,187,330 | KGS |
| 74040022 | Brass scrap (source's ISRI description) | 29,761,780 | 2.38% | 4,647,200 | KGS |
| 85451900 | Other electrodes | 26,052,382 | 2.08% | 5,483,844 | KGS |
| 8081000 (source literal) | Fresh apples | 21,844,431 | 1.75% | 26,343,358 | KGS |
| 90181300 | Magnetic resonance imaging apparatus | 21,788,046 | 1.74% | 3,731 | NOS |
- Source top five contribute 36.84%; top ten 47.79% of imports.
- Important HS chapter concentration: HS27 mineral fuels/coke USD246.803m (19.74%); HS84 machinery USD183.537m (14.68%); HS85 electrical machinery USD133.659m (10.69%); HS76 aluminium USD74.318m (5.94%); HS72 iron/steel USD72.167m (5.77%); HS90 precision/medical instruments USD67.752m (5.42%); HS40 rubber USD66.393m (5.31%); HS35 albuminoidal substances USD63.608m (5.09%).
- HS code 8081000 is retained as literal source code. Because Poland import validation records non-8-digit exceptions, this report does NOT silently left-pad or certify it as HS8. The prior pair QA is reused; code normalization remains a separate unresolved mapping gate.

## 4. India exports to Poland — leading products
| HS8 | Product description | USD | Export basket share | Quantity | Unit |
|---|---|---:|---:|---:|---|
| 61091000 | Cotton T-shirts | 70,255,420 | 2.51% | 43,036,005 | NOS |
| 69072100 | Ceramic tiles, water absorption <=0.5% | 65,423,794 | 2.34% | 13,703,539 | SQM |
| 30049099 | Other retail medicaments | 64,848,633 | 2.32% | 1,242,816 | KGS |
| 68022390 | Worked granite / stone, other | 50,264,079 | 1.80% | 86,238,830 | KGS |
| 21011120 | Instant coffee, not flavoured | 41,212,345 | 1.47% | 3,803,853 | KGS |
| 90011000 | Optical fibres, bundles and cables | 40,505,254 | 1.45% | 1,940,500 | KGS |
| 40117000 | New pneumatic tyres for agricultural/forestry vehicles | 37,265,993 | 1.33% | 225,100 | NOS |
| 72107000 | Flat-rolled steel, painted/varnished/plastic-coated | 34,680,752 | 1.24% | 36,599,277 | KGS |
| 87089900 | Other motor-vehicle parts/accessories | 31,029,190 | 1.11% | 6,863,114 | KGS |
| 84111200 | Turbo-jets, thrust >25 kN | 28,143,209 | 1.01% | 3 | NOS |
| 24012010 | Flue-cured Virginia tobacco | 27,821,376 | 0.99% | 4,680,520 | KGS |
| 28030010 | Carbon black | 27,496,855 | 0.98% | 25,229,710 | KGS |
- Source top five contribute 10.44%; top ten 16.58%.
- Leading export chapters: HS84 machinery USD276.434m (9.89%); HS61 knitted apparel USD254.095m (9.09%); HS72 iron/steel USD180.042m (6.44%); HS30 pharma USD175.701m (6.28%); HS85 electrical machinery USD172.104m (6.15%); HS29 organic chemicals USD166.802m (5.97%); HS87 vehicles USD146.215m (5.23%).

## 5. Indian listed issuer transmission — evidence grades
A. Verified country/company presence, but no exact customs HS8 attribution:
- Glenmark Pharmaceuticals Limited: FY2024-25 integrated annual report lists Glenmark Pharmaceuticals Sp. z.o.o., Poland, as a wholly-owned group subsidiary (through Glenmark Holding S.A.). This is a verified Polish pharma group footprint relevant to the Poland-bound HS30 retail-medicament trade. However, it does not prove that the USD64.849m HS30049099 export line was shipped by Glenmark or establish Glenmark's revenue share. Grade: DIRECT COUNTRY PRESENCE / PRODUCT-SECTOR LINK; HS8 allocation UNKNOWN.
- Infosys Limited: FY2025-26 subsidiary financial statements list Infosys Poland Sp. z.o.o. at 100% ownership. This is a verified service-sector country footprint, not a merchandise HS8 trade link. Excluded from product shipment attribution.
- Uflex Limited: FY2025-26 annual report lists Flex Films Europa Sp. z.o.o. (Poland) as a 100% subsidiary, but also states the Polish subsidiary PlasticFix Europa had not commenced operations; no Poland HS39 shipment or revenue attribution established. Use only as corporate presence context; do not treat as confirmed operating product channel.
- Embassy of India Warsaw's November 2026 commercial brief lists Indian investment presence including Jindal Stainless, Berger Paints, Glenmark, Uflex, TCS, Infosys, Wipro and others. This is country presence evidence, not product-level sourcing/sales proof.
B. Sector exposure hypotheses, NOT issuer-confirmed:
- HS27040090 coke import may matter to integrated steel/coke-consuming Indian issuers (e.g. steelmakers), but the source does not identify the Indian importer or end-user. No Tata Steel/JSW/SAIL/other issuer attribution.
- HS76061200 aluminium alloy sheets and HS72044900 steel scrap may be relevant to listed metals companies; no Polish-origin shipment to a named issuer established.
- HS40021990 synthetic rubber and HS74040022 brass scrap may feed tyre/metal value chains; no importer-to-listed-issuer link established.
- HS30049099 pharmaceuticals: Glenmark is the strongest verified company-country pharma footprint; exact HS8 exporter allocation remains UNKNOWN.
- HS61091000 cotton T-shirts, HS69072100 ceramic tiles, HS21011120 instant coffee, HS90011000 optical fibres, HS40117000 tyres, HS87089900 vehicle parts and HS28030010 carbon black have sector-level relevance; issuer-level Poland shipment and revenue links remain NOT_ESTABLISHED.
- No company is assigned as the counterparty or beneficiary solely because it has a Polish subsidiary or manufactures a corresponding product.

## 6. Official-source cross-check and market access context
- Department of Commerce TIA country dashboard reports Poland FY2025-26 YTD exports ~$2.8bn and imports ~$1.25bn, rounded; it agrees with the two Library totals.
- Embassy of India Warsaw's Commercial Brief (Nov 2026) reports calendar-year 2025 bilateral trade $6.36bn, India exports $4.83bn, imports $1.53bn (Central Statistical Office of Poland basis); it is a different period and must not be mixed with FY2025-26 workbook sums.
- Embassy's India-Poland trade page describes Indian export categories including textiles/apparel, chemicals/pharma, electronic machinery, base metals, engineering goods, vehicles, rubber and tobacco; imports include machinery, base metals, mineral fuels, electrical machinery, optical/medical apparatus, albuminoidal substances and rubber. These categories directionally corroborate HS8 leaders.
- Embassy's Nov 2026 brief notes EU standard customs duties on Indian textiles/apparel (9.5–12%) and states the concluded India-EU FTA negotiations are expected to eliminate duties; as of this brief this is policy context, not proof of implementation or immediate realised price advantage.
- Poland official gov.pl bilateral relations page reports 2025 Polish exports to India led by machinery/electrical equipment (including turbojet engines), mineral products (mainly coke), base metals/scrap and synthetic rubber; these categories corroborate the import-side structure but calendar year/Polish reporter basis differ from the Library's Indian reporter FY data.
URLs:
  - https://trade-analytics.commerce.gov.in/public
  - https://www.indianembassywarsaw.gov.in/content/Website-Commercial-Brief-November-2026.pdf
  - https://www.indianembassywarsaw.gov.in/page.php?id=india-and-poland
  - https://www.gov.pl/web/india/bilateral-relations
  - https://glenmarkpharma.com/gpl_pdfs/investors/reports_presentations/Integrated_Annual_Report_FY_2024-25.pdf
  - https://www.infosys.com/investors/reports-filings/documents/subsidiaries-financial-statements-2025-26.pdf
  - https://beta.uflexltd.com/media/pdf/financials/annual-reports/UFLEX-AR-2025-26.pdf

## 7. Poland first-pass acceptance and blockers
- Existing FY2025-26 Import/Export HS8 pair QA: PASS (reused; not rerun).
- Four-file USD totals and product/quantity leaders: COMPUTED.
- Independent DGCIS FY2025-26 YTD aggregate cross-check: PASS at rounded dashboard precision.
- Country/company presence evidence: VERIFIED for Glenmark, Infosys and Uflex; not equivalent to product customs attribution.
- Exact product HS8-to-listed-issuer shipment / revenue allocation: PARTIAL / NOT_ESTABLISHED.
- Non-8-digit source-code exception gate: 32 Import / 109 Export remain; no new normalization certified.
- Blank Unit Name exceptions: one in Import quantity and one in Export quantity; retain as UNKNOWN where relevant.
- Synchronized issuer market-response panel: UNKNOWN_NOT_CAPTURED.
- Poland commercial materiality first-pass: PARTIAL / NOT_FULLY_ACCEPTED; no country rank, GCR composite score or stock signal.

## 8. Next work and protected controls
- Next country selection must be based on current fixed-63 inventory and latest Library source paths; reuse all accepted PASS work. Do not assume the next alphabetical country if its inventory status or source set says otherwise.
- Continue the same schema for each country: country, period, direction, HS8/source code, product, USD, basket share, native quantity/unit, source/vintage, issuer channel, evidence tier, confidence, limitations, acceptance status.
- ₹0 research spend; free official/public sources only; no paid services, private records, external contact, CAPTCHA/login bypass. Fixed 63-country cohort unchanged. CORE-672 (56×12), V11.3 engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged. No production integration. UNKNOWN neither PASS nor FAIL.
