# Research Verification 76 — Part 2 / GCR Continuation 380
Date: 2026-12-03 (Asia/Kolkata)
Scope: Fixed-63 bilateral India trade inventory; Armenia (ARM); FY2025-26; research-only; ₹0; no production integration.

## 1. Mandatory continuity and duplicate-prevention preflight
Reopened from the default branch before selecting work:
- Master Continuity / Acceptance Ledger: `docs/PRECISION_WIRES_V11_3_CONTINUITY_ACCEPTANCE_LEDGER.md`, blob SHA `324521bb8b224ee7ec3e842214dd3301098c92b8`; tail includes C377-C379.
- GCR Master Priority Queue: `docs/GCR_MASTER_PRIORITY_QUEUE_AND_ZAF_Q2_2026_SOURCE_MAPPING_20261120.md`, blob SHA `2bea4600ec6bb346bca61943b72e3fcaded7c705`; tail includes C377-C379 and says continue NOT_INVENTORIED rows.
- Historical Task Registry: `docs/GCR_Q2_2026_HISTORICAL_TASK_REGISTRY_AND_DUPLICATE_PREVENTION_GATE_20261121.md`, blob SHA `14e2513c4517405fc92616ac40dcee09e1a6f032`; tail includes C377-C379, no Armenia completed-pair audit.
- Fixed-63 manifest: `docs/evidence/trade_overlay/2026Q2_fixed63_hs8_trade_inventory_20261203.csv`, blob SHA `e865f4f7475562f812ba85c3e75ecbb9386d1e2b`; Armenia row was NOT_INVENTORIED.
- Reused C372-C379 results; no PASS pair QA rerun. Fixed cohort remains 63 rows / 63 unique country codes.

## 2. Armenia Library evidence and raw-file identity
Four existing Library workbooks were found under `/Armenia/IMPORT_HS8` and `/Armenia/EXPORT_HS8`, materialized read-only and audited:
| Direction / measure | Workbook | Rows | SHA-256 |
|---|---|---:|---|
| Import Quantity | ARMENIA_IMPORT_QUANTITY.xlsx | 36 | 63ad9a7e2a9f7ed85926bb2fc399ff92ab8240103a909a104fc17af417d60e30 |
| Import Value | ARMENIA_IMPORT_VALUE_INR_USD.xlsx | 36 | 812c85274919e19b9a75d5aed6da947420e8c8a0f14944a0bd33775cffef5f92 |
| Export Quantity | ARMENIA_EXPORT_QUANTITY.xlsx | 939 | 84668 bytes; SHA-256 59f3b7b9bf4e703336b3c3ea163bd011be3560443decd734201f49786014b757 |
| Export Value | ARMENIA_EXPORT_VALUE_INR_USD.xlsx | 939 | ba897949dd13eb4536abc9485515fa682754d7469a5a64e925de3bf9f0069c95 |

Each workbook has one Data sheet. Country labels in all four files are ARMENIA.

## 3. Exact-key Value / Quantity pairing and strict-HS8 QA
- Import: Value 36 rows / 36 unique HS strings; Quantity 36 / 36; exact intersection 36; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatch 0.
- Export: Value 939 / 939 unique; Quantity 939 / 939; exact intersection 939; Value-only 0; Quantity-only 0; duplicate rows 0; shared-code description mismatches 0; country-label mismatch 0.
- Strict numeric 8-digit codes: Import 34/36 (2 non-8-digit); Export 904/939 (35 non-8-digit).
- Blank HS descriptions: 0 in all four files. Blank Unit Name: Import Quantity 0; Export Quantity 2.
- No padding, fuzzy joins, parent-code substitution, unit conversion, or heterogeneous quantity aggregation.
Decision: Import Value/Quantity pairing PASS; Export Value/Quantity pairing PASS; strict-HS8 completeness PARTIAL. Do not grant country FULL_PASS.

## 4. FY2025-26 strict-HS8 annual USD product leaders
Annual USD is the sum of the 12 monthly USD columns. Only exact numeric 8-digit HS strings are included. These are descriptive bilateral trade values, not named counterparties or listed-issuer exposures.

### India imports from Armenia
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 71081290 | OTHERS-OF-OTHER UNWROUGHT FORMS | 100,981,124 |
| 71031031 | EMERALD | 263,244 |
| 78019920 | UNREFINED LEAD, N.E.S. | 218,744 |
| 71031090 | OTHER | 173,925 |
| 71039990 | OTHER STONE CUT (TOPAZ AQUAMARINE ETC) | 86,958 |
| 90183990 | OTHERS | 65,029 |
| 90185090 | OPHTHALMIC SURGICAL INSTRUMENTS AND APPLIANCES | 62,126 |
| 85051190 | OTHERS | 54,732 |
| 30029090 | OTHER | 45,502 |
| 22083019 | OTHER WHISKEY IN CONTAINERS HOLDING 2 LTR OR LESS | 40,707 |

### India exports to Armenia
| HS8 | Description as supplied | Annual USD |
|---|---|---:|
| 93069000 | OTHER (BOMBS, GRENADES ETC) | 89,780,736 |
| 24012010 | FLUE CURED VIRGINIA TOBACCO PARTLY / WHOLLY STEMMED / STRIPPED | 69,119,431 |
| 93059990 | OTHER PARTS AND ACCESSORIES OF ARTICLES OF HEADINGS 9301-9304 | 31,501,458 |
| 87041010 | OFF-HIGHWAY DUMPERS, NET WT >8 TONS AND MAX PAYLOAD >=10 TONS | 15,695,124 |
| 93063000 | OTHER CARTRIDGES AND PARTS THEREOF | 9,809,221 |
| 71023910 | NON-INDUSTRIAL DIAMONDS, CUT/WORKED, NOT MOUNTED OR SET | 5,700,528 |
| 71049120 | NON-INDUSTRIAL DIAMONDS | 4,510,906 |
| 93062100 | SHOTGUN CARTRIDGES | 4,168,891 |
| 69072100 | CERAMIC TILES, WATER ABSORPTION COEFFICIENT <=0.5% | 3,145,452 |
| 36010090 | PROPELLENT POWDERS, NES | 2,678,064 |

## 5. External official cross-checks — kept separate from workbook vintage
- Embassy of India, Yerevan's current Economic & Commercial Brief reports 2025 India exports to Armenia of USD 150.8m and imports of USD 85.1m; its top Indian export categories include military weapons (HS4 9306), unmanufactured tobacco (2401), arms/ammunition (9305), vehicles (8704), and bovine meat (0202). Its listed top Armenia-to-India exports include gold (7108), precious/semi-precious stones (7103), unwrought lead (7801) and medical instruments (9018). This independently supports the broad product families, but is calendar-2025 / HS4-level evidence, not a source receipt or HS8 vintage certification for these FY2025-26 workbooks.
- World Bank WITS / UN Comtrade page reports 2025 India imports from Armenia of HS7108 gold at USD 83.207m and 1,327 kg. The Library workbook's FY2025-26 HS71081290 line is USD 100.981m. These are not forced into agreement: calendar-year vs fiscal-year, source and HS-code coverage differ; discrepancy remains a reconciliation item.
- Bharat Electronics Limited's NSE/BSE filing (NSE symbol BEL; BSE scrip 500049) states that the company exported products/systems to Armenia among other countries, and mentions Ministry of Defence Armenia among international defence-force/Ministry interactions. The disclosure does not identify Armenia-specific products, contract values, shipment HS8 lines or revenue. Thus BEL country-level export relationship is supported, but no HS8 product-to-BEL mapping or materiality is established.
- Embassy 2025 category leaders and Library HS8 trade lines do not identify exporter/importer legal entities. ITC/tobacco, defence producers, bullion/jewellery, diamond and vehicle issuers must not be assigned from product resemblance alone.

## 6. Issuer exposure gate
- Country-level listed-issuer relationship: BEL / Bharat Electronics — DISCLOSED_COUNTRY_LINK_ONLY.
- Product-level HS8-to-issuer linkage: NOT_ESTABLISHED.
- Executed Armenia shipment/contract, customer identity, annual-report country revenue, product allocation, share of issuer revenue/cost or margin sensitivity: NOT_CAPTURED.
- No listed-company attribution to the largest Armenia export lines (HS93069000, HS24012010, HS93059990) is authorized from current evidence.
- No issuer materiality score, country rank, composite Global Capital Rotation score or stock signal is produced.

## 7. Acceptance, next unfinished work and invariants
- Armenia advances from NOT_INVENTORIED to FILES_FOUND_PAIRING_PASS; Import and Export pair PASS; strict-HS8 PARTIAL; source/filter receipt and extraction timestamp UNKNOWN; mapping revision/effective date UNKNOWN; issuer link NOT_ESTABLISHED at HS8 level; market panel UNKNOWN.
- Next: (1) official TIA/DGCIS filter/export receipts, extraction timestamps and effective mapping vintage for ARM; (2) issuer-specific official filing / executed contract evidence for Armenia product lines, starting with the BEL country disclosure but not presuming its product allocation; (3) continue the next NOT_INVENTORIED fixed-63 country with a four-file Library set; (4) only after country and issuer gates, build the 63-country comparable issuer exposure matrix and synchronized market panel.
- Fixed-63 denominator 63 unchanged. ₹0; free official sources only; no paid APIs, external contact, CAPTCHA bypass, synthetic data, guessed HS8 padding, fuzzy mapping, unit conversion, or forced ranking. UNKNOWN is neither PASS nor FAIL.
- Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, CORE-672 (56×12), Engines A–E and IPO-PLX V2.0 unchanged. No production integration or trade trigger.
