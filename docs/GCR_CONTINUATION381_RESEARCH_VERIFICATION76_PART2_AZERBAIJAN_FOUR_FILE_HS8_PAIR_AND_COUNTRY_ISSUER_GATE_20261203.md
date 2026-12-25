# Research Verification 76 — Part 2 / GCR Continuation 381
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 bilateral India trade inventory; Azerbaijan (AZE); FY2025-26; research-only; ₹0; no production integration.

## 1. Mandatory continuity and duplicate-prevention preflight
- Reused C372-C380 ledger, queue, registry and country results; no accepted PASS pair QA rerun.
- Fixed-63 cohort remains 63 rows / 63 unique country codes.
- Azerbaijan was an unfinished manifest country and four FY2025-26 Library workbooks were present under /Azerbaijan/IMPORT_HS8 and /Azerbaijan/EXPORT_HS8.

## 2. Four raw Library workbooks
Each has one Data sheet; all country labels are AZERBAIJAN.
| Direction / measure | Workbook | Rows | SHA-256 |
|---|---|---:|---|
| Import Value | Azerbaijan_IMPORT_VALUE_INR_USD_2025-26.xlsx | 48 | 6e0d7b23582c54fe92db6b94d18a412ad3fd48af0494915c04b960aedeca6892 |
| Import Quantity | Azerbaijan_IMPORT_VOLUME_QTY_2025-26.xlsx | 48 | f899831ecabb096de126a2db47c9554f9bd86404ea89128adeec7ad33cb21f12 |
| Export Value | Azerbaijan_EXPORT_VALUE_INR_USD_2025-26.xlsx | 842 | 309d65cf5831679bdab95ec62943e4ed1bb10d01c1b32aaed6e5f7a88e6ecf88 |
| Export Quantity | Azerbaijan_EXPORT_VOLUME_QTY_2025-26.xlsx | 842 | 78aed4ed65cce9024f9c1e08c3bcfa997012e83b16b4db71e56773914cf2d03d |

## 3. Exact-key pairing and strict-HS8 QA
- Import Value 48 rows / 48 unique HS strings; Quantity 48 / 48; exact intersection 48; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Export Value 842 / 842 unique; Quantity 842 / 842; exact intersection 842; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatches 0.
- Strict numeric 8-digit codes: Import 47/48 (1 non-8-digit); Export 807/842 (35 non-8-digit).
- Blank HS descriptions: 0 in all four files. Blank Unit Name: Import Quantity 1; Export Quantity 2.
- No code padding, fuzzy joins, parent-code substitution, unit conversion or heterogeneous quantity aggregation.
Decision: Import and Export pairing PASS; strict-HS8 PARTIAL.

## 4. FY2025-26 strict-HS8 annual USD leaders
Annual USD = sum of the 12 monthly USD columns; only exact numeric 8-digit HS strings are ranked. Descriptive trade values only.
### India imports from Azerbaijan
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 41041100 | Full grains / grain-splits of bovine in wet state, incl. wet-blue | 915,125 |
| 38245090 | Other non-refractory mortars and concretes | 237,658 |
| 85044090 | Other static converters | 189,006 |
| 30049099 | Other medicines put up for retail sale | 119,095 |
| 84158290 | Other air-conditioning machines incorporating refrigerating unit | 68,459 |
| 84819090 | Other parts of valves | 65,363 |
| 90181990 | Other electro-diagnostic apparatus | 50,943 |
| 85012000 | Universal AC/DC motors, output >37.5W | 46,095 |
| 25081010 | Crude bentonite, unprocessed | 28,438 |
| 29333990 | Other pyridine-ring compounds | 24,379 |

### India exports to Azerbaijan
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 24039990 | Other manufactured tobacco extracts and essences | 14,187,140 |
| 30049099 | Other medicines put up for retail sale | 6,005,067 |
| 10063012 | Parboiled basmati rice | 4,655,033 |
| 68022390 | Other granite / worked monumental stone | 3,454,279 |
| 69072100 | Ceramic tiles, water absorption <=0.5% | 3,419,401 |
| 84314390 | Parts of boring/sinking machinery | 2,332,893 |
| 64061020 | Prepared leather uppers | 1,886,091 |
| 84304130 | Rock-drilling machinery | 1,726,753 |
| 24039910 | Chewing tobacco | 1,590,066 |
| 84194090 | Other distilling/rectifying machinery | 1,515,677 |

## 5. Completeness / vintage warning — do not rank this country yet
- Sum of all monthly USD cells in the Library workbook: Import USD 1,843,922; Export USD 67,705,330. These are workbook arithmetic totals, not certified full-year national totals.
- Embassy of India, Baku's 2025 brief reports calendar-year bilateral trade USD 401m (India exports USD 226m; imports USD 175m, mostly crude oil). The workbook import sum is only USD 1.84m and does not show a crude-oil leader; export sum is USD 67.71m. Periods differ (FY vs calendar) and official source/mapping vintage receipts are absent, but the magnitude and missing crude-oil category create a material completeness/coverage exception. Do not normalize, extrapolate, or compare AZE totals/rank with other countries until source filters, extraction period and omitted categories are reconciled.
- Government of India Lok Sabha reply (05 Aug 2025) separately said Azerbaijan imports were marginal in FY2024-25 and under USD 1m in FY2023-24; this reinforces that years/sources/coverage need reconciliation, not forced agreement.

## 6. Listed issuer / strategic exposure
- ONGC Videsh Limited (OVL) is a wholly owned subsidiary and overseas arm of listed Oil and Natural Gas Corporation Limited (NSE: ONGC; BSE code 500312).
- Official Embassy of India, Baku brief reports OVL investment >USD 1.2bn in Azerbaijan's Azeri-Chirag-Gunashli (ACG) fields and BTC pipeline; official ONGC/OVL press release confirms acquisition of an additional 0.615% ACG interest and 0.737% BTC pipeline interest for about USD 60m on 29 Nov 2024. ONGC annual report records 2.925% ACG participating interest.
- Acceptance: ONGC has VERIFIED COUNTRY-LEVEL STRATEGIC ASSET EXPOSURE via OVL. This is not an HS8 bilateral trade-counterparty link and does not establish direct sensitivity to the four-file customs product leaders. No HS8 product-to-issuer assignment for listed exporters/importers is established from the workbooks.

## 7. Acceptance, next work and invariants
- AZE advances from NOT_INVENTORIED to FILES_FOUND_PAIRING_PASS; strict-HS8 PARTIAL; source receipt/filter, extraction timestamp and effective mapping vintage UNKNOWN; material coverage exception OPEN; issuer status: ONGC country-level asset exposure VERIFIED, HS8 trade issuer mapping NOT_ESTABLISHED; market panel UNKNOWN.
- Next: (1) obtain official TIA/DGCIS filter/export receipts and prove full FY period/source vintage; (2) reconcile missing crude-oil / large bilateral flow coverage without imputation; (3) map tobacco/pharma/rice/stone/engineering lines to Indian issuers only with official Armenia/Azerbaijan customer, shipment or contract disclosures; (4) continue next NOT_INVENTORIED fixed-63 country.
- Fixed cohort denominator 63 unchanged. ₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion or forced ranking. UNKNOWN is neither PASS nor FAIL.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No production integration or trade trigger.
