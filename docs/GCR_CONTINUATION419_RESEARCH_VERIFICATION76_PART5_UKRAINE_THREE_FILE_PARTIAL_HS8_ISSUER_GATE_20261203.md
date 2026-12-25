# Research Verification 76 — Part 5 / GCR Continuation 419: Ukraine three-file partial HS8 trade audit
Date: 2026-12-03 (Asia/Kolkata)
Country: Ukraine (UKR)
Period: FY2025-26 (FY2026-27 columns excluded)

## 1. Preflight and duplicate prevention
- Reopened the current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 manifest.
- Ukraine was the next NOT_INVENTORIED member after Tanzania C418. Existing Ukraine national BOP work C257/C258 and earlier C120/C134/C135 were reused and not repeated.
- Country trade folder /Trade_Data/UKRAINE was inspected. Only three relevant workbooks were present: Import Value, Export Value and Export Quantity. No Import Quantity file was present in the country-specific IMPORT_HS8 folder or in title/semantic searches.

## 2. Three Library files and raw integrity
| Direction / layer | File | Rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | UKRAINE_IMPORT_VALUE.xlsx | 364 | 68,812 | a7a77e20cf187a82881a11aa42d32df6374c474a4125b28e60b281db4eb3e4eb |
| Export value | UKRAINE_EXPORT_VALUE.xlsx | 1,474 | 261,880 | a15e0bcec944203ab57de2ffd66967c20fcf57d32cefebc49095e72640e9339a |
| Export quantity | UKRAINE_EXPORT_QUANTITY.xlsx | 1,474 | 160,312 | 64ba3eff585e184799a67dfeb8cff4b870a8542a46dfc17f049d037524b033de |

All three files identify Country Name as UKRAINE. Both value files contain 12 FY2025-26 USD monthly columns plus six FY2026-27 columns. Only FY2025-26 months were summed.

## 3. Pairing and strict-HS8 QA
- Export value/quantity exact HS-string join: 1,474/1,474; zero unmatched; zero duplicate HS codes; zero description mismatches; zero country-label mismatches.
- Export strict numeric HS8: 1,393/1,474; 81 non8 source strings retained unchanged. Export quantity has two blank Unit Name rows: HS99930010 SAMPLES and HS99930090 SPECIAL TRANSACTIONS N.E.S.; export value has 10 blank descriptions.
- Import value-only file: 364 rows; zero duplicate HS codes; 354/364 strict numeric HS8; 10 non8 source strings unchanged; two blank descriptions. Import quantity file is missing, so import value/quantity pairing is NOT_TESTED.
- No code padding, fuzzy matching, parent-code substitution, unit conversion or quantity aggregation was performed.

## 4. FY2025-26 values and official reconciliation
- India imports from Ukraine in the Library import-value file: USD850.674273m.
- India exports to Ukraine in the Library export-value file: USD220.136109m.
- Combined observed value: USD1,070.810382m.
- Embassy of India Kyiv / Department of Commerce FY2025-26 table reports exports USD220.14m, imports USD851.03m and total trade USD1.07bn. Export value agrees to rounding; import differs by USD0.355727m (~0.042%). Combined file sum is consistent with the rounded official USD1.07bn.
- This aggregate check does not close the missing import-quantity file or prove source filter/query receipt, extraction timestamp or effective HS mapping vintage. Those provenance items remain UNKNOWN.

## 5. Product patterns
### India imports from Ukraine — top HS8 by FY2025-26 USD
| HS8 | Description | USD |
|---|---|---:|
| 15121110 | Crude sunflower-seed oil | 780,093,729 |
| 84553000 | Rolls for rolling mills | 7,701,830 |
| 15071000 | Crude/degummed soybean oil | 6,732,422 |
| 10019910 | Wheat | 5,631,383 |
| 10049000 | Other oats | 5,247,643 |
| 84559000 | Other parts of metal rolling mills | 3,696,204 |
| 29232010 | Lecithins | 3,361,956 |
| 84622900 | Other metal-forming machinery | 3,111,849 |
| 89080000 | Vessels and floating structures for breaking up | 2,842,333 |
| 86071910 | Axles/wheels for railway wagons and carriages | 2,592,818 |

- Strict-HS8 import subtotal USD848.027610m; non8 import USD2.646663m. Largest non8 line is HS string 7131010 yellow peas USD1.928050m; no padding.

### India exports to Ukraine — top HS8 by FY2025-26 USD
| HS8 | Description | USD |
|---|---|---:|
| 30049099 | Other retail medicines | 20,321,566 |
| 72071920 | Mild-steel billets | 13,025,490 |
| 21069099 | Other food preparations | 11,141,468 |
| 21011120 | Instant coffee, not flavoured | 8,045,178 |
| 30042099 | Other retail antibiotic medicines | 7,577,185 |
| 10063099 | Other semi/wholly milled rice | 7,157,681 |
| 40117000 | Tyres for agricultural/forestry vehicles | 6,618,718 |
| 69072100 | Ceramic tiles, water absorption <=0.5% | 4,531,748 |
| 30049082 | Other antiepileptic medicines | 4,516,635 |
| 39232990 | Other plastic sacks and bags | 4,353,128 |

- Strict-HS8 export subtotal USD204.668434m; non8 export USD15.467675m. Largest non8 export is HS string 3061720 Vannamei shrimp USD6.414615m; no padding.
- The import basket is highly concentrated in crude sunflower-seed oil (USD780.094m), while the export basket is led by retail medicines (USD20.322m), steel billets and processed food. This is a trade-flow observation, not issuer revenue attribution.

## 6. Listed Indian issuer / product linkage

### AWL Agri Business Limited (NSE: AWL) — crude sunflower oil
- AWL's official 2026 Investor Day presentation identifies Ukraine, Russia and Argentina as sourcing origins for crude sunflower oil. NSE filings confirm AWL Agri Business Limited is listed under symbol AWL.
- The Ukraine import-value workbook's leading HS8 item is crude sunflower-seed oil HS15121110 at USD780.094m (about 91.70% of observed Ukraine imports in this workbook). This is a strong listed-issuer / country / product sourcing-channel match.
- The workbook does not name the importer, bill of entry, supplier, consignee or AWL purchase order. Therefore the USD780.094m national HS8 line is NOT attributed to AWL; exact AWL shipment allocation remains NOT_ESTABLISHED.
- Sources: https://nsearchives.nseindia.com/corporate/AWL_21052026101548_AWL_Investor_Day_2026_-_vF1.pdf; https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_204991_27102026183415_iXBRL_WEB.html.

### Dr. Reddy's Laboratories Limited (NSE: DRREDDY) — pharmaceutical export channel
- Embassy of India Kyiv says pharmaceuticals account for the majority of Indian exports to Ukraine and identifies Dr. Reddy's Laboratories among Indian pharma companies with representative offices in Ukraine. NSE filing confirms Dr. Reddy's listed identity and symbol DRREDDY.
- Strict-HS8 pharmaceutical exports in the workbook include HS30049099 retail medicines USD20.322m and HS30042099 other retail antibiotic medicines USD7.577m; the full strict-HS8 HS30 chapter subtotal is USD61.227m (27.81% of the observed export workbook total).
- These are country/product-sector matches only. No exporter, consignee, invoice or customer identifier allocates any HS30 row to Dr. Reddy's or another issuer.
- Sources: https://www.eoiukraine.gov.in/economy.php; https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_177011_22072026182517_iXBRL_WEB.html.

### Other named references
- The Embassy page also names Ranbaxy and “Sun Group”. Ranbaxy is not treated as a separate current listed issuer, and “Sun Group” is not silently resolved to Sun Pharmaceutical Industries without a source explicitly making that identification.
- No listed issuer is assigned the national sunflower-oil or pharmaceutical HS8 values. No company revenue, market share, margin, order book, stock signal or GCR rank is inferred.

Overall: AWL's Ukraine crude-sunflower-oil sourcing and Dr. Reddy's Ukraine pharma presence are verified issuer-country-product channels; exact issuer-to-HS8 shipment attribution remains NOT_ESTABLISHED.
 
## 7. Acceptance matrix
| Gate | Result |
|---|---|
| Three Library files found | PASS |
| Export exact pairing | PASS 1,474/1,474 |
| Import exact pairing | NOT_TESTED — import quantity missing |
| Import strict HS8 | PARTIAL 354/364 |
| Export strict HS8 | PARTIAL 1,393/1,474 |
| Blank descriptions | 2 import / 10 export |
| Blank export units | OPEN 2 rows |
| FY2025-26 monthly coverage | PASS for observed value files; FY26-27 excluded |
| Official aggregate cross-check | CLOSE; export rounded PASS, import residual USD0.356m |
| Source filter/query receipt, extraction timestamp, HS mapping vintage | UNKNOWN |
| Country/product listed issuer presence | VERIFIED pharma channel; Dr. Reddy's named |
| Exact issuer-to-HS8 shipment | NOT_ESTABLISHED |
| Country FULL_PASS / GCR rank / composite / stock signal | NOT_AUTHORIZED |

## 8. Next actions
1. Obtain Ukraine import quantity workbook from the same FY2025-26 extraction to close the import pairing gate.
2. Obtain official source filter/query receipt, extraction timestamp and effective HS mapping vintage.
3. Resolve 10 import and 81 export non8 source strings and blank descriptions/units only with source-backed corrections.
4. Seek public shipment/customer/contract evidence before assigning HS30049099 or other pharmaceutical exports to Dr. Reddy's or any other listed issuer.
5. Continue with the next fixed-63 NOT_INVENTORIED country, Uzbekistan (UZB), after fresh preflight.

## 9. Integrity and safeguards
- No source rows edited. FY2026-27 columns excluded.
- Existing Ukraine national BOP C257/C258 gates were reused; no BOP re-query or workflow dispatch.
- ₹0 spend, no paid APIs, no external contact, no production changes.
- CORE-672, Engines A–E, production selector, RANKING_SCORE, +1 PRESSURE_FADE and IPO-PLX V2.0 unchanged. UNKNOWN is neither PASS nor FAIL.


## Manifest synchronization note (2026-12-03)
The fixed-63 inventory row was synchronized to the three-file evidence documented here: UKRAINE_EXPORT_QUANTITY.xlsx is present and the export value/quantity pair is PASS 1,474/1,474; only UKRAINE_IMPORT_QUANTITY.xlsx is missing. This is an administrative manifest correction, not a new audit or new raw-file version. UKR remains EXCEPTION_AUDITED_PARTIAL.
