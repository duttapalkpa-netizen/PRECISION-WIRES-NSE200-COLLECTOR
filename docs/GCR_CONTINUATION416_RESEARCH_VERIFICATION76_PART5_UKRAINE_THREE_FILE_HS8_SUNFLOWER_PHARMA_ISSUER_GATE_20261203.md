# GCR Continuation 416 — Ukraine (UKR) three-file HS8 trade, missing import-quantity and issuer-product gate
Date: 2026-12-03 (Asia/Kolkata)
Target period: FY2025-26 (April 2025–March 2026); FY2026-27 columns separated.
Fixed cohort: 63 countries; denominator unchanged.

## 1. Preflight and duplicate prevention
- Reopened current Master Continuity Ledger, GCR Priority Queue, Historical Task Registry and fixed-63 HS8 inventory after C415 Tanzania.
- Ukraine (UKR) was next NOT_INVENTORIED. Country folder /Trade_Data/UKRAINE contains IMPORT_HS8 and EXPORT_HS8 folders.
- Bounded folder inspection and targeted exact-name/semantic searches found one Import Value workbook, one Export Value workbook and one Export Quantity workbook. No Ukraine Import Quantity companion was found in the inspected Ukraine folder or targeted Library searches. The missing companion is recorded as NOT_FOUND_IN_INSPECTED_LIBRARY_PATHS, not as a claim of Library-wide absence.
- No prior UKR merchandise trade audit was present. This is distinct from any macro/BOP work.
- No CORE-672, Engines A–E, Production Selector, RANKING_SCORE, +1 PRESSURE_FADE, IPO-PLX V2.0, weights, gates or workflows changed.

## 2. Available Library files and raw-byte integrity
| Direction / layer | File | Product rows | Bytes | SHA-256 |
|---|---|---:|---:|---|
| Import value | UKRAINE_IMPORT_VALUE.xlsx | 364 | 68,812 | a7a77e20cf187a82881a11aa42d32df6374c474a4125b28e60b281db4eb3e4eb |
| Import quantity | NOT FOUND | — | — | — |
| Export value | UKRAINE_EXPORT_VALUE.xlsx | 1,474 | 261,880 | a15e0bcec944203ab57de2ffd66967c20fcf57d32cefebc49095e72640e9339a |
| Export quantity | UKRAINE_EXPORT_QUANTITY.xlsx | 1,474 | 160,312 | 64ba3eff585e184799a67dfeb8cff4b870a8542a46dfc17f049d037524b033de |

All available files' data rows carry Country Name = UKRAINE.

## 3. Pairing, strict-HS8 and row-quality QA
- Import: value file has 364 product rows; no quantity companion, so value/quantity pairing is NOT_TESTED. Strict numeric HS8 354/364; 10 non8 source strings retained unchanged. Two blank HS descriptions. Quantity-unit quality and quantity totals are UNKNOWN because the companion is missing.
- Export: value/quantity exact ordered HS-string pair 1,474/1,474; zero unmatched either direction; zero duplicate HS codes; zero shared-code description mismatches; zero country-label mismatches. Strict numeric HS8 1,393/1,474; 81 non8 source strings retained unchanged. Ten blank descriptions in both paired files. Export quantity units include KGS 1,077, NOS 342, PRS 23, SQM 14, TON 5, MTR 3, KG 2, LTR 2, CRT 1, THD 1, CTM 1, CBM 1 and two whitespace-only blank units.
- No code padding, fuzzy joins, parent-code substitution, product inference for blank descriptions, unit conversion or heterogeneous-unit aggregation.

## 4. Period coverage and aggregate values
- Import Value, Export Value and Export Quantity workbooks contain all 12 FY2025-26 monthly columns (April 2025–March 2026) plus six FY2026-27 monthly columns. FY2026-27 columns are excluded from FY2025-26 sums.
- FY2025-26 India imports from Ukraine, value workbook: USD850,674,273 (USD850.674m). Strict-HS8 subtotal USD848,027,610; non8 subtotal USD2,646,663.
- FY2025-26 India exports to Ukraine, value workbook: USD220,136,109 (USD220.136m). Strict-HS8 subtotal USD204,668,434; non8 subtotal USD15,467,675.
- Combined workbook value: USD1,070,810,382.
- Embassy of India Kyiv / Department of Commerce FY2025-26 figures: exports USD220.14m, imports USD851.03m, total USD1,071.17m. Workbook values are close: export -USD3,891; import -USD355,727; combined -USD359,618 (~0.034%). Aggregate reconciliation PASS at rounded country-total level only. It does not validate the missing import quantity file, each HS8 row, source filter or mapping vintage. Official source: https://www.eoiukraine.gov.in/economy.php.
- Source filter/query receipt, extraction timestamp and effective HS mapping vintage are not supplied; provenance/vintage remain UNKNOWN.

## 5. Major strict-HS8 import products — India imports from Ukraine
| HS8 | Product | USD |
|---|---|---:|
| 15121110 | Crude sunflower-seed oil | 780,093,729 |
| 84553000 | Rolls for rolling mills | 7,701,830 |
| 15071000 | Crude soya-bean oil, whether or not degummed | 6,732,422 |
| 10019910 | Wheat | 5,631,383 |
| 10049000 | Other oats | 5,247,643 |
| 84559000 | Other parts of metal rolling mills | 3,696,204 |
| 29232010 | Lecithins | 3,361,956 |
| 84622900 | Other bending/folding/straightening machinery | 3,111,849 |
| 89080000 | Vessels and floating structures for breaking up | 2,842,333 |
| 86071910 | Railway wagon/carriage axles, wheels and parts | 2,592,818 |
| 73041990 | Other seamless tubes/pipes | 1,729,295 |
| 48103920 | Electric insulating press board | 1,586,273 |
| 83099020 | Aluminium caps and closures | 1,522,237 |
| 84834000 | Gears, gearing and gearboxes | 1,405,589 |
| 84798999 | Other machinery | 1,295,846 |

Crude sunflower oil HS15121110 accounts for about 91.7% of the import value workbook total. The Embassy also identifies sunflower oil as a main Ukraine-to-India export. No Indian importer or listed-company buyer is identified by the workbook.

### Non8 import exceptions
The 10 non8 rows total USD2.647m; largest are yellow peas HS string 7131010 USD1.928m, coriander seeds 9092190 USD387,974 and dried vegetables 7129090 USD124,952. Original strings retained; excluded from strict-HS8 ranking.

## 6. Major strict-HS8 export products — India exports to Ukraine
| HS8 | Product | USD |
|---|---|---:|
| 30049099 | Other retail medicines | 20,321,566 |
| 72071920 | Mild-steel billets | 13,025,490 |
| 21069099 | Other food preparations | 11,141,468 |
| 21011120 | Instant coffee, not flavoured | 8,045,178 |
| 30042099 | Other retail antibiotic medicines | 7,577,185 |
| 10063099 | Other semi/wholly milled rice | 7,157,681 |
| 40117000 | Tyres for agricultural/forestry vehicles and machinery | 6,618,718 |
| 69072100 | Ceramic tiles, water absorption ≤0.5% | 4,531,748 |
| 30049082 | Other antiepileptic drugs | 4,516,635 |
| 39232990 | Other plastic sacks and bags | 4,353,128 |
| 25081090 | Other bentonite | 4,018,703 |
| 10063019 | Other parboiled rice | 3,559,051 |
| 10063012 | Parboiled basmati rice | 3,013,907 |
| 30049049 | Other anticancer medicines | 2,892,205 |
| 87060029 | Chassis for vehicles heading 8702 | 2,671,519 |

- The Embassy states pharmaceuticals account for the majority of Indian exports to Ukraine; the workbook's largest strict-HS8 line is retail medicines HS30049099, with additional antibiotic and other drug lines.
- The largest non8 export row is HS string 3061720 Vannamei shrimp USD6.415m. Other non8 lines include preserved cucumbers/gherkins and raisins. The 81 non8 strings total USD15.468m and remain excluded from strict-HS8 ranking.

## 7. Listed Indian issuer / product-country gate
- The official Embassy of India Kyiv page says pharmaceuticals are a major share of Indian exports to Ukraine and names Indian companies including Dr. Reddy's Laboratories and Ranbaxy among firms with representative offices in Ukraine; it also references the Indian Pharmaceutical Manufacturers' Association. This verifies an Indian pharma country-sector channel, not any exact HS8 shipment.
- Dr. Reddy's Laboratories is a listed Indian pharmaceutical issuer. Its country presence and the workbook's medicine lines (HS30049099 USD20.322m, HS30042099 USD7.577m, plus other pharmaceutical lines) make it a research lead only. The workbook does not contain exporter, manufacturer, importer, consignee, invoice or transaction IDs; exact Dr. Reddy's-to-HS8 shipment attribution is NOT_ESTABLISHED.
- The same evidence does not justify assigning the full pharma export value to Dr. Reddy's, Ranbaxy or any other listed company. No product-specific company revenue, market share, order book or stock signal is inferred.
- The USD780.094m crude sunflower-oil import is a major supply-chain input signal. No importer or listed Indian edible-oil buyer is identified; do not assign this value to AWL Agri Business, Patanjali Foods or another issuer without bill-of-entry/customer evidence.
- Steel billets, rolling-mill rolls, railway axles, agricultural tyres, ceramics, food preparations and rice are product/sector leads only. No named listed issuer shipment link is established.

Official company/country context: https://www.eoiukraine.gov.in/economy.php.

## 8. Acceptance matrix
| Gate | Result | Reason |
|---|---|---|
| Country Import Value file | PASS | 364 rows, all Country Name UKRAINE |
| Country Import Quantity file | NOT_FOUND_IN_INSPECTED_LIBRARY_PATHS | No companion in Ukraine folder or targeted searches |
| Import value/quantity pair | NOT_TESTED | Quantity companion missing |
| Import strict numeric HS8 | PARTIAL | 354/364; 10 non8; 2 blank descriptions |
| Export value/quantity pair | PASS | 1,474/1,474 exact ordered HS strings |
| Export strict numeric HS8 | PARTIAL | 1,393/1,474; 81 non8 |
| Export blank descriptions / units | PARTIAL | 10 blank descriptions; 2 whitespace-only units |
| FY2025-26 monthly value coverage | PASS | 12 monthly columns present |
| Aggregate country reconciliation | PASS at rounded level | Workbook USD1.070810bn vs Embassy USD1.07117bn |
| Source filter/query receipt | UNKNOWN | Not supplied |
| Extraction timestamp | UNKNOWN | Not supplied |
| Effective HS mapping vintage | UNKNOWN | Not supplied |
| Listed issuer product-country channel | VERIFIED at pharma-sector level | Embassy names Dr. Reddy's/Ranbaxy representative presence |
| Exact listed issuer-to-HS8 shipment | NOT_ESTABLISHED | No exporter/importer/consignee transaction identifiers |
| Country FULL_PASS / GCR composite | NOT_AUTHORIZED | Missing import quantity, non8 codes, blank fields and provenance gates remain open |

## 9. Next actions
1. Locate or obtain the missing Ukraine Import Quantity workbook; do not infer quantity from value.
2. Obtain official DGCIS/TIA source filter/query receipt, extraction timestamp and effective HS mapping vintage.
3. Retain all 10 import and 81 export non8 strings unchanged; resolve only with source-backed official corrections.
4. Resolve two import and ten export blank descriptions, plus two export blank quantity units, from source evidence.
5. Seek named importer/exporter, bill-of-entry, consignee or company filing evidence before assigning sunflower-oil or pharmaceutical HS8 values to any listed issuer.
6. Continue with the next fixed-63 NOT_INVENTORIED member after fresh preflight.

## 10. Integrity and constraints
- Raw SHA-256 values computed from exact Library workbook bytes. No rows modified.
- FY2026-27 monthly columns excluded from FY2025-26 sums.
- No HS padding, fuzzy joins, parent-code substitution, product inference, unit conversion or heterogeneous-unit aggregation.
- ₹0 spend; free official sources only; no external contact; no workflow dispatch or production integration.
- Fixed 63-country denominator unchanged. UNKNOWN is neither PASS nor FAIL. CORE-672, Engines A–E, Production Selector, RANKING_SCORE and +1 PRESSURE_FADE unchanged.
