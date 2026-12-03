# C444 — Research Verification 80 Part 4: Argentina Commercial Materiality First Pass
Date: 2026-12-04
Fixed cohort: 63 countries | FY2025-26 | Budget: ₹0 | Status: PARTIAL / NOT_FULLY_ACCEPTED

## 1. Preflight and duplicate prevention
- Re-fetched the Master Continuity & Acceptance Ledger, GCR Master Priority Queue and fixed-63 inventory before selection. C441 Peru, C442 Philippines and C443 Poland are recorded; no work from those countries was repeated.
- Albania C389 was also checked in the historical registry and report; its four-file pairing/strict-HS8 PASS remains unchanged and was not rerun.
- Argentina (ARG) was selected because all four FY2025-26 Library workbooks exist and pair-QA is already PASS, while the commercial materiality / listed-issuer bridge remains unfinished.
- Reused accepted pair-QA only: Import 300/300 and Export 2,482/2,482 exact ordered HS-code / description / country match; zero unmatched keys, duplicate keys or shared-code description/country mismatches. No repeat QA.
- Four raw XLSX files directly inspected and SHA-256 captured:
  - Import Value: ARGENTINA_IMPORT_VALUE_INR_USD_2025-26.xlsx — 967363019b685c39fd2613d5e22bba4305e87923781c0aabb43bed679fe76de7
  - Import Quantity: ARGENTINA_IMPORT_QUANTITY_VOLUME_2025-26.xlsx — 36dc651643622c1f373dea758d741e7e67129a80ee4cd918cad3239b64082472
  - Export Value: ARGENTINA_EXPORT_VALUE_INR_USD_2025-26.xlsx — 0fa6ffde5336807030d3d6ebbe7dc28e72ea9c336acf74045f0b280f4f525e04
  - Export Quantity: ARGENTINA_EXPORT_QUANTITY_VOLUME_2025-26.xlsx — b8eca08a064142ae43aa62964daf72ff7a2f50530d7db018401af4c781b9ff0e

## 2. FY2025-26 bilateral totals (India reporter; monthly USD columns summed)
- India imports from Argentina: USD 4,955,007,431.
- India exports to Argentina: USD 1,013,061,378.
- Combined merchandise trade: USD 5,968,068,809.
- India merchandise trade deficit: USD 3,941,946,053.
- Quantities summed only within each source-native Unit Name; no conversion or cross-unit aggregation. Import and export quantity workbooks have zero blank Unit Name cells.
- Independent context, not same-period reconciliation: DGCI&S country profile gives FY2024-25 bilateral trade USD4,836.18m (exports USD1,018.53m; imports USD3,817.65m). Embassy of India Buenos Aires says CY2024 trade USD5.2bn and CY2025 first quadrimester USD2,055.14m. PIB / official 2026 JTC coverage reports CY2025 bilateral trade above USD6.5bn. Different periods/reporter bases; these do not certify the FY2025-26 workbook vintage or replace the source sums.

## 3. India import basket from Argentina
Total USD4,955.007m. Chapter concentration:
- HS15 animal/vegetable fats and oils: USD3,665.828m (73.98%).
- HS71 precious metals: USD912.529m (18.42%).
- HS27 mineral fuels: USD169.922m (3.43%).
Top product lines:
1. HS15071000 crude soybean oil: USD2,848.081m (57.48%); 2,557,354,055 KGS.
2. HS71081290 unwrought gold: USD902.063m (18.21%); 14,640 KGS.
3. HS15121110 crude sunflower-seed oil: USD817.570m (16.50%); 684,898,304 KGS.
4. HS27090010 crude petroleum: USD110.358m (2.23%); 182,430,000 KGS.
5. HS27131110 raw petroleum coke for anode making: USD40.135m (0.81%); 84,053,247 KGS.
6. HS44032110 saw/veneer logs: USD24.166m (0.49%); 208,896 CBM.
7. HS41044100 bovine leather: USD22.588m (0.46%); 1,751,973 KGS.
8. HS44032290 other logs: USD21.084m (0.43%); 179,785 CBM.
9. HS10039000 barley: USD18.174m (0.37%).
10. HS27111200 liquefied propane: USD15.697m (0.32%).
Top 3 = 92.18% of imports. Raw non-8-digit source codes: 17 rows, USD14.439m (0.29%); preserved literally, no padding or parent substitution.

## 4. India export basket to Argentina
Total USD1,013.061m. Leading chapters:
- HS27 fuels: USD185.513m (18.31%).
- HS84 machinery: USD139.390m (13.76%).
- HS87 vehicles: USD135.440m (13.37%).
- HS29 organic chemicals: USD121.203m (11.96%).
- HS38 other chemical products: USD96.875m (9.56%).
Top product lines:
1. HS27101944 automotive diesel fuel: USD176.496m (17.42%); 220,548,753 KGS.
2. HS87112029 motorcycles >75cc to 250cc: USD48.959m (4.83%); 46,151 NOS.
3. HS38089399 herbicides / anti-sprouting / plant-growth regulators: USD41.082m (4.06%); 4,056,356 KGS.
4. HS84099941 diesel engine parts for motor vehicles: USD30.541m (3.01%); 4,282,118 KGS.
5. HS87113020 motorcycles >250cc to 500cc: USD27.148m (2.68%); 12,203 NOS.
6. HS84082020 engines >250cc: USD23.132m (2.28%); 8,283 NOS.
7. HS87089900 other vehicle parts/accessories: USD18.546m (1.83%); 1,919,394 KGS.
8. HS40117000 agricultural/forestry tyres: USD17.243m (1.70%); 120,601 NOS.
9. HS39069090 acrylic polymers: USD14.064m (1.39%).
10. HS72023000 ferro-silico-manganese: USD12.721m (1.26%).
Top 10 = 40.46% of exports. Raw non-8-digit source codes: 40 rows, USD3.549m (0.35%); preserved literally, no padding.

## 5. Listed-issuer / strategic-channel evidence (tiered; no invoice attribution inferred)
- Bajaj Auto (NSE: BAJAJ-AUTO): FY2024 annual-report MD&A explicitly says Argentina recorded motorcycle volume growth and market-share growth. This is a country/product channel that is directionally relevant to HS87112029 / HS87113020 motorcycle exports; the public disclosure does not allocate the workbook's USD48.959m or USD27.148m to Bajaj. Exact HS8 shipment and revenue attribution UNKNOWN.
- TVS Motor (NSE: TVSMOTOR): official Argentina website lists motorcycles and scooters with local Argentina contact/distributor details; an older TVS release confirms an exclusive distributor, assembly and dealer network. Product-country presence verified, but no customs HS8 shipment allocation.
- UPL (NSE: UPL): FY2024-25 consolidated annual report lists UPL Argentina S.A. and UPL SL Argentina S.A. as 78%-owned crop-protection subsidiaries, and Advanta Semillas Argentina as a seed business. This is a verified country/product-sector channel relevant to agrochemical export lines (e.g. HS38089399), not proof UPL shipped the national HS8 line. Exact allocation UNKNOWN.
- KABIL: official KABIL updates confirm exploration/exclusivity rights for five lithium brine blocks in Catamarca, Argentina, and exploration activity. Strategic critical-mineral optionality for Indian downstream supply chains; not a current HS8 import shipment or listed-company revenue.
- ONGC Videsh (wholly owned ONGC subsidiary): official ONGC release confirms a 2023 MoU with YPF for upstream oil/gas cooperation. Strategic energy relationship, not proof of current crude petroleum HS27090010 imports or OVL production/revenue from Argentina.
- Embassy of India Buenos Aires lists Indian corporate operations/investments including Bajaj, TVS, UPL, Advanta, Glenmark, Godrej, Infosys and others. This supports country presence only; no national HS8 allocation.
- The largest import basket (soybean oil, gold, sunflower oil) has no defensible importer-to-listed-issuer attribution from inspected public evidence. Do not assign AWL or any gold/edible-oil issuer without a disclosed sourcing/transaction link. No exporter/importer invoice records were used.

## 6. Data-quality, vintage and decision gates
- Exact row-sequence key and description match PASS: Import 300/300; Export 2,482/2,482; zero duplicates/unmatched/description/country mismatches.
- Strict numeric 8-digit codes: Import 283/300 (17 non-8); Export 2,442/2,482 (40 non-8). Non-8 rows retained separately; no zero-padding, fuzzy matching or parent-code substitution.
- Source filter/receipt, authenticated extraction timestamp/timezone and effective HS mapping vintage not present in the inspected files; remain UNKNOWN.
- National HS8-to-listed-issuer customs allocation / issuer revenue exposure UNKNOWN. Synchronized market-response panel UNKNOWN.
- Argentina first-pass status: PARTIAL / NOT_FULLY_ACCEPTED. No country rank, GCR composite score, stock candidate or trading signal is authorized from this first-pass alone.

## 7. Next actions
1. Keep source-vintage / non-8-digit exceptions in the deferred-evidence register; do not block the usable country-level basket.
2. Next select the next unfinished country from the live fixed-63 inventory, reusing accepted pair-QA and prior reports.
3. Seek public issuer-specific sourcing/export disclosures only for material product baskets; exact HS8 customs attribution stays UNKNOWN absent evidence.
4. Maintain fixed 63-country denominator; no change to CORE-672, V11.3 Engines A-E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE or any production/trading logic.

## Official public references
- Embassy of India, Buenos Aires — India-Argentina bilateral relations / trade basket / company presence: https://www.indembarg.gov.in/page/india-argentina-bilateral-relations/
- DGCI&S / Indian Trade Journal — Argentina country profile and FY2020-21 to FY2024-25 trade table: https://www.itj.dgciskol.gov.in/public/N2LTasPq7IC9ZOhmaqsSfiTvQIMbsbR1q4Mwkq6S.pdf
- PIB — India-Argentina trade and strategic cooperation in 2025: https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2304463&lang=1&reg=3
- Bajaj Auto FY2024 annual report MD&A: https://investors.bajajauto.com/management-discussion-analysis/
- TVS Motor Argentina product / distributor page: https://www.tvsmotor.com/es/ar
- UPL FY2024-25 annual report, group information: https://www.upl-ltd.com/pdf/UPL_Limited_AR_FY2024-25.pdf
- KABIL Argentina lithium project: https://www.kabilindia.in/updates/kabil-achievement
- ONGC / ONGC Videsh–YPF MoU (2023): https://ongcindia.com/web/eng/detail?assetClassPK=7810083&assetEntry=7810088

Controls: ₹0 spend; official/free sources only; no private access, access-control bypass, paid APIs, or external contact; UNKNOWN neither PASS nor FAIL.
